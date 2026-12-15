"""The gate: score state machines by what is known about them, so a project needs fewer tests.

A chart (see adapters/statechart.py for the JSON) is read as a list of CLAIMS, each small enough to settle on its own:
  transition  machine:from -event[guard]-> to     trace  a step list that must end in expect_state
  invariant   a rule over the modes, checked against every allowed combination      hole  an interrupt event a transient
  state does not answer (nobody said what happens)
Every claim gets the AGI verdict triple: verdict, confidence 0..1, evidence.
  disproved                    0    a trace ends elsewhere, an invariant has a counterexample, a run did what no transition allows
  proved                  .8-1.0    a run of the real code showed it: device 1.0, simulator / test / run 0.8
  inconclusive_lean_proved:60  .6   the chart holds and everything it rests on cites code that exists
  inconclusive_lean_proved:40  .4   the same, but the code is only named in a note, or part of the citation is gone
  pending                      0    asserted only, or the cited code is gone (stale)
So the map alone never reads `proved`: citing code shows the code is there, not that it does what the chart says.

The score folds the triple into AGI's loop scoreboard, all three 0..1, and is their geometric mean times 100:
  coverage   claims with any verdict / all claims        (outcome_coverage)
  evidence   mean confidence of the claims with a verdict (evidence_fraction, weighted by confidence)
  reach      states reachable from the start over transitions with confidence >= 0.6 / all states  (evidence-weighted depth)
Many charts make one grand machine: claims and states are pooled, never averaged per chart. Deleting a claim cannot
raise the score against a baseline: a claim that vanished counts as pending until the chart lists it in "retired".

Stdlib only and self-contained up to load(): CodexOperator/AGI carries this file unchanged (season4/matrix-meld,
extensions/agi/src/machine.py). Keep the two identical."""
from __future__ import annotations
import itertools, json, os, re, time

SOLID, KIND = 0.6, {"device": 1.0, "simulator": 0.8, "test": 0.8, "run": 0.8}
CODE_EXT = (".swift", ".kt", ".java", ".m", ".h", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".py", ".go", ".rs", ".rb", ".c", ".cc", ".cpp", ".cs", ".sql", ".sh")
SKIP = {"node_modules", "build", "dist", "DerivedData", "Pods", "venv", "__pycache__", "out", "vendor"}
BUDGET = 300_000                                   # solver steps per invariant


FENCE = re.compile(r"^```[ \t]*(?:json|sm-spec)[^\n]*\n(.*?)^```", re.M | re.S)


def specs(spec):
    """{"path": chart file} or {"spec": {...}} -> the chart's JSON blocks."""
    if "path" not in spec:
        return [spec["spec"]]
    with open(spec["path"]) as f:
        text = f.read()
    if not spec["path"].endswith((".md", ".markdown")):
        return [json.loads(text)]
    out = []
    for m in FENCE.finditer(text):
        try:
            d = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(d, dict) and ("explicit" in d or "modes" in d):
            out.append(d)
    if not out:
        raise ValueError(f"{spec['path']}: no fenced json block with \"explicit\" (machines) or \"modes\" in it")
    return out


# ---------- expressions: names, "strings", numbers, true/false, ! && || => == != < <= > >= ( ) ----------
TOK = re.compile(r'\s*(?:(&&|\|\||=>|==|!=|<=|>=|[!<>()])|"([^"]*)"|\'([^\']*)\'|(-?\d+(?:\.\d+)?)|([A-Za-z_][\w.]*))')


def parse(text):
    toks, i, s = [], 0, text.strip()
    while i < len(s):
        m = TOK.match(s, i)
        if not m:
            raise ValueError(f"cannot read {s[i:i + 20]!r}")
        op, a, b, num, name = m.groups()
        toks.append(("op", op) if op else ("lit", a if a is not None else b) if a is not None or b is not None
                    else ("lit", float(num)) if num else ("lit", name == "true") if name in ("true", "false") else ("name", name))
        i = m.end()
    pos = 0

    def peek():
        return toks[pos] if pos < len(toks) else (None, None)

    def take(v=None):
        nonlocal pos
        t = peek()
        if t[0] is None or (v and t != ("op", v)):
            raise ValueError(f"expected {v or 'a value'} in {s[:60]!r}")
        pos += 1
        return t

    def level(op, below):
        def f():
            n = below()
            while peek() == ("op", op):
                take(); n = (op, n, below())
            return n
        return f

    def unary():
        if peek() == ("op", "!"):
            take(); return ("!", unary())
        if peek() == ("op", "("):
            take(); n = either(); take(")"); return n
        t = take()
        if t[0] == "op":
            raise ValueError(f"unexpected {t[1]} in {s[:60]!r}")
        return t

    def compare():
        n = unary()
        if peek()[0] == "op" and peek()[1] in ("==", "!=", "<", "<=", ">", ">="):
            n = (take()[1], n, unary())
        return n
    disj = level("||", level("&&", compare))

    def either():                                   # a => b is !a || b, loosest, right to left
        n = disj()
        if peek() == ("op", "=>"):
            take(); return ("||", ("!", n), either())
        return n
    n = either()
    if pos != len(toks):
        raise ValueError(f"unexpected {peek()[1]!r} in {s[:60]!r}")
    return n


def names(n):
    return {n[1]} if n[0] == "name" else set() if n[0] == "lit" else set().union(*(names(x) for x in n[1:]))


def ev(n, env):
    """Three-valued: None = not known yet (a mode without a value), so a partial assignment can already decide."""
    k = n[0]
    if k == "lit":
        return n[1]
    if k == "name":
        v = env.get(n[1])
        return ev(v, env) if isinstance(v, tuple) else v
    if k == "!":
        v = ev(n[1], env)
        return None if v is None else not v
    a = ev(n[1], env)
    if k in ("&&", "||"):
        if a is (k == "||"):
            return a
        b = ev(n[2], env)
        if b is (k == "||"):
            return b
        return None if a is None or b is None else bool(b)
    b = ev(n[2], env)
    if a is None or b is None:
        return None
    if k in ("==", "!="):
        return (a == b) == (k == "==")
    if type(a) is not type(b):
        raise ValueError(f"cannot order {a!r} and {b!r}")
    return {"<": a < b, "<=": a <= b, ">": a > b, ">=": a >= b}[k]


