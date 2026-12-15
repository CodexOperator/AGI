---
id: experiment:evidence-gate-machine-run-1
mint_id: 7c5db840f4694c4eb9355ade1f025312
type: experiment
parents:
  - hypothesis:one-run-settles-a-machine
season: 4
title: "Seven verdicts through the live evidence gate, logged as machine events"
---
Command: `python3 extensions/agi/tests/test_machine_score.py`. Each event is the case fed in; each `to` is read off
`apply_gate`'s result, so the log is what the code did.

```jsonl sm-run
{"run": "evidence-gate", "kind": "run"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "open", "to": "kept"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "open", "to": "kept"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "decisiveWithRun", "to": "kept"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "decisiveNoRun", "to": "demoted"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "decisiveNoRun", "to": "demoted"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "decisiveBadEntry", "to": "rejected"}
{"machine": "evidenceGate", "start": "requested"}
{"machine": "evidenceGate", "event": "decisiveBypassed", "to": "bypassed"}
```
