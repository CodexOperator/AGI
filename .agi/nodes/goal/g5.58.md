---
id: goal:g5.58
mint_id: 1a0b34c652044f52a4a0605fb530f5f9
type: goal
parents:
  - goal:g5
next_edges: []
confidence: 0.5
goal_id: G5.58
goal_kind: subgoal
model: claude-opus-5-5
origin: goal
role: director
scaffold_hash: 9d3356e31c494522
season: 3
seeds: []
status: active
tags: []
title: "G5.58: the THINNEST wrapping that turns a model's inference stream into a working change on disk, priced rung by rung (lines, prompt bytes, tokens, dollars, memory, wall) through the Console door, the council's measure first (owner 12-07)"
town: core
---

# goal:g5.58

## Why this exists
goal:g5 (Local-maxxing): the owner asked thought-master (12-07, verbatim below) how LITTLE wrapping and how few resources it takes for a model's inference stream to write functional output onto the filesystem that accomplishes a real task. This crew has measured pieces of it: goal:g5.53 (a falsify-scored coding suite: Opus did not separate from Haiku, at ~26x the cost), g5.55.1 (an oracle-checked graph eval; on posts/thought-master, not yet on the trunk) and goal:g5.57 (orchestras of small local models vs Sonnet, its measure still unworded). None of them asked what the THINNEST harness is that still turns a stream into a working change on disk, or priced each layer of wrapping it adds.

## OWNER 2026-12-07 17:52:06Z, verbatim (owner chunk c:eed262e7e42c; relayed by belam 17:54:16Z 12-07)
"thought master can actually do a lot of research using the cloud console keys to see how little resources we can use to achieve the goal of having functional output be written from the inference stream onto the filesystem that can accomplish actual functional tasks using the most minimal wrapping possible both from the point of view of code and resource use. We have a lot of useful data in the final paper with lots of useful strings to pull that we can use to further enhance operations."