CLOCK = [None]                                      # a time.monotonic() to stop at: `mx prove` sets it, the gate does not


def in_time():
    if CLOCK[0] is not None and time.monotonic() > CLOCK[0]:
        raise TooBig


class TooBig(Exception):
    pass


def deps(n, derived):
    """Every name an expression reads, through the derived values."""
    out, todo = set(), list(names(n))
    while todo:
        x = todo.pop()
        if x not in out:
            out.add(x); todo += names(derived[x]) if x in derived else []
    return out


def counterexample(expr, constraints, dims, derived, seed=()):
    """An assignment of the modes that keeps every constraint and breaks expr, or None. TooBig when the search is cut.
    Only constraints connected to what expr (or seed, more names) reads are looked at."""
    in_time()
    need, left = deps(expr, derived) | set(seed), [(c, deps(c, derived)) for c in constraints]
    use = []
    while True:                                     # only constraints that touch what the rule reads can matter
        hit = [c for c in left if c[1] & need]
        if not hit:
            break
        left = [c for c in left if not c[1] & need]
        for c, d in hit:
            use.append(c); need |= d
    direct = deps(expr, derived)
    order = sorted((d for d in need if d in dims), key=lambda d: (d not in direct, len(dims[d])))
    env, steps = dict(derived), [0]
    touch = {d: [] for d in order}                  # a constraint can only turn false when a mode it reads gets a value
    for c in use:
        ds = [d for d in deps(c, derived) if d in touch]
        for d in ds:
            touch[d].append(c)
        if ev(c, env) is False:
            return None

    def go(i):
        steps[0] += 1
        if steps[0] > BUDGET:
            raise TooBig
        if ev(expr, env) is True or (i and any(ev(c, env) is False for c in touch[order[i - 1]])):
            return None
        if i == len(order):
            return {d: env[d] for d in order}
        for v in dims[order[i]]:
            env[order[i]] = v
            r = go(i + 1)
            if r is not None:
                return r
        env.pop(order[i])
        return None
    return go(0)


def contradicts(cons, dims, derived) -> bool:
    """True when no combination at all meets the constraints. Constraints that share no mode are looked at apart."""
    left = [deps(c, derived) for c in cons]
    while left:
        group = left.pop()
        while True:
            hit = [d for d in left if d & group]
            if not hit:
                break
            left = [d for d in left if not d & group]
            group = group.union(*hit)
        try:
            if counterexample(("lit", False), cons, dims, derived, group) is None and (group or any(ev(c, derived) is False for c in cons)):
                return True
        except TooBig:
            pass
    return False


LIMIT = 200_000                                    # combinations looked at per question


def table(cons, reads, dims, derived, most=50_000):
    """([mode, ...], every allowed way they can be), for `reads` and all the constraints connect them to; None if too many."""
    left = [(c, deps(c, derived) & set(dims)) for c in cons]
    reads = set(reads)
    while any(d & reads and not d <= reads for _, d in left):
        reads = reads.union(*(d for _, d in left if d & reads))
    keys, n = [k for k in dims if k in reads], 1
    for k in keys:
        n *= len(dims[k])
    if n > most:
        return None
    use, out = [c for c, d in left if d & reads or not d], []
    for vs in itertools.product(*(dims[k] for k in keys)):
        in_time()
        env = {**derived, **dict(zip(keys, vs))}
        if not any(ev(c, env) is False for c in use):
            out.append(vs)
    return keys, out


def ways(chart, reads, where=None):
    """Every way the modes `reads` can be within the constraints (and where). -> (list of {mode: value}, complete?)"""
    cons = [*chart.cons, where] if where is not None else chart.cons
    keys, out, n, known = [k for k in chart.dims if k in reads], [], 0, {}
    far = [(c, d) for c, d in ((c, deps(c, chart.derived) & set(chart.dims)) for c in cons) if not d <= set(keys)]
    near = [k for k in keys if any(k in d for _, d in far)]         # only these say whether the modes not read can be filled in
    kept = chart.__dict__.setdefault("tables", {})                  # one table serves every rule that reads the same corner
    grid = None
    if far:
        corner = (frozenset(near), where is not None and json.dumps(where))
        if corner not in kept:
            whole = next((t for (n, w), t in kept.items() if w == corner[1] and t and set(near) <= set(t[0])), None)
            kept[corner] = whole or table(cons, set(near), chart.dims, chart.derived)
        grid = kept[corner]
    if grid:                                                        # small enough to try every way once
        at = [grid[0].index(k) for k in near]
        fits = {json.dumps([g[i] for i in at]) for g in grid[1]}
        known = {json.dumps(list(v)): json.dumps(list(v)) in fits for v in itertools.product(*(chart.dims[k] for k in near))}
    for vs in itertools.product(*(chart.dims[k] for k in keys)):
        n += 1
        if n > LIMIT:
            return out, False
        env = dict(zip(keys, vs))
        full = {**chart.derived, **env}
        if any(ev(c, full) is False for c in cons):
            continue
        at = json.dumps([env[k] for k in near])
        if far and at not in known:                                 # can the other modes be filled in?
            dims = {**chart.dims, **{k: [env[k]] for k in near}}
            try:
                known[at] = counterexample(("lit", False), [c for c, _ in far], dims, chart.derived, near) is not None
            except TooBig:
                return out, False
        if not far or known[at]:
            out.append(env)
    return out, True


# ---------- citations: does the code a chart names still exist? ----------
REF = re.compile(r"[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*")


