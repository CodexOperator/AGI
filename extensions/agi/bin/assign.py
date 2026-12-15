#!/usr/bin/env python3
"""assign.py -- lend a perpetual post to a task, without touching the post.

A post is perpetual: its row in config:posts (name, role, parent, `grow`, `roots`) is its home and this file never writes
it. An ASSIGNMENT is a signed, dated loan on top: for this task, until then, this post may work under these roots and mint
these types. So the standing set of posts stays small and one post can serve many goals, one after the other or several
at once (doc:brainstorm-unify §2: a dispatch ISSUES the roots, the row holds only the ceiling).

  SCOPE(post, task) = grow(assignment) x closure(roots(assignment))      no task named: the row's own grow and roots

The bound is the ISSUER's ceiling, never the post's: whoever stands above the post in the `parent` chain may lend it
anywhere they themselves may work, and never wider (attenuation). An assignment counts only while all of this holds, and
it is judged again at every read, so nothing has to be revoked by hand when a row changes:
  signed by the key in the issuer's row · the issuer still stands above the post · roots and grow still inside the
  issuer's row · not past `until` · not closed (closing is a second signed file by the issuer, or anyone above them)

Records are files in .agi/comms/assignments/ (<id>.json, <id>.close.json), never edited after they are written.
NOT WIRED: the grow gate (engine pieces `agi-at` / `agi-turn`) still reads the row alone; `check` is the same question
answered here, for that gate to ask once the owner wants it. Same grade as every seat signature: a spoofing guard.

  assign.py issue POST --by ISSUER --task ID --root ID [--root ID] [--grow TYPE,..] [--hours 24] [--key FILE]
  assign.py check POST TYPE PARENT [PARENT] [--task ID]      exit 0 = in scope, 6 = outside, with the reason
  assign.py list [POST]      assign.py close ID --by ISSUER [--key FILE]
  assign.py who ROOT TYPE [--by ISSUER]                       which standing post fits: home scope first, least loaded first
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import secrets
import sys
from pathlib import Path

BIN = Path(__file__).resolve().parent
for _p in (str(BIN), str(BIN.parent / "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import seatsig  # noqa: E402

ID = re.compile(r"^[0-9]{8}T[0-9]{6}-[0-9a-f]{6}$")
NAME = re.compile(r"^[A-Za-z0-9][\w.-]{0,80}$")
MAX_HOURS = 24 * 30


class Refused(ValueError):
    """Said by name; nothing was written."""


def _now():
    return datetime.datetime.now(datetime.timezone.utc)


class Graph:
    """Who is under whom, for nodes (parents) and posts (parent)."""

    def __init__(self, root, rows=None):
        self.root = Path(root)
        if rows is None:
            import geometry_config
            rows = geometry_config.load_rows(self.root)
        self.rows = {r["name"]: r for r in rows if r.get("name")}
        self.parents, self.status = {}, {}
        for p in (self.root / "nodes").rglob("*.md"):
            try:
                head = p.read_text(encoding="utf-8", errors="replace").split("\n---", 1)[0]
            except OSError:
                continue
            m = re.search(r"^id:\s*[\"']?([^\"'\s]+)", head, re.M)
            if not m:
                continue
            block = re.search(r"^parents:[ \t]*(\[[^\]\n]*\]|(?:\n[ \t]*- .*)*)", head, re.M)
            self.parents[m.group(1)] = re.findall(r"[A-Za-z_]+:[^\s\"',\]]+", block.group(1)) if block else []

    def under(self, node, roots) -> bool:
        """node is one of roots, or has one above it."""
        if "*" in roots:
            return node in self.parents
        seen, todo = set(), [node]
        while todo:
            n = todo.pop()
            if n in roots and n in self.parents:
                return True
            if n not in seen:
                seen.add(n)
                todo += self.parents.get(n, [])
        return False

    def above(self, post) -> list:
        """The posts above `post`, nearest first. Members of a council stand where the council stands, but not above
        each other."""
        out, todo = [], [post]
        while todo:
            p = self.rows.get(todo.pop(0), {}).get("parent")
            if p and p not in out and p != post:
                out.append(p)
                todo += [p]
                mem = self.rows.get(p, {}).get("members") or []
                out += [m for m in mem if m not in out] if post not in mem else []      # peers do not command each other
        return out

    def ceiling(self, post):
        r = self.rows.get(post) or {}
        return list(r.get("grow") or []), list(r.get("roots") or [])


def _canon(rec) -> bytes:
    return json.dumps({k: v for k, v in rec.items() if k != "sig"}, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def _sign(rec, key_file):
    k = json.loads(Path(key_file).read_text())
    s = seatsig.get(k.get("scheme") or seatsig.DEFAULT_SCHEME)
    priv = bytes.fromhex(k["priv_hex"])
    return f"{s.name}:{seatsig.fingerprint(s.public_from_secret(priv))}:{s.sign(priv, _canon(rec)).hex()}"


def _signed_by(g, rec, who) -> str | None:
    """None when the signature is the one of who's row; else what is wrong."""
    row = g.rows.get(who) or {}
    if not row.get("pubkey"):
        return f"{who} has no pubkey in its row"
    try:
        scheme, fp, hx = rec["sig"].split(":")
        pub = bytes.fromhex(row["pubkey"])
        if fp != seatsig.fingerprint(pub) or not seatsig.get(scheme).verify(pub, _canon(rec), bytes.fromhex(hx)):
            return f"the signature is not {who}'s"
    except (KeyError, ValueError, AttributeError):
        return "unsigned or unreadable signature"
    return None


