#!/usr/bin/env python3
"""machine_score.py -- the triad score: the graph's evidence rule, applied one grain finer.

A node says what was decided. A state machine written in a node's body says it transition by transition, so each small
claim can carry its own verdict / confidence / evidence_runs instead of one verdict standing for a whole chain.

  chart   a fenced ```json sm-spec block in any live node       its name is the node id
  run     a fenced ```jsonl sm-run block in an `experiment`     its id is the node id, so a `proved` transition cites
          node: what the real code did, one line per event      evidence_runs that resolve (goal:g3.1), never a bare count

Two grains, three parts, one number 0..100 (the weighted geometric mean of the parts; each part blends its two grains):
  coverage   outcome_coverage (capped at 1)                    x  claims with a verdict / all claims
  evidence   confidence of evidence-backed asserting verdicts  x  mean confidence of the claims with a verdict
  reach      --                                                   states reachable over solid transitions / all states
The fine grain weighs w = the share of the engine's code files some chart cites as a source: part = coarse^(1-w) x fine^w,
and reach counts w of a part. So one tidy little chart cannot lift the score of a whole project (without w the first
11-claim chart took it from 21 to 57), no number of claims drowns the chains, and with no chart the coarse grain stands alone. It is a secondary metric: `metric_primary` is the
owner's config line and this file never touches it.

`src/machine.py` is carried unchanged from CodexOperator/matrix-skills (mx/machine.py): matrix skills face forward (what to
do next), the graph faces backward (what happened), and both read the same charts with the same rule."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BIN = Path(__file__).resolve().parent
for _p in (str(BIN), str(BIN.parent / "src")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import machine  # noqa: E402
from evidence_gate import apply_gate, build_corpus, normalize_evidence_runs  # noqa: E402

SPEC = re.compile(r"^```json sm-spec[^\n]*\n(.*?)^```", re.M | re.S)
RUN = re.compile(r"^```jsonl sm-run[^\n]*\n(.*?)^```", re.M | re.S)
NODE_ID = re.compile(r"""^id:\s*["']?([^"'\s]+)""", re.M)


def read_graph(nodes_dir: Path):
    """-> (charts, runs, problems) written in the live nodes. A block that does not parse is a problem, never a skip."""
    charts, runs, problems = [], [], []
    for p in sorted(Path(nodes_dir).rglob("*.md")):
        if "deprecated" in p.relative_to(nodes_dir).parts:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if "sm-spec" not in text and "sm-run" not in text:
            continue
        m = NODE_ID.search(text.split("\n---", 1)[0])
        nid = m.group(1) if m else p.stem
        for i, b in enumerate(SPEC.findall(text)):
            try:
                charts.append(machine.Chart(nid + (f"#{i + 1}" if i else ""), {"spec": json.loads(b)}))
            except (ValueError, KeyError, TypeError, AttributeError) as e:
                problems.append(f"{nid}: sm-spec block {i + 1}: {e}")
        if p.parent.name == "experiment":
            for i, b in enumerate(RUN.findall(text)):
                try:
                    runs.append(machine.read_run(nid, b.splitlines(), nid))
                except ValueError as e:
                    problems.append(f"{nid}: sm-run block {i + 1}: {e}")
    return charts, runs, problems


def gate(nodes_dir: Path, code_dirs) -> dict | None:
    """The charts of the graph checked as one machine, every `proved` put through the same evidence gate as a node."""
    charts, runs, problems = read_graph(nodes_dir)
    if not charts and not problems:
        return None
    code = None
    for d in code_dirs:
        if Path(d).is_dir():
            c = machine.Code(d)
            if code is None:
                code = c
            else:
                code.words |= c.words
                code.files += c.files
    r = machine.gate(charts, code, runs)
    corpus = build_corpus(nodes_dir)
    r["ungated"] = [c["id"] for c in r["claims"] if c["verdict"] == "proved"
                    and apply_gate("proved", c["evidence"], corpus=corpus).verdict != "proved"]
    r["problems"] = problems + [p for c in r["charts"] for p in c["problems"]]
    return r


def coarse(nodes_dir: Path, iter_frontmatter, outcome_coverage: float) -> tuple[float, float]:
    """(coverage, evidence) of the node grain: evidence_fraction with each backed verdict weighted by its confidence."""
    corpus = build_corpus(nodes_dir)
    asserting, credit = 0, 0.0
    for _f, fm in iter_frontmatter(nodes_dir):
        v = fm.get("verdict")
        if not isinstance(v, str) or not v.strip() or v.strip() == "pending":
            continue
        asserting += 1
        if normalize_evidence_runs(fm.get("evidence_runs"), corpus=corpus) >= 1:
            c = fm.get("confidence")
            credit += min(max(float(c), 0.0), 1.0) if isinstance(c, (int, float)) and not isinstance(c, bool) else 0.5
    return min(outcome_coverage, 1.0), credit / asserting if asserting else 0.0


def charted_share(charts, code_dir) -> float:
    """Share of the code files (tests aside) that a `source` in some chart names by file name."""
    cited = set()
    for c in charts:
        src = [*c.facts.values(), *(x.get("source") for x in c.rules), *(t.get("source") for m in c.ms for t in machine.trs(m))]
        cited |= {w for s in src if s for w in re.findall(r"[A-Za-z_]\w*", s)}
    stems = [p.stem for d in ("bin", "src") for p in (Path(code_dir) / d).rglob("*.py")
             if not p.stem.startswith(("test_", "__")) and "legacy" not in p.parts]
    return sum(s in cited for s in stems) / len(stems) if stems else 0.0


def triad(cov: float, evi: float, fine: dict | None, share: float = 0.0) -> dict:
    w = share if fine else 0.0
    blend = lambda a, b: a if not w else a ** (1 - w) * b ** w  # noqa: E731
    parts = {"coverage": blend(cov, fine["coverage"] if fine else 0), "evidence": blend(evi, fine["evidence"] if fine else 0)}
    s, n = parts["coverage"] * parts["evidence"], 2.0
    if w and fine["reach"] is not None:
        parts["reach"] = fine["reach"]
        s, n = s * fine["reach"] ** w, n + w
    return {"triad_score": round(100 * s ** (1 / n), 1), **{f"triad_{k}": round(v, 3) for k, v in parts.items()},
            "triad_charted_share": round(w, 4)}


def machine_stats(root: Path, iter_frontmatter, outcome_coverage: float) -> dict:
    """The METRIC rows `metrics.compute` adds. Counts whose only healthy value is 0: disproved, ungated, problems."""
    nodes = Path(root) / "nodes"
    r = gate(nodes, [BIN.parent])
    out = triad(*coarse(nodes, iter_frontmatter, outcome_coverage), r["grand"] if r else None,
                charted_share(read_graph(nodes)[0], BIN.parent) if r else 0.0)
    n = {"proved": 0, "disproved": 0, "pending": 0}
    for c in r["claims"] if r else []:
        if c["verdict"] in n:
            n[c["verdict"]] += 1
    out.update({"machine_charts": len(r["charts"]) if r else 0, "machine_claims": len(r["claims"]) if r else 0,
                "machine_score": r["grand"]["score"] if r else 0.0, **{f"machine_{k}": v for k, v in n.items()},
                "machine_ungated": len(r["ungated"]) if r else 0, "machine_problems": len(r["problems"]) if r else 0})
    return out


def main(argv=None) -> int:
    import metrics
    ap = argparse.ArgumentParser(description="Score the state machines written in the graph's nodes")
    ap.add_argument("--root", help="the .agi folder (default: the nearest)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    root = Path(a.root) if a.root else metrics._find_root(Path.cwd())
    r = gate(root / "nodes", [BIN.parent])
    if r is None:
        print("no sm-spec block in any live node")
        return 0
    print(json.dumps(r, indent=1) if a.json else machine.fmt(r))
    for p in r["problems"]:
        print(f"problem: {p}", file=sys.stderr)
    return 1 if r["problems"] or r["ungated"] or any(c["verdict"] == "disproved" for c in r["claims"]) else 0


if __name__ == "__main__":
    sys.exit(main())