def refs(text):
    """The words of a citation that look like code: File.ext, Type.member, camelCase with a hump. Plain prose is ignored."""
    out = []
    for w in REF.findall(text or ""):
        parts = w.split(".")
        if parts[-1].lower() in ("g", "e", "com", "app", "md"):
            continue
        if len(parts) > 1 or re.search(r"[a-z0-9][A-Z]", w) or "_" in w.strip("_"):
            if w not in ("iOS", "iPhone", "iPad", "macOS", "watchOS", "iMessage", "iCloud", "TestFlight", "StoreKit", "SwiftUI", "UIKit"):
                out.append(w)
    return list(dict.fromkeys(out))


FLAG = re.compile(r"(?:\b(?:var|let)\s+(\w+)\s*(?::\s*Bool\b|=\s*(?:true|false)\b)"                        # Swift, Kotlin, JS
                  r"|\bconst\s+\[\s*(\w+)\s*,\s*\w+\s*\]\s*=\s*useState(?:<boolean>)?\(\s*(?:true|false)"     # React
                  r"|^\s*(?:self\.)?(\w+)\s*(?::\s*bool\s*)?=\s*(?:True|False)\s*$)", re.M)                    # Python


class Code:
    """Every identifier and file name under a source folder, and the true/false flags declared in it."""
    def __init__(self, root):
        self.root, self.words, self.files, self.flags = os.path.abspath(root), set(), 0, {}
        for d, dirs, fs in os.walk(self.root):
            dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".")]
            for f in fs:
                if f.endswith(CODE_EXT):
                    p = os.path.join(d, f)
                    try:
                        with open(p, errors="replace") as h:
                            t = h.read(4_000_000)
                    except OSError:
                        continue
                    self.files += 1
                    self.words.update(re.findall(r"[A-Za-z_]\w*", t)); self.words.update(f.split("."))
                    if "test" not in os.path.relpath(p, self.root).lower():
                        for m in FLAG.finditer(t):
                            self.flags.setdefault(os.path.relpath(p, self.root), set()).add(next(filter(None, m.groups())))

    def cite(self, text):
        """(found, gone): the code-like words of a citation that are / are not in the source."""
        found, gone = [], []
        for r in refs(text):
            (found if all(p in self.words for p in r.split(".")) else gone).append(r)
        return found, gone


# ---------- one chart ----------
class Chart:
    def __init__(self, name, spec):
        self.name, self.ms, self.traces = name, [], []
        self.dims, self.derived, self.cons, self.rules, self.facts, self.retired = {}, {}, [], [], {}, {}
        self.problems, self.text = [], ""
        for d in specs(spec):
            self.text += json.dumps(d)
            ms = d.get("explicit") or []
            ms = [ms] if isinstance(ms, dict) else ms
            first = len(self.ms)
            for i, m in enumerate(ms):
                self.ms.append({**m, "name": m.get("name") or d.get("name") or f"sm{i + 1}"})
            for t in d.get("traces") or []:
                self.traces.append((t, self.ms[first:]))
            for f in d.get("code_facts") or []:
                if isinstance(f, dict):
                    self.facts[f["name"]] = f.get("source") or ""
            for r in d.get("retired") or []:
                self.retired[r.get("id")] = r.get("why")
            md = d.get("modes") or {}
            for k, v in (md.get("dimensions") or {}).items():
                v = v.get("values") or v.get("enum") or "bool" if isinstance(v, dict) else v
                self.dims[k] = [False, True] if v == "bool" else list(v) if isinstance(v, list) else []
            for k, e in (md.get("derived") or {}).items():
                self._add(k, e, lambda n, k=k: self.derived.__setitem__(k, n))
            for c in md.get("constraints") or []:
                self._add("a constraint", rule_text(c), self.cons.append)
            for x in [*(md.get("invariants") or []), *(md.get("affordances") or []), *(md.get("implications") or []), *(d.get("implications") or [])]:
                x = x if isinstance(x, dict) else {"expr": x}
                self.rules.append({**x, "id": x.get("id") or rule_text(x), "expr": rule_text(x)})

    def _add(self, what, text, put):
        try:
            put(parse(str(text).lower() if isinstance(text, bool) else str(text)))
        except ValueError as e:
            self.problems.append(f"{what}: {e}")


def rule_text(x):
    """A rule is "expr", {"expr": ...} or {"if": ..., "then": ...}."""
    if not isinstance(x, dict):
        return str(x)
    return f"({x['if']}) => ({x['then']})" if x.get("expr") is None and "if" in x and "then" in x else str(x.get("expr", ""))


def claim(cid, kind, verdict, conf, why, **more):
    return {"id": cid, "kind": kind, "verdict": verdict, "confidence": round(conf, 2), "why": why, "evidence": [], **more}


def lean(c):
    return f"inconclusive_lean_proved:{round(c * 100)}" if c > 0 else "pending"


def trs(m):
    out = []
    for t in m.get("transitions") or []:
        fr = t["from"] if isinstance(t["from"], list) else [t["from"]]
        for f in (m.get("states") or [] if fr == ["*"] else fr):
            out.append({**t, "from": f})
    return out


def tid(chart, m, t):
    return f"{chart}/{m['name']}:{t['from']} -{t.get('event')}" + (f"[{t['guard']}]" if t.get("guard") else "") + f"-> {t['to']}"


def ground(code, *srcs, note=None, own=()):
    """(confidence, why, gone) for text that cites code. own = the chart's own names: missing from the code is no news."""
    cited = [s for s in srcs if s]
    if code is None:
        return (0.0, "no source folder given, so the citation was not looked up" if cited else "asserted only", [])
    for text, top in ((" ; ".join(cited), SOLID), (note or "", 0.4)):
        found, gone = code.cite(text)
        gone = [g for g in gone if g not in own]
        if found:
            if top == SOLID and not gone:
                return SOLID, "cites code that exists: " + ", ".join(found[:3]), []
            if top != SOLID:
                return 0.4, "names code in its note: " + ", ".join(found[:3]), []
            return 0.4, "part of the citation is gone: " + ", ".join(gone[:4]), gone
        if gone and top == SOLID:
            return 0.0, "stale: the cited code is gone: " + ", ".join(gone[:4]), gone
    return 0.0, "asserted only", []