def _bounds(g, rec) -> str | None:
    """None when the issuer may lend this post this far, else why not."""
    post, by = rec["post"], rec["by"]
    if post not in g.rows:
        return f"no post {post}"
    if by not in g.rows:
        return f"no post {by}"
    if by not in g.above(post):
        return f"{by} does not stand above {post} ({' < '.join([post, *g.above(post)]) or post})"
    grow, roots = g.ceiling(by)
    wide = [t for t in rec["grow"] if "*" not in grow and t not in grow]
    if wide:
        return f"{by} may not mint {', '.join(wide)} itself"
    out = [r for r in rec["roots"] if r != "*" and not g.under(r, roots)]
    if out:
        return f"{', '.join(out)} is not a live node under {by}'s own roots ({', '.join(roots) or 'none'})"
    if "*" in rec["roots"] and "*" not in roots:
        return f"{by}'s own roots are not *"
    return None


def _dir(root) -> Path:
    return Path(root) / "comms" / "assignments"


def _write(path: Path, rec):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)      # never over an old record
    with os.fdopen(fd, "w") as f:
        json.dump(rec, f, indent=1, sort_keys=True)


def issue(g, post, by, task, roots, grow, hours, key_file) -> dict:
    if not roots:
        raise Refused("name at least one root: what may the post work under?")
    if not 0 < hours <= MAX_HOURS:
        raise Refused(f"hours must be above 0 and at most {MAX_HOURS}: a loan ends; a standing change is a change of the row")
    if task not in g.parents:
        raise Refused(f"no live node {task}: the task is a node, so the record says what the loan was for")
    now = _now()
    rec = {"v": 1, "id": now.strftime("%Y%m%dT%H%M%S-") + secrets.token_hex(3), "post": post, "by": by, "task": task,
           "roots": sorted(set(roots)), "grow": sorted(set(grow)), "at": now.isoformat(timespec="seconds"),
           "until": (now + datetime.timedelta(hours=hours)).isoformat(timespec="seconds")}
    bad = _bounds(g, rec)
    if bad:
        raise Refused(bad)
    rec["sig"] = _sign(rec, key_file)
    bad = _signed_by(g, rec, by)
    if bad:
        raise Refused(f"{bad} (key file {key_file})")
    _write(_dir(g.root) / f"{rec['id']}.json", rec)
    return rec


def close(g, aid, by, key_file) -> dict:
    if not ID.match(aid):
        raise Refused(f"{aid!r} is no assignment id")
    try:
        rec = json.loads((_dir(g.root) / f"{aid}.json").read_text())
    except (OSError, ValueError):
        raise Refused(f"no assignment {aid}") from None
    if by != rec["by"] and by not in g.above(rec["by"]):
        raise Refused(f"{by} neither issued it nor stands above {rec['by']}")
    out = {"v": 1, "closes": aid, "by": by, "at": _now().isoformat(timespec="seconds")}
    out["sig"] = _sign(out, key_file)
    bad = _signed_by(g, out, by)
    if bad:
        raise Refused(bad)
    _write(_dir(g.root) / f"{aid}.close.json", out)
    return out


def judge(g, rec, now=None) -> str:
    """'active', or why this record does not count."""
    try:
        bad = _signed_by(g, rec, rec["by"]) or _bounds(g, rec)
        if bad:
            return bad
        if (now or _now()) >= datetime.datetime.fromisoformat(rec["until"]):
            return f"ended {rec['until']}"
        c = _dir(g.root) / f"{rec['id']}.close.json"
        if c.exists():
            end = json.loads(c.read_text())
            by = end.get("by")
            if end.get("closes") == rec["id"] and (by == rec["by"] or by in g.above(rec["by"])) and not _signed_by(g, end, by):
                return f"closed by {by} {end['at']}"
        return "active"
    except (KeyError, ValueError, TypeError) as e:
        return f"not readable: {e!r}"


def load(g, post=None) -> list:
    """[(record, state)], oldest first."""
    out = []
    d = _dir(g.root)
    for p in sorted(d.glob("*.json")) if d.is_dir() else []:
        if p.name.endswith(".close.json"):
            continue
        try:
            rec = json.loads(p.read_text())
        except ValueError:
            continue
        if not isinstance(rec, dict) or rec.get("id") != p.stem or (post and rec.get("post") != post):
            continue
        out.append((rec, judge(g, rec)))
    return out


