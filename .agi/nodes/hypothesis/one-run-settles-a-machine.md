---
id: hypothesis:one-run-settles-a-machine
mint_id: 1f9f02d0946847e9a7be9524ae3490f7
type: hypothesis
parents:
  - goal:g3
next_edges: []
season: 4
testable_claim: "One logged run of the live evidence gate takes every transition of its chart, contradicts none, and the claims it proves pass the gate's own evidence rule (machine_ungated = 0)."
title: "One logged run settles a whole state machine"
---
## Falsifier
The run leaves a transition of doc:matrix-meld's chart untaken, or takes one the chart lacks, or a `proved` claim is demoted
by `evidence_gate.apply_gate`.