def replay(m, steps, start=None):
    """All states the machine can be in after `steps`; (states, index of the step nothing answers or None, transitions)."""
    at, used = {start or m.get("initial") or (m.get("states") or [None])[0]}, []
    for i, s in enumerate(steps):
        e, g = (s, None) if isinstance(s, str) else (s.get("event"), s.get("guard"))
        hit = [t for t in trs(m) if t["from"] in at and t.get("event") == e and (g is None or t.get("guard") in (None, g))]
        if not hit:
            return at, i, used
        used += hit; at = {t["to"] for t in hit}
    return at, None, used


def seen_modes(chart, runs):
    """The {"modes": {...}} lines of the runs against the chart. -> ({derived name: confidence}, disproved claims).
    A combination the constraints forbid, a rule it breaks and a derived value the code computed otherwise are each a
    claim disproved. A derived value the runs showed true and false (any two values), always as the chart computes it, is
    evidence for that derivation; a rule seen to hold a few times proves nothing new, so it gets no credit."""
    shown, vals, bad, n = {}, {}, {}, chart.name

    def wrong(what, text, run, line):
        c = bad.setdefault(what, claim(f"{n}/{what}", "run", "disproved", 0, "", seen=0, first=f"{run['id']} line {line}"))
        c["seen"] += 1; c["evidence"] = list(dict.fromkeys([*c["evidence"], run["id"]]))
        c["why"] = f"{text} (seen {c['seen']}x, first at {c['first']})"
    for run in runs:
        for o in run.get("modes") or []:
            if o.get("chart") and o["chart"] != n:
                continue
            got = o["modes"]
            if not o.get("chart") and not set(got) & (set(chart.dims) | set(chart.derived)):
                continue
            env = {**chart.derived, **{k: v for k, v in got.items() if k in chart.dims}}
            say = ", ".join(f"{k}={json.dumps(v)}" for k, v in got.items())
            for k, v in got.items():
                if k in chart.dims and v not in chart.dims[k]:
                    wrong(f"mode {k}={json.dumps(v)}", f"the code was in a value the chart does not list: {say}", run, o["line"])
                elif k in chart.derived:
                    c = ev(("name", k), env)
                    if c is not None and c != v:
                        wrong(f"derived {k}", f"the chart computes {json.dumps(c)}, the code had {json.dumps(v)}: {say}", run, o["line"])
                        vals[k] = None
                    elif c is not None and vals.get(k, ()) is not None and (run["kind"] != "test" or k in run.get("computed", {})):
                        vals.setdefault(k, {})[json.dumps(v)] = max(vals.get(k, {}).get(json.dumps(v), 0), KIND[run["kind"]])
            for i, c in enumerate(chart.cons):
                if ev(c, env) is False:
                    wrong(f"constraint {i + 1}", f"the code was in a combination the chart says cannot be: {say}", run, o["line"])
            for x in chart.rules:
                try:
                    if ev(parse(x["expr"]), env) is False:
                        wrong(f"broken {x['id']}", f"the code broke this rule: {say}", run, o["line"])
                except ValueError:
                    pass
    for k, v in vals.items():
        if v and len(v) > 1:
            shown[k] = min(sorted(v.values())[-2:])
    return shown, list(bad.values())


def needed(expr, cons, dims, derived) -> list:
    """Positions of a smallest set of constraints expr needs: none of them can go (another set may do as well). Built up
    from nothing: each counterexample that is left asks for a constraint that forbids it."""
    keep = []
    while True:
        bad = counterexample(expr, [cons[k] for k in keep], dims, derived)
        if bad is None:
            break
        env = {**derived, **bad}
        says = [(i, ev(c, env)) for i, c in enumerate(cons) if i not in keep]
        add = next((i for i, v in says if v is False), next((i for i, v in says if v is None), None))
        if add is None:
            return list(range(len(cons)))                           # it does not hold: nothing to leave out
        keep.append(add)
    for i in list(keep):
        less = [k for k in keep if k != i]
        if counterexample(expr, [cons[k] for k in less], dims, derived) is None:
            keep = less
    return sorted(keep)


def exhausted(chart, expr, runs, code):
    """Did runs put the code's own functions through every allowed combination of the modes a rule reads? None when no run
    claims to. Refused, with the reason, when:
      - a name the rule rests on is neither computed by the code nor built only from names that are: that part is the
        chart's word, and the test filled it in itself
      - the function named for it is not in the source (or no source was given)
      - a combination is missing, or a line leaves out a mode or a computed value
      - the code and the chart differ anywhere, or the rule fails on the code's values
    What it can never show: that the app draws from these functions, and that the constraints are true of the app."""
    runs = [r for r in runs if r.get("computed")]
    reads = deps(expr, chart.derived)
    by = {}
    for r in runs:
        by.update({k: v for k, v in r["computed"].items() if k in reads and k in chart.derived})
    if not by:
        return None

    def no(why):
        return {"ok": False, "why": why}
    for k, f in by.items():
        if code is None or not refs(f) and f not in code.words or not all(p in code.words for p in re.findall(r"[A-Za-z_]\w*", f)):
            return no(f"{f}, named for {k}, is not in the source" if code else "no source was given to look the functions up in")
    own = []

    def walk(n, inside):
        for x in names(n):
            if x in by:
                cut.add(x)
            elif x in chart.derived:
                walk(chart.derived[x], x)
            elif inside:
                own.append((inside, x))
    cut = set()
    walk(expr, None)
    if own:
        return no(f"{own[0][0]} reads {own[0][1]} by the chart's own rule, and no function of the code computed it")
    every, whole = ways(chart, reads)
    if not whole or not every:
        return no("too many combinations to list")
    modes, met, used = list(every[0]), set(), []
    for r in runs:
        for o in r["modes"]:
            m = o["modes"]
            if o.get("chart") not in (None, chart.name) or not cut & set(m):
                continue
            if not set(modes) <= set(m) or not all(k in m and k in r["computed"] for k in cut):
                continue                                            # an incomplete line is no test of this rule
            env = {**chart.derived, **{k: m[k] for k in modes}}
            if any(ev(("name", k), env) != m[k] for k in cut):
                return no(f"{r['id']} line {o['line']}: the code and the chart differ")
            if ev(expr, {**env, **{k: m[k] for k in cut}}) is not True:
                return no(f"{r['id']} line {o['line']}: the rule fails on the code's values")
            met.add(json.dumps([m[k] for k in modes]))
            if r["id"] not in used:
                used.append(r["id"])
    miss = [e for e in every if json.dumps([e[k] for k in modes]) not in met]
    if miss:
        return no(f"{len(every) - len(miss)} of {len(every)} combinations were run in full; missing e.g. "
                  + ", ".join(f"{k}={word(v)}" for k, v in miss[0].items()))
    try:
        needs = [k + 1 for k in needed(expr, chart.cons, chart.dims, chart.derived)]
    except TooBig:
        return no("too many combinations to see which constraints it needs")
    return {"ok": True, "of": len(every), "runs": used, "computed": sorted(cut), "needs": needs}