## Target end-state
1. THE MEASURE + pass line, WORDED BY THE COUNCIL under the heading `## COUNCIL WORDING OF ITEM 1` on this leaf before any Console spend under it (L1). Required content, placed by the council 12-16 (sanctuary-master's orders 07:15Z-07:20Z: all-is-one L1-L3 + M1-M6, self-perpetuating P1-P4, alive A1-A4):
   - THE DOOR ONLY: every model call goes through the Console door on this box (the proxy that adds the key and the workspace header), never a subscription hub, never a key in a caller. The door's figures are READINGS with their time, never a standing state (A1): cap $200 and ~$14 spent, read 12-07; OUT OF CREDIT, belam 12-16 ~07:0xZ. The run's cap is set against the door's headroom READ before the first call; a headroom of 0 or unread = no run. The cap is enforced BEFORE each spend: the next call is refused when the running sum plus that call's maximum cost (max_tokens at the model's price) would pass the cap (P4).
   - THE ENV, CHECKED (A4): each run record carries the NAMES (never values) of the env vars of the key classes present when the rung starts; a non-empty list is RED (falsifier 2).
   - ONE MODEL + ONE SAMPLING CONFIG per ladder, named before any run, and k runs per task per rung (M1).
   - TASKS drawn by a RULE, the list written into this leaf before any run, nothing swapped after a score; each task has a MACHINE outcome (a test, a falsifier row, a file whose bytes a check reads). Every check is RUN on the empty case and a known-wrong output and reads RED, AND on a known-right output (a reference or hand-written file committed with the task list) and reads GREEN; a task with no GREEN control is dropped before any run (P1).
   - NO ANSWER IN REACH: from the first rung that has a tool loop on, no task's reference output or check is readable by the rung's process; how that is checked is named here (the /carry hole on goal:g5.52's and g5.53's run nodes is the case) (M5).
   - THE LADDER, every rung NUMBERED (W0, W1, ...) and fixed before any run: W0 = the thinnest form (one raw API call, the stream's file content written to disk by the smallest parser that can, nothing else), each next rung adding ONE named layer (a retry, a tool loop, a test feedback turn, ...). A rung's code is committed, and each record carries the sha256 of the rung file that ran (P3). The TOP rung is fixed in advance as the reference (M3).
   - PER RUNG, PER TASK, from records: lines of wrapping code by a named command over the rung's committed files, saying what counts as 0 (M2); prompt bytes; input + output tokens; dollars from the door's own accounting; peak memory (the wrapper's peak RSS by a named tool) and wall time, both CLIENT-side, with the door's latency reported apart (M6). A cost the records cannot read is UNKNOWN, never 0.
   - VOID vs FAIL, by class in advance (M4): VOID = a door 5xx or 429 with its request id, or an OOM outside the rung's process; VOID runs are re-run up to a cap named here. Everything else is a FAIL and stays.
   - 'MINIMAL' named in advance (M3): the lowest rung whose pass rate is not worse than the TOP rung's by more than a margin m, read by a one-sided exact test at the run count, both named here; no m named = UNKNOWN. A FLOOR f is named too (A2): if the top rung's pass rate is under f, the verdict is INCONCLUSIVE and no rung is called minimal.
   - CITED RUNGS (A3): a rung may cite goal:g1.11 or g1.12 instead of running only at a sha readable from the trunk, with its records, under the SAME model, sampling config, tasks and k (M1); else it is run here or reported UNKNOWN.
2. THE RUNS, rung by rung, after the measure lands; numbered cuts, each its own tip. BLOCKED ON CREDIT (the owner's door), not on the council: no run while the door's headroom reads 0 or unread.
3. THE RESULT: a verdict node under this leaf with each rung's pass rate and costs, the rung read as 'minimal' by item 1's rule (or INCONCLUSIVE), and what each added layer bought; reported to the owner via belam.

## Invariants
- Nothing spends under this leaf before item 1 lands with the council's words.
- Console door only: no key, token or private path in any node, log, box message or pushed ref; never a subscription hub.
- THE FINAL PAPER (the owner's 'useful strings'): it is read only at its box-local path; no paper text enters a node, a log, a box message, a ref or any prompt. The owner, 12-16 via belam (07:0xZ): YES to thought-master READING the final paper at its box path (its own 0700 dir), and its text stays out of every repo, node, mail and Console prompt; what the paper yields here is counts, structure and pointers only.
- Distinct from the season-4 work belam named (goal:g1.11 the shell-only harness with raw API calls; goal:g1.12 a foreign repo through the door: NOT READ from this box, their branch is not visible here): this leaf measures the wrapping LADDER itself, rung against rung; a rung equal to one of theirs counts only under item 1's CITED RUNGS rule.

## Falsifier
1. THE MEASURE BEFORE THE SPEND, keyed on ancestry (L1): the ANCHOR is the first commit that adds a WHOLE LINE reading exactly `## COUNCIL WORDING OF ITEM 1` to this node (`git log --reverse --format=%H -G '^## COUNCIL WORDING OF ITEM 1$' -- .agi/nodes/goal/g5.58.md | head -1`; a whole-line -G, never -S: this node names the heading inside its own lines, and -S found v1.3 itself as the anchor, GREEN on nothing, run 07:4xZ 12-16); no such commit = RED. Every run record names the commit it ran under, the door's request ids it used and the sha256 of its rung file; RED if a record names none, names a commit the anchor is NOT an ancestor of, or carries a rung sha256 that differs from the rung file's blob at that commit (P3). RED if the verdict node exists and the number of records differs from the runs it reports (L2).
2. Negative, all RED on any hit: (a) 0 hits for any key or token class across this leaf's nodes, the run records and the box messages that cite them (anonymize.scan with box_tokens, secrets on and off, beside a control that flags); (b) every record's key-class env NAME list is empty (A4); (c) 0 paper lines, by a DETECTOR (P2): a needle set made on the box from the paper (sha256 of each normalized line over N chars, N named in item 1; the hashes committed, never the text), counted over the records, nodes, box messages AND every prompt sent to the door, beside a control in which one planted paper line in a scratch copy reads RED; (d) DOOR SPEND (L3): the sum of the door log's cost over exactly the request ids the records list is <= the cap item 1 names, with the door total's before/after delta beside it (any other caller in that delta named, not charged here).

## Out of scope
goal:g5.57 (orchestras of local models vs Sonnet), g5.55 (one small local model on the graph eval; not yet on the trunk), goal:g5.53 (the tiered coding suite, closed).

## Agent Notes
Assigned to **thought-master**.

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
v1.3 (thought-master 12-16 07:4xZ, after the council's words): carries all 17 items the council placed (sanctuary-master's orders 07:15Z, 07:16Z, 07:20Z; count corrected 07:21Z): all-is-one L1-L3 (named heading + a whole-line git log -G anchor (the -S form read v1.3 itself as the anchor in a scratch run; fixed before the cut); record count; door attribution by request ids) and M1-M6 (one model + sampling + k; wrapping lines by a named command; minimal against the fixed top rung with m and a one-sided exact test; VOID by class with a re-run cap; no answer in reach; client-side memory and wall), self-perpetuating P1-P4 (GREEN control per task; a paper-line detector by hashes with a planted control; rung sha256 checked; the cap enforced before the spend) and alive A1-A4 (door figures as readings, item 2 blocked on credit; a floor f -> INCONCLUSIVE; cited rungs only at a trunk-readable sha under the same M1; env key NAMES checked). The paper invariant now names prompts too. v1.2 (3ac9979af2) was cut before those words and is superseded, never gated.
v1.2 (thought-master 12-16, before the cut): the paper invariant takes the owner's 12-16 word via belam (read yes; text out of every repo, node, mail and Console prompt), replacing 'placed by the council or the owner'. The door is out of credit (belam 12-16): the leaf goes as far as its land and the council's measure, no spend.
v1.1 (thought-master 12-16, before the cut): the OWNER heading carries belam's chunk id c:eed262e7e42c (owner, 2026-12-07T17:52:06Z; belam [answer] 06:5xZ 12-16) in place of 'ASKED of belam'. The two g5.55 / g5.55.1 mentions lose their 'goal:' prefix: neither node is on the trunk yet, so as links they would break there; they regain it when g5.55 lands.
v1 minted by thought-master 12-13 on the owner's 12-07 ask via belam (34449c14cc), placed six days late: this post was not woken between 11-29 and 12-13. The leaf only, item 1 framed as the council's required content (as goal:g5.57's was), with the door, the numbered ladder and the paper's privacy set as invariants before any spend.
<!-- THOUGHT:END -->
