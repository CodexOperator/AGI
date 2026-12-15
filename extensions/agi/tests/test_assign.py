"""Tests for bin/assign.py: a loan never goes wider than its issuer, and stops counting by itself when anything under it
changes. Keys are placeholders made here."""
import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))
import assign  # noqa: E402
import seatsig  # noqa: E402


def _world(tmp):
    tmp = Path(tmp)
    (tmp / "nodes" / "goal").mkdir(parents=True)
    for n, p in (("a", None), ("a1", "a"), ("a2", "a"), ("b", None), ("b1", "b")):
        (tmp / "nodes" / "goal" / f"{n}.md").write_text(f"---\nid: goal:{n}\ntype: goal\nparents:\n" + (f"  - goal:{p}\n" if p else "") + "---\nx\n")
    s, keys, rows = seatsig.get(seatsig.DEFAULT_SCHEME), {}, []
    for name, parent, grow, roots in (("master", "owner", ["*"], ["*"]), ("lead", "master", ["idea", "doc"], ["goal:a"]),
                                      ("worker", "lead", ["doc"], ["goal:a1"]), ("other", "master", ["doc"], ["goal:b"])):
        priv, pub = s.keygen()
        keys[name] = tmp / f"{name}.key"
        keys[name].write_text(json.dumps({"scheme": s.name, "priv_hex": priv.hex()}))
        rows.append({"name": name, "parent": parent, "grow": grow, "roots": roots, "pubkey": pub.hex(), "boot": True, "role": "director"})
    return assign.Graph(tmp, rows), keys


def _refused(f, *words):
    try:
        f()
    except assign.Refused as e:
        assert all(w in str(e) for w in words), str(e)
        return True
    raise AssertionError("not refused")


def test_a_loan_opens_the_task_and_leaves_home_as_it_was(tmp_path):
    g, k = _world(tmp_path)
    ask = lambda *a: assign.allowed(g, "worker", *a)[0]  # noqa: E731
    assert ask("doc", ["goal:a1"]) and not ask("doc", ["goal:b1"])
    r = assign.issue(g, "worker", "master", "goal:b1", ["goal:b"], ["idea"], 1, k["master"])
    assert ask("idea", ["goal:b1"], "goal:b1")
    assert not ask("doc", ["goal:b1"], "goal:b1") and not ask("idea", ["goal:a1"], "goal:b1")   # the loan alone counts there
    assert not ask("idea", ["goal:b1"]) and ask("doc", ["goal:a1"])                              # and home has not moved
    assert not ask("idea", ["goal:b1"], "goal:b")                                                # a task never lent
    assign.close(g, r["id"], "master", k["master"])
    assert not ask("idea", ["goal:b1"], "goal:b1")


def test_nobody_lends_what_they_do_not_have(tmp_path):
    g, k = _world(tmp_path)
    go = lambda post, by, root, grow, key=None: (lambda: assign.issue(g, post, by, "goal:a1", [root], grow, 1, k[key or by]))  # noqa: E731
    _refused(go("worker", "lead", "goal:b", ["doc"]), "lead", "goal:a")       # outside the issuer's roots
    _refused(go("worker", "lead", "goal:a", ["build"]), "build")              # a type the issuer may not mint
    _refused(go("worker", "lead", "*", ["doc"]), "*")
    _refused(go("worker", "other", "goal:b", ["doc"]), "does not stand above")
    _refused(go("worker", "worker", "goal:a1", ["doc"]), "does not stand above")
    _refused(go("worker", "lead", "goal:a2", ["doc"], "other"), "not lead's")  # someone else's key
    _refused(lambda: assign.issue(g, "worker", "lead", "goal:a1", ["goal:a2"], ["doc"], 0, k["lead"]), "hours")
    assert not assign.load(g)


def test_a_loan_stops_counting_when_anything_under_it_changes(tmp_path):
    g, k = _world(tmp_path)
    r = assign.issue(g, "worker", "lead", "goal:a1", ["goal:a2"], ["doc"], 1, k["lead"])
    late = assign._now() + datetime.timedelta(hours=2)
    assert assign.judge(g, r) == "active" and "ended" in assign.judge(g, r, late)
    for edit in ({"roots": ["goal:a"]}, {"until": "2999-01-01T00:00:00+00:00"}, {"post": "lead"}):
        assert assign.judge(g, {**r, **edit}) != "active"
    for who, cell, value in (("lead", "roots", ["goal:a1"]), ("lead", "grow", ["idea"]), ("worker", "parent", "other"), ("lead", "pubkey", "")):
        old = g.rows[who][cell]
        g.rows[who][cell] = value
        assert assign.judge(g, r) != "active", (who, cell)
        g.rows[who][cell] = old
    assert assign.judge(g, r) == "active"
    (tmp_path / "comms" / "assignments" / f"{r['id']}.close.json").write_text(json.dumps({"closes": r["id"], "by": "other", "at": "x", "sig": "x:y:00"}))
    assert assign.judge(g, r) == "active"                                     # a forged close closes nothing


def test_who_prefers_home_and_the_free(tmp_path):
    g, k = _world(tmp_path)
    assert [(x["post"], x["fit"]) for x in assign.who(g, "goal:a1", "doc")] == [("lead", "home"), ("worker", "home"), ("master", "home"), ("other", "loan")]
    assign.issue(g, "worker", "lead", "goal:a1", ["goal:a2"], ["doc"], 1, k["lead"])
    assert [x["post"] for x in assign.who(g, "goal:a1", "doc")][-1] == "worker"


def test_council_members_stand_above_the_posts_below_not_above_each_other(tmp_path):
    g, _ = _world(tmp_path)
    g.rows["council"] = {"name": "council", "parent": "master", "members": ["lead", "other"], "role": "council"}
    g.rows["lead"]["parent"] = g.rows["other"]["parent"] = "council"
    assert "other" in g.above("worker") and "other" not in g.above("lead")