def observed(chart, runs, reads):
    """How much of what a rule reads the runs' {"modes"} lines looked at. A line often logs only some of the modes: it is
    sure when one allowed combination fits it, else every one that fits is a maybe. None when no line touches the rule."""
    lines = [o["modes"] for run in runs for o in run.get("modes") or [] if o.get("chart") in (None, chart.name)]
    lines = [m for m in lines if set(m) & reads]
    if not lines:
        return None
    every, whole = ways(chart, reads)
    if not every:
        return None
    full, sure, maybe = [{**chart.derived, **e} for e in every], set(), set()
    for m in {json.dumps({k: v for k, v in m.items() if k in reads}, sort_keys=True) for m in lines}:
        got = json.loads(m)
        fit = [i for i, f in enumerate(full) if all(ev(("name", k), f) == v for k, v in got.items())]
        (sure if len(fit) == 1 else maybe).update(fit)
    maybe -= sure
    never = [e for i, e in enumerate(every) if i not in sure and i not in maybe]
    keys = list(every[0])
    angles = {}
    for k in keys:
        met = {json.dumps(every[i][k]) for i in sure | maybe}
        miss = [v for v in chart.dims[k] if json.dumps(v) not in met and any(e[k] == v for e in every)]
        if miss:
            angles[k] = miss
    return {"allowed": len(every), "sure": len(sure), "maybe": len(maybe), "never": len(never), "complete": whole,
            "never_values": angles, "never_example": never[0] if never else None,
            "not_logged": [k for k in keys if not any(k in m for m in lines)]}


