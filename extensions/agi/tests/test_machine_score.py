"""Tests for bin/machine_score.py -- the triad score and the machines written in nodes.

Few on purpose: one logged run of the real evidence gate settles its whole chart (`gate_log`), so there is no test per
transition. `python3 extensions/agi/tests/test_machine_score.py` prints that log for an experiment node."""
import json
import sys
from pathlib import Path

BIN = Path(__file__).resolve().parents[1] / "bin"
NODES = Path(__file__).resolve().parents[3] / ".agi" / "nodes"
sys.path.insert(0, str(BIN))
import evidence_gate  # noqa: E402
import machine_score  # noqa: E402

CASES = [  # what goes in -> the chart's event; the state is read off the gate's own result
    ("open", "pending", [], False), ("open", "inconclusive_lean_proved:60", ["synthetic"], False),
    ("decisiveWithRun", "proved", ["exp:real"], False), ("decisiveNoRun", "proved", ["exp:gone"], False),
    ("decisiveNoRun", "disproved", 3, False), ("decisiveBadEntry", "proved", ["synthetic", "exp:real"], False),
    ("decisiveBypassed", "proved", [], True),
]


def gate_log():
    """Run the real gate over CASES and write down where each verdict ended up."""
    out = [{"run": "evidence-gate", "kind": "run"}]
    for event, verdict, runs, bypass in CASES:
        r = evidence_gate.apply_gate(verdict, runs, bypass=bypass, corpus=frozenset({"exp:real"}))
        to = "rejected" if r.rejected else "demoted" if r.demoted else "bypassed" if r.bypassed else "kept"
        out += [{"machine": "evidenceGate", "start": "requested"}, {"machine": "evidenceGate", "event": event, "to": to}]
    return [json.dumps(x) for x in out]


def _graph(tmp, chart=None, log=None, kind="run"):
    n = Path(tmp) / "nodes"
    for d in ("doc", "experiment"):
        (n / d).mkdir(parents=True, exist_ok=True)
    chart = chart or {"explicit": [{"name": "m", "initial": "a", "states": ["a", "b"],
                                    "transitions": [{"from": "a", "to": "b", "event": "go"}]}]}
    (n / "doc" / "c.md").write_text(f"---\nid: doc:c\ntype: doc\n---\n```json sm-spec\n{json.dumps(chart)}\n```\n")
    if log is not None:
        (n / "experiment" / "r.md").write_text(
            f'---\nid: exp:r\ntype: experiment\n---\n```jsonl sm-run\n{{"run": "x", "kind": "{kind}"}}\n{log}\n```\n')
    return n


def test_a_run_in_an_experiment_node_proves_a_transition_and_passes_the_gate(tmp_path):
    r = machine_score.gate(_graph(tmp_path, log='{"machine": "m", "event": "go"}'), [])
    c = r["claims"][0]
    assert (c["verdict"], c["evidence"], r["ungated"]) == ("proved", ["exp:r"], [])


def test_a_chart_alone_proves_nothing_and_a_contradicting_run_disproves(tmp_path):
    assert machine_score.gate(_graph(tmp_path), [])["claims"][0]["verdict"] == "pending"
    r = machine_score.gate(_graph(tmp_path, log='{"machine": "m", "event": "stop"}'), [])
    assert [c["verdict"] for c in r["claims"]] == ["pending", "disproved"]


def test_a_broken_block_is_a_problem_not_a_skip(tmp_path):
    n = _graph(tmp_path)
    (n / "doc" / "bad.md").write_text("---\nid: doc:bad\ntype: doc\n---\n```json sm-spec\n{nope\n```\n")
    assert len(machine_score.gate(n, [])["problems"]) == 1


def test_a_small_chart_moves_the_triad_only_by_its_share_of_the_code():
    full = {"coverage": 1.0, "evidence": 1.0, "reach": 1.0}
    score = lambda fine, w: machine_score.triad(0.25, 1.0, fine, w)["triad_score"]  # noqa: E731
    assert score(None, 0.0) == score(full, 0.0) == 50.0
    assert 50.0 < score(full, 0.01) < 51.0                 # one perfect chart of a hundred files: a nudge
    assert score(full, 1.0) == 100.0                       # everything charted: the fine grain speaks
    assert score({**full, "coverage": 0.01}, 0.5) < 50.0   # charting badly costs, it never pays


def test_the_evidence_gate_does_what_its_chart_says():
    """The live gate against the chart in doc:matrix-meld: every transition taken, nothing the chart does not allow."""
    charts, _, problems = machine_score.read_graph(NODES)
    chart = [c for c in charts if c.name == "doc:matrix-meld"]
    assert chart and not problems
    run = machine_score.machine.read_run("live", gate_log(), "live")
    r = machine_score.machine.gate(chart, machine_score.machine.Code(BIN), [run])
    moves = [c for c in r["claims"] if c["kind"] == "transition"]
    assert moves and all(c["verdict"] == "proved" for c in moves)
    assert not [c for c in r["claims"] if c["verdict"] == "disproved"]


if __name__ == "__main__":
    print("\n".join(gate_log()))