def scope(g, post, task=None):
    """(grow, roots, where it comes from). A task named without a live assignment has no scope at all: fail closed."""
    if task is None:
        grow, roots = g.ceiling(post)
        return grow, roots, "its row"
    live = [r for r, s in load(g, post) if s == "active" and r["task"] == task]
    if not live:
        return [], [], f"no live assignment for {task}"
    r = live[-1]                                    # the newest one stands; two loans are never added up
    return r["grow"], r["roots"], f"assignment {r['id']} by {r['by']}"


def allowed(g, post, ntype, parents, task=None):
    """The gate's question. -> (bool, reason)"""
    grow, roots, src = scope(g, post, task)
    if not roots or not grow:
        return False, f"{post}: {src}" if task else f"{post} has no grow or roots in its row"
    if "*" not in grow and ntype not in grow:
        return False, f"{post} may not mint {ntype} under {src} (it may: {', '.join(grow)})"
    if not parents:
        return False, "a node needs a parent to be placed under"
    out = [p for p in parents if not g.under(p, roots)]
    if out:
        return False, f"{', '.join(out)} is outside {', '.join(roots)} ({src})"
    return True, src


def who(g, root_id, ntype, by=None) -> list:
    """Standing posts that could take work of this type under this node, best fit first."""
    if root_id not in g.parents:
        raise Refused(f"no live node {root_id}")
    busy = {}
    for r, s in load(g):
        if s == "active":
            busy[r["post"]] = busy.get(r["post"], 0) + 1
    out = []
    for n, r in g.rows.items():
        if not r.get("boot") or r.get("role") in ("council", "prime_director") or n == by:
            continue
        home = allowed(g, n, ntype, [root_id])[0]
        lend = [p for p in ([by] if by else g.above(n)) if p in g.above(n)
                and not _bounds(g, {"post": n, "by": p, "roots": [root_id], "grow": [ntype]})]
        if home or lend:
            wide = "*" in (g.ceiling(n)[1])
            out.append({"post": n, "fit": "home" if home else "loan", "load": busy.get(n, 0), "lend_by": lend[:1], "wide": wide})
    return sorted(out, key=lambda x: (x["load"], x["fit"] != "home", x["wide"], x["post"]))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lend a perpetual post to a task")
    ap.add_argument("--graph", help="the .agi folder (default: the nearest)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("issue"); s.add_argument("post"); s.add_argument("--by", required=True); s.add_argument("--task", required=True)
    s.add_argument("--root", action="append", default=[]); s.add_argument("--grow", default="experiment,verdict,doc")
    s.add_argument("--hours", type=float, default=24); s.add_argument("--key")
    s = sub.add_parser("check"); s.add_argument("post"); s.add_argument("type"); s.add_argument("parent", nargs="+"); s.add_argument("--task")
    s = sub.add_parser("list"); s.add_argument("post", nargs="?")
    s = sub.add_parser("close"); s.add_argument("id"); s.add_argument("--by", required=True); s.add_argument("--key")
    s = sub.add_parser("who"); s.add_argument("root"); s.add_argument("type"); s.add_argument("--by")
    a = ap.parse_args(argv)
    if a.graph:
        root = Path(a.graph)
    else:
        import metrics
        root = metrics._find_root(Path.cwd())
    g = Graph(root)
    try:
        if a.cmd in ("issue", "close"):
            if not NAME.match(a.by):
                raise Refused(f"{a.by!r} is no post name")
            key = a.key or root / "sessions" / f"{a.by}.key"
            if not Path(key).is_file():
                raise Refused(f"no key file {key}; name the issuer's with --key")
        if a.cmd == "issue":
            r = issue(g, a.post, a.by, a.task, a.root, [x for x in a.grow.split(",") if x], a.hours, key)
            print(f"{r['id']}: {r['post']} lent to {r['task']} by {r['by']} until {r['until']}\n"
                  f"  under {', '.join(r['roots'])}; may mint {', '.join(r['grow'])}")
        elif a.cmd == "close":
            close(g, a.id, a.by, key); print(f"{a.id} closed by {a.by}")
        elif a.cmd == "check":
            ok, why = allowed(g, a.post, a.type, a.parent, a.task)
            print(("in scope: " if ok else "OUTSIDE: ") + why)
            return 0 if ok else 6
        elif a.cmd == "list":
            for r, st in load(g, a.post):
                print(f"{r['id']}  {r['post']} -> {r['task']}  under {', '.join(r['roots'])}  [{st}]")
        else:
            for x in who(g, a.root, a.type, a.by)[:15]:
                print(f"{x['post']:26} {x['fit']:5} {x['load']} live loan(s)" + (f"   lent by {x['lend_by'][0]}" if x["fit"] == "loan" else ""))
    except (Refused, KeyError) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