def check(chart: Chart, code=None, runs=()) -> dict:
    """-> {"chart", "claims", "states", "reached", "problems", "stale"}"""
    n, out, conf, stale, problems = chart.name, [], {}, [], list(chart.problems)
    own = set(re.findall(r'"([A-Za-z_]\w*)":', chart.text)) | set(chart.derived) | set(chart.dims) | set(chart.facts) \
        | {x["id"] for x in chart.rules} | {w for m in chart.ms for w in m.get("states") or []} | {t.get("event") for m in chart.ms for t in trs(m)}
    seen = {}                                                           # transition id -> (confidence, evidence)
    bad_runs, taken = [], []                                              # taken = what each walk did: (machine, run, steps)
    for run in runs:
        k = KIND.get(run["kind"], 0.8)
        for seq, (mname, steps) in enumerate(run["walks"]):
            for m in chart.ms:
                if m["name"] != mname and f"{n}/{m['name']}" != mname:
                    continue
                at, states = {steps[0].get("from") or m.get("initial")}, set(m.get("states") or [])
                path = []; taken.append((m["name"], run, path))
                for j, s in enumerate(steps):
                    hit = [t for t in trs(m) if t["from"] in at and t.get("event") == s["event"]
                           and (not s.get("to") or t["to"] == s["to"])]
                    if not hit:
                        here = " or ".join(sorted(map(str, at)))
                        i = f"{n}/{m['name']}:run {here} -{s['event']}-> {s.get('to') or '?'}"
                        old = next((b for b in bad_runs if b["id"] == i), None)
                        if old is None:
                            old = claim(i, "run", "disproved", 0, "", seen=0, first=f"{run['id']} line {s['line']}")
                            bad_runs.append(old)
                        old["seen"] += 1
                        old["evidence"] = list(dict.fromkeys([*old["evidence"], run["id"]]))
                        old["why"] = f"the code did this and the chart has no such transition (seen {old['seen']}x, first at {old['first']})"
                        if s.get("to") not in states:
                            break                                       # nobody knows where the machine is now
                        at = {s["to"]}                                  # the log says where it went: carry on from there
                        path.append((None, s.get("to")))
                        continue
                    path.append((tid(n, m, hit[0]) if len(hit) == 1 else None, s.get("to")))
                    if len(hit) == 1:                                   # two candidates show neither
                        t = tid(n, m, hit[0]); c0, e0 = seen.get(t, (0, []))
                        seen[t] = (max(c0, k), e0 + [run["id"]] if run["id"] not in e0 else e0)
                    at = {t["to"] for t in hit}
    shown, bad_modes = seen_modes(chart, runs)
    try:
        if contradicts(chart.cons, chart.dims, chart.derived):
            problems.append("the constraints contradict each other: no combination is allowed, so every rule holds for nothing")
    except ValueError as e:
        problems.append(f"constraints: {e}")
    for m in chart.ms:
        st, meta = list(m.get("states") or []), m.get("state_meta") or {}
        for t in trs(m):
            i = tid(n, m, t)
            for end in ("from", "to"):
                if t[end] not in st:
                    problems.append(f"{i}: {t[end]!r} is not a declared state")
            c, why, gone = ground(code, t.get("source"), chart.facts.get(t.get("event")), note=t.get("note"), own=own)
            stale += [(i, g) for g in gone]
            if i in seen:
                c, e = seen[i]
                cl = claim(i, "transition", "proved", c, "a run of the code took it"); cl["evidence"] = e
            else:
                cl = claim(i, "transition", lean(c), c, why)
            conf[i] = max(conf.get(i, 0), c); out.append(cl)
        for s in m.get("transient") or []:
            for e in m.get("interrupt_events") or []:
                if not any(t["from"] == s and t.get("event") == e for t in trs(m)):
                    out.append(claim(f"{n}/{m['name']}:{s} -{e}-> ?", "hole", "pending", 0,
                                     f"{e} can arrive in {s} and the chart does not say what happens"))
        dup = {}
        for t in trs(m):
            dup.setdefault((t["from"], t.get("event"), t.get("guard")), set()).add(t["to"])
        for (f, e, g), to in dup.items():
            if len(to) > 1:
                problems.append(f"{n}/{m['name']}: {f} -{e}" + (f"[{g}]" if g else "") + f"-> {' or '.join(sorted(to))}: which one? (same guard)")
        known = {m.get("initial") or (st or [None])[0]}
        while True:
            more = {t["to"] for t in trs(m) if t["from"] in known} - known
            if not more:
                break
            known |= more
        for s in st:
            if s not in known:
                problems.append(f"{n}/{m['name']}: nothing leads to state {s}")
    for t, ms in chart.traces:
        i, steps = f"{n}/trace:{t.get('id')}", t.get("steps") or []
        want = t.get("machine") or t.get("sm")
        ms = [m for m in ms if not want or m["name"] == want]
        res = [(m, *replay(m, steps, t.get("start"))) for m in ms]
        end = t.get("expect_state")
        good = [r for r in res if r[2] is None and (end is None or r[1] == {end})]
        maybe = [r for r in res if r[2] is None and end in r[1]]
        whole = None
        if good:                                                        # one walk that did exactly these steps, in this order
            m, _, _, used = good[0]
            want = [tid(n, m, x) for x in used]
            for name, run, path in taken:
                k = len(want)
                if name == m["name"] and k and len(used) == len(steps) and any(
                        [p[0] for p in path[a:a + k]] == want and path[a + k - 1][1] == (end or used[-1]["to"]) for a in range(len(path) - k + 1)):
                    if whole is None or KIND[run["kind"]] > KIND[whole["kind"]]:
                        whole = run
        if whole:
            cl = claim(i, "trace", "proved", KIND[whole["kind"]], "replays, and one run took exactly these steps in order")
            cl["evidence"] = [whole["id"]]; out.append(cl)
        elif good:
            c = min([conf.get(tid(n, good[0][0], x), 0) for x in good[0][3]] or [0])
            out.append(claim(i, "trace", lean(c), c, "replays; as solid as its weakest step" if c else "replays, but a step on the way is asserted only"))
        elif maybe:
            out.append(claim(i, "trace", "pending", 0, f"may end in {' or '.join(sorted(maybe[0][1]))}: a step needs its guard named"))
        elif res:
            m, at, stop, _ = max(res, key=lambda r: len(steps) if r[2] is None else r[2])
            out.append(claim(i, "trace", "disproved", 0, (f"step {stop + 1} ({steps[stop]}) has no transition from " if stop is not None else
                                                         f"ends in, not {end}: ") + " or ".join(sorted(map(str, at)))))
        else:
            out.append(claim(i, "trace", "pending", 0, "no machine to replay it on"))
    for x in chart.rules:
        i = f"{n}/rule:{x['id']}"
        try:
            e = parse(str(x.get("expr", "")))
            unknown = set()
            todo, reads = list(names(e)), set()
            while todo:
                w = todo.pop()
                if w in chart.derived and w not in reads:
                    reads.add(w); todo += names(chart.derived[w])
                elif w not in chart.dims and w not in chart.derived:
                    unknown.add(w)
            if unknown:
                out.append(claim(i, "invariant", "pending", 0, f"reads names the chart does not declare: {', '.join(sorted(unknown)[:4])}")); continue
            if ev(e, {}) is True:
                out.append(claim(i, "invariant", "pending", 0, "always true whatever the modes are: it says nothing")); continue
            bad = counterexample(e, chart.cons, chart.dims, chart.derived)
        except TooBig:
            out.append(claim(i, "invariant", "pending", 0, "too many combinations to check them all")); continue
        except (ValueError, RecursionError) as err:
            out.append(claim(i, "invariant", "pending", 0, f"not checkable: {err}")); continue
        if bad is not None:
            show = {k: v for k, v in bad.items() if k in names(e) or any(k in names(chart.derived[w]) for w in reads)}
            out.append(claim(i, "invariant", "disproved", 0, "fails when " + ", ".join(f"{k}={json.dumps(v)}" for k, v in show.items())))
            continue
        legs = [(w, (shown[w], "a run showed it both ways", []) if w in shown else ground(code, chart.facts.get(w), own=own)) for w in sorted(reads)] or [("the rule", ground(code, x.get("source"), note=x.get("note"), own=own))]
        if x.get("source"):
            legs = [("the rule", ground(code, x["source"], own=own))]
        stale += [(i, g) for _, l in legs for g in l[2]]
        w, (c, why, _) = min(legs, key=lambda l: l[1][0])
        cl = claim(i, "invariant", lean(c), c, f"holds in every allowed combination; {w}: {why}")
        done = exhausted(chart, e, runs, code)
        if done:
            cl["exhaustive"] = done
            if done["ok"]:
                k = 0.8                                                 # it is a test of functions, whatever kind the log says
                cl = {**cl, "verdict": lean(k) if done["needs"] else "proved", "confidence": k, "evidence": done["runs"],
                      "why": f"holds in every allowed combination, and by the log's word the code's decisions were run on all {done['of']} ({', '.join(done['computed'])})"
                             + (f"; it needs constraint {', '.join(map(str, done['needs']))}, which that run cannot show" if done["needs"] else "")}
            else:
                cl["why"] += f". The run of the code's decisions does not settle it: {done['why']}"
        look = observed(chart, runs, deps(e, chart.derived))
        if look:
            cl["observed"] = look                                   # shows the gap; it does not raise the confidence
        out.append(cl)
    out += bad_runs + bad_modes
    reached, total = 0, 0
    for m in chart.ms:
        st = list(m.get("states") or [])
        at = {m.get("initial") or (st or [None])[0]}
        while True:
            more = {t["to"] for t in trs(m) if t["from"] in at and conf.get(tid(n, m, t), 0) >= SOLID} - at
            if not more:
                break
            at |= more
        reached += len(at & set(st)); total += len(st)
    return {"chart": n, "claims": out, "states": total, "reached": reached, "problems": problems, "stale": sorted(set(stale))}


