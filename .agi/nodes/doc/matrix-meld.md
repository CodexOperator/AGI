---
id: doc:matrix-meld
mint_id: 1a0768d573da4d7caa6674e8434e7dec
type: doc
parents:
  - goal:g3
season: 4
tags:
  - matrix
  - metric
  - reference
title: "doc:matrix-meld -- matrix skills face forward, the graph faces backward; one triad score reads both"
---
# Matrix skills and the graph, one score

Owner, 2026-12-15: matrix skills are forward-facing actions, the graph engine is backward-facing records; both optimize
different aspects of a project. The score combines the per-claim verdict triple with the loop scoreboard, and state machines
extend the graph one grain finer, so most claims are settled by a map and a few runs instead of a test each.

## Who does what
| | matrix skills (forward) | the graph (backward) |
|---|---|---|
| question | what to do next, what could follow | what happened, what is known |
| unit | an action cell, a state machine transition | a node, and the claims inside its machine |
| says | `NEXT`: fix, cite, run, say | verdict / confidence / evidence_runs |
| shared | the chart (`json sm-spec`), the checker `extensions/agi/src/machine.py`, the Ed25519 signature | the same three |

## The triad
`triad_score` = 100 x the geometric mean of coverage, evidence and reach. `bin/machine_score.py` holds the definition and
the reasons; `metrics.py` prints it. The machines weigh only as much as the share of code files they cite (`triad_charted_share`), so the
number moves by charting more of the engine, not by one tidy chart. It is secondary: `metric_primary` stays `outcome_coverage` until the owner changes it.

## Confidence of a claim
| seen | verdict | confidence |
|---|---|---|
| a run on a device took it | proved | 1.0 |
| a run, test or simulator took it | proved | 0.8 |
| the chart holds and cites code that exists | inconclusive_lean_proved:60 | 0.6 |
| only a note names the code | inconclusive_lean_proved:40 | 0.4 |
| asserted, or the cited code is gone | pending | 0 |
| a trace, a rule or a run contradicts it | disproved | 0 |

## What this replaces, and what it does not
A rule over modes is checked against every allowed combination, so it needs no example tests. One logged run settles every
transition it takes. Still needed: a run at all (a chart never proves code), timing, rendering, and anything no chart
names. Existing tests are kept; the standing ruling is to move when they run, not to delete them (doc:brainstorm-unify §31).

A run log may also carry the combination of modes the code was in (`{"modes": {...}}`): one the chart forbids, a rule it
breaks or a derived value the code had otherwise is a claim disproved.

## Perpetual posts, flexible work
A post's row (`grow`, `roots`, `parent`) is its home and stays as it is. `bin/assign.py` lends the post to a task on top: a
signed, dated record in `.agi/comms/assignments/`, as wide as the issuer's own row allows and never wider, judged again at
every read. With no task named the row decides, as before; with a task named only the live loan decides. Choice made here,
for the owner to overrule: the bound is the issuer's ceiling, not the post's home, because a loan that can only narrow
would leave a post stuck under one goal.

`assign.py who ROOT TYPE` lists the standing posts that fit, the free ones first. `assign.py check` answers the grow
gate's question. The live gate does not ask it yet.

## Not built
The grow gate (`agi-at`, `agi-turn`) reading assignments. Approval rings over the board. Joined charts live on the matrix
side (`mx project`, `mx why` over several charts).

## The first machine: the evidence gate itself
```json sm-spec
{
 "sm": "1",
 "name": "evidence-gate",
 "note": "What happens to a requested verdict (evidence_gate.apply_gate). One walk per verdict.",
 "explicit": [
  {
   "name": "evidenceGate",
   "initial": "requested",
   "states": [
    "requested",
    "kept",
    "demoted",
    "rejected",
    "bypassed"
   ],
   "transitions": [
    {
     "from": "requested",
     "to": "kept",
     "event": "open",
     "source": "evidence_gate.requires_evidence"
    },
    {
     "from": "requested",
     "to": "kept",
     "event": "decisiveWithRun",
     "source": "evidence_gate.normalize_evidence_runs"
    },
    {
     "from": "requested",
     "to": "demoted",
     "event": "decisiveNoRun",
     "source": "evidence_gate.DEMOTION"
    },
    {
     "from": "requested",
     "to": "rejected",
     "event": "decisiveBadEntry",
     "source": "evidence_gate.evidence_runs_violations"
    },
    {
     "from": "requested",
     "to": "bypassed",
     "event": "decisiveBypassed",
     "source": "evidence_gate.apply_gate"
    }
   ]
  }
 ],
 "modes": {
  "dimensions": {
   "decisive": "bool",
   "badEntry": "bool",
   "runResolves": "bool",
   "bypass": "bool"
  },
  "derived": {
   "isRejected": "decisive && badEntry && !bypass",
   "isBypassed": "decisive && !runResolves && bypass",
   "isDemoted": "decisive && !badEntry && !runResolves && !bypass",
   "isKept": "!isRejected && !isBypassed && !isDemoted"
  },
  "invariants": [
   {
    "id": "decisiveKeepsOnlyWithARun",
    "expr": "isKept && decisive => runResolves"
   },
   {
    "id": "honestUncertaintyIsUntouched",
    "expr": "!decisive => isKept"
   },
   {
    "id": "oneOutcome",
    "expr": "!(isRejected && isBypassed) && !(isRejected && isDemoted) && !(isBypassed && isDemoted)"
   },
   {
    "id": "aSentinelNeverPasses",
    "expr": "decisive && badEntry && !bypass => isRejected"
   }
  ]
 },
 "traces": [
  {
   "id": "aSentinelIsRejected",
   "steps": [
    "decisiveBadEntry"
   ],
   "expect_state": "rejected"
  },
  {
   "id": "noRunIsDemoted",
   "steps": [
    "decisiveNoRun"
   ],
   "expect_state": "demoted"
  }
 ],
 "code_facts": [
  {
   "name": "isRejected",
   "source": "evidence_gate.evidence_runs_violations"
  },
  {
   "name": "isBypassed",
   "source": "evidence_gate.apply_gate"
  },
  {
   "name": "isDemoted",
   "source": "evidence_gate.DEMOTION"
  },
  {
   "name": "isKept",
   "source": "evidence_gate.apply_gate"
  }
 ]
}
```