def score(claims, reached, states, extra=0) -> dict:
    """The three parts and their geometric mean (0..100). extra = claims nobody has made yet (flags in no chart)."""
    said = [c for c in claims if c["verdict"] != "pending"]
    cov = len(said) / (len(claims) + extra) if claims or extra else 0.0
    evi = sum(c["confidence"] for c in said) / len(said) if said else 0.0
    parts = [cov, evi] + ([reached / states] if states else [])
    s = 1.0
    for p in parts:
        s *= p
    return {"score": round(100 * s ** (1 / len(parts)), 1), "coverage": round(cov, 3), "evidence": round(evi, 3),
            "reach": round(reached / states, 3) if states else None}


def read_run(path, lines=None, run_id=None) -> dict:
    """A run log, JSONL. First line {"run": id, "kind": "device|simulator|test|run"}; then one line per event the code
    handled: {"machine", "event", "to"?, "from"?}. {"machine", "start": state} begins a new walk of that machine.
    {"modes": {name: value, ...}, "chart"?} is a combination the code was in (modes, derived values, or both).
    The first line may carry "computed_by_code": {derived name: function}: these values come out of that function of the
    source, not out of the test. A run of kind "test" gets no credit for a derived value it does not name there.
    lines = the log's own lines when it is not a file (path then only names it); run_id replaces the id written in it."""
    walks, cur, head, modes = [], {}, None, []
    if lines is None:
        with open(path) as f:
            lines = f.readlines()
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except ValueError:
            raise ValueError(f"{path} line {n}: not JSON") from None
        if not isinstance(d, dict):
            raise ValueError(f"{path} line {n}: not a JSON object")
        if head is None:
            if not d.get("run") or d.get("kind") not in KIND:
                raise ValueError(f"{path}: the first line must be {{\"run\": id, \"kind\": one of {', '.join(KIND)}}}")
            head = d; continue
        if isinstance(d.get("modes"), dict):
            modes.append({"modes": d["modes"], "chart": d.get("chart"), "line": n}); continue
        m = d.get("machine")
        if not m or not (d.get("event") or d.get("start")):
            raise ValueError(f"{path} line {n}: needs \"machine\" and \"event\" (or \"start\")")
        if d.get("start"):
            cur[m] = {"from": d["start"], "steps": None}; continue
        w = cur.get(m)
        if w is None or w["steps"] is None:
            steps = []; walks.append((m, steps))
            step = {**d, "line": n, "from": d.get("from") or (w or {}).get("from")}
            cur[m] = {"steps": steps}
        else:
            steps, step = w["steps"], {**d, "line": n}
        steps.append(step)
    if head is None:
        raise ValueError(f"{path}: empty run log")
    by = head.get("computed_by_code") or {}
    if not isinstance(by, dict) or not all(isinstance(v, str) and v for v in by.values()):
        raise ValueError(f"{path}: computed_by_code is {{derived name: the function in the source that computed it}}")
    return {"id": run_id or str(head["run"]), "kind": head["kind"], "computed": by, "walks": walks, "modes": modes}


def gate(charts, code=None, runs=(), baseline=None, implicit=False) -> dict:
    """Check every chart and score them together as one grand machine."""
    done = [check(c, code, runs) for c in charts]
    all_claims = [x for d in done for x in d["claims"]]
    seams, kinds = [], {}
    for c in charts:
        for k, v in c.dims.items():
            kinds.setdefault(k, {}).setdefault(json.dumps(v), []).append(c.name)
    for k, v in sorted(kinds.items()):
        if len(v) > 1:
            seams.append(f"{k} has different values in " + " / ".join(", ".join(x) for x in v.values()))
    ids = {x["id"] for x in all_claims}
    dropped = []
    if baseline:
        retired = {r for c in charts for r in c.retired if c.retired[r]}
        here = {c.name for c in charts}
        for x in baseline.get("claims") or []:
            if x["id"] not in ids and x["id"] not in retired and x["kind"] not in ("hole", "run") and x["id"].split("/", 1)[0] in here:
                dropped.append(claim(x["id"], x["kind"], "pending", 0, "was claimed in the baseline and is gone; list it in \"retired\" with a why"))
        all_claims += dropped
    reached, states = sum(d["reached"] for d in done), sum(d["states"] for d in done)
    r = {"grand": score(all_claims, reached, states), "claims": all_claims, "dropped": len(dropped), "seams": seams,
         "runs": [x["id"] for x in runs],
         "charts": [{"chart": d["chart"], **score(d["claims"], d["reached"], d["states"]), "claims": len(d["claims"]),
                     "disproved": sum(x["verdict"] == "disproved" for x in d["claims"]), "problems": d["problems"],
                     "stale": d["stale"]} for d in done]}
    heard = {m for run in runs for m, _ in run["walks"]}
    mine = {a for c in charts for m in c.ms for a in (m["name"], f"{c.name}/{m['name']}")}
    r["unheard"] = sorted(heard - mine)
    if baseline:
        r["was"] = baseline.get("grand")
    if implicit and code:
        said = set(re.findall(r"[A-Za-z_]\w*", " ".join(c.text for c in charts)))
        un = {f: sorted(v - said) for f, v in code.flags.items() if v - said}
        total = sum(len(v) for v in code.flags.values())
        miss = sum(len(v) for v in un.values())
        r["implicit"] = {"flags": total, "charted": total - miss, "files": sorted(un.items(), key=lambda kv: -len(kv[1])),
                         "grand": score(all_claims, reached, states, miss)}
    return r


def todo(r, top=8) -> list:
    """What to do next, most useful first: what is wrong, then the one run that would settle the most, then gaps."""
    by = {}
    for x in r["claims"]:
        by.setdefault(x["verdict"].split(":")[0], []).append(x)
    out = [f"FIX    {x['id']}: {x['why']}" for x in by.get("disproved", [])]
    for c in r["charts"]:
        for i, g in c["stale"]:
            out.append(f"CITE   {i}: {g} is not in the source any more")
    runs = {}
    for x in r["claims"]:
        if x["kind"] == "transition" and x["verdict"] != "proved":
            runs[x["id"].split(":")[0]] = runs.get(x["id"].split(":")[0], 0) + 1
    out += [f"RUN    {m}: one logged run through it can settle up to {n} transitions" for m, n in sorted(runs.items(), key=lambda kv: -kv[1])[:3]]
    out += [f"SAY    {x['id']}: {x['why']}" for x in r["claims"] if x["kind"] == "hole"]
    return out[:top]


def word(v):
    return v if isinstance(v, str) else json.dumps(v)


def fmt(r, top=8) -> str:
    def line(s):
        return f"{s['score']:5.1f}  coverage {s['coverage']:.2f}  evidence {s['evidence']:.2f}  reach " + ("  - " if s["reach"] is None else f"{s['reach']:.2f}")
    n = {}
    for x in r["claims"]:
        k = x["verdict"].split(":")[0].replace("inconclusive_lean_proved", "leaning"); n[k] = n.get(k, 0) + 1
    out = [f"GRAND MACHINE {line(r['grand'])}   ({len(r['charts'])} chart(s), {len(r['claims'])} claims: "
           + ", ".join(f"{n[k]} {k}" for k in ("proved", "leaning", "pending", "disproved") if k in n) + ")"]
    held = {k: [x for x in r["claims"] if x["kind"] == k] for k in ("invariant", "trace")}
    good = {k: sum(x["why"].startswith(("holds", "replays")) for x in v) for k, v in held.items()}
    out.append(f"  the design itself: {good['invariant']} of {len(held['invariant'])} rules hold in every allowed combination, "
               f"{good['trace']} of {len(held['trace'])} traces replay (that says nothing about the code yet)")
    out += [f"    not counted: {x['id']}: {x['why']}" for x in held["invariant"] + held["trace"]
            if not x["why"].startswith(("holds", "replays")) and x["verdict"] != "disproved"][:top]      # the disproved ones are under NEXT
    if r.get("was"):
        out.append(f"  baseline was {r['was']['score']}; {r['dropped']} claim(s) vanished without a reason and count as pending")
    if "implicit" in r:
        i = r["implicit"]
        out.append(f"WITH THE CODE {line(i['grand'])}   ({i['charted']} of {i['flags']} true/false flags in the code are named in a chart)")
    for c in sorted(r["charts"], key=lambda c: c["score"]):
        out.append(f"  {c['chart'][:34]:34} {line(c)}  {c['claims']:4} claims" + (f"  {c['disproved']} DISPROVED" if c["disproved"] else "")
                   + (f"  {len(c['stale'])} stale" if c["stale"] else "") + (f"  {len(c['problems'])} problem(s)" if c["problems"] else ""))
    probs = [p for c in r["charts"] for p in c["problems"]] + r["seams"] + [f"a run names machine {m}, which is in no chart here" for m in r["unheard"]]
    out += [f"  problem: {p}" for p in probs[:top]] + ([f"  ... {len(probs) - top} more problem(s) in --json"] if len(probs) > top else [])
    looked = sorted((x for x in r["claims"] if x.get("observed")), key=lambda x: x["observed"]["sure"] / x["observed"]["allowed"])
    if looked:
        out.append("SEEN IN RUNS (allowed ways the modes a rule reads can be; it held in all that were seen)")
    for x in looked[:top]:
        o = x["observed"]
        out.append(f"  {x['id']}: {o['sure']} of {o['allowed']} for sure" + (f", {o['maybe']} maybe" if o["maybe"] else "") + f", {o['never']} never"
                   + ("" if o["complete"] else " (INCOMPLETE: too many ways to list)"))
        if o["never_values"]:
            out.append("      never seen: " + "; ".join(f"{k}={' or '.join(word(v) for v in vs)}" for k, vs in o["never_values"].items()))
        elif o["never_example"]:
            out.append("      never seen, e.g.: " + ", ".join(f"{k}={word(v)}" for k, v in o["never_example"].items()))
        if o["not_logged"]:
            out.append(f"      no run logs {', '.join(o['not_logged'])}")
    t = todo(r, top)
    if t:
        out += ["NEXT"] + ["  " + x for x in t]
    if "implicit" in r and r["implicit"]["files"]:
        out += ["FLAGS IN NO CHART (an implicit machine each, most first)"]
        out += [f"  {f}: {len(v)} ({', '.join(v[:5])}{', ...' if len(v) > 5 else ''})" for f, v in r["implicit"]["files"][:5]]
    return "\n".join(out)


def load(lib, targets) -> list:
    """Charts from library cells (id or glob, adapter matrix.statechart) and / or chart files."""
    import fnmatch
    from .cmd import fill_box
    out, seen = [], set()
    for t in targets:
        if os.path.isfile(t):
            found = [(os.path.splitext(os.path.basename(t))[0], {"path": t})]
        else:
            found = []
            for c in (lib.get(i) for i in sorted(lib.cells)):
                ld = (c.d.get("body") or {}).get("load") if isinstance(c.d.get("body"), dict) else None
                if fnmatch.fnmatch(c.id, t) and isinstance(ld, dict) and ld.get("adapter") == "matrix.statechart":
                    found.append((c.id.split("/", 1)[-1], fill_box(ld.get("spec") or {}, f"{c.id}: ")))
            if not found:
                raise ValueError(f"{t}: no chart file and no library cell with the matrix.statechart adapter")
        for name, spec in found:
            if name not in seen:
                seen.add(name); out.append(Chart(name, spec))
    return out
