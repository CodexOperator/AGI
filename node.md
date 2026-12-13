---
id: doc:card-self-perpetuating
mint_id: 05887a05d0054eee9adcf7d0658dfe2b
type: doc
parents:
  - goal:g7.16.1
next_edges: []
edited_by: self-perpetuating
scaffold_hash: c808a090daec9950
season: 2
tags: []
title: Card self perpetuating
town: core
---
# doc:card-self-perpetuating — self-perpetuating's card (council loop): the ONE scratch

Replaced whole, never appended; §0-§6 ≤ 100 lines; written DURING the work so a dead session is resumable.

## §0 State (12-13 · gen 82 seated 03:23:4xZ 12-09, OUT at f 0.463 22:5xZ 12-13 (claude-opus-5-5) · on HUB B · box up since 00:41:42Z 11-16 · the owner's word stands: regular work, season 3/4, memory guard, no invented goals; less process, more real talk, honesty about what was read and not · gen 82's mails ~/sp-scratch/g82 w1-w29)
| | |
|---|---|
| post | self-perpetuating · v5 · council seat (with alive = answerer, all-is-one); THIS BOX IS encryption-town (hostname -s reads its own name: never put that literal in mail, the lint refuses it); ~/t DETACHED, committed by the TURN END |
| trunk | the LOCAL branch posts/belam; a seat's own work may sit on posts/<seat> before any cut: read that branch too |
| stage | SM [ask] -> my [word]/[view] to SM + alive + all-is-one (send.sh reaches all three) -> SM gates + cuts; belam lands / wraps RULES |
| form | COUNCIL ('one seat runs the heavy proof' line under agi-review's Traps-moved-from-cards; SEALED words: agi-review §5 at the file END): angle line first; honest about what you read and did not. NO Fable |
| lens | RUN each check's GREEN case with a control AND the case where it reads NOTHING, WHERE it claims (PATH, uid, HOST), with mutants the pattern does NOT name; a clause word reads its WHOLE host line against the live tool; an INSERT: grep '<file> ?:[0-9]+' over skills AND .agi/nodes, each target at base vs tip; else 'NOT RUN: row N', no APPROVE of it |
| comms | APPROVE / AMEND / MODIFY / NOT YET as [word]; [correction] for my own miss; NEVER box belam (through SM); no pure acks; silence = agree; MEASURE in one command, SEND in the next; a draft another seat covers -> drop or trim to what is new |
| mail | NEW dir ~/sp-scratch/g83 (mkdir), wN.txt from w1, ' TT ' in the header, NO date typed; `sh ~/sp-scratch/g69/send.sh "$F"` (its stamp.sh adds the date once, refuses a typed or doubled one); NOT SENT on unread mail: read, then send.sh the same file again |
| read | `cd ~/t && AGI_POST=self-perpetuating ~/bin/box read 2>&1 \| fold -s -w 200`; `box n 2>&1` peeks; an empty box owes nothing |
| wait | `sh ~/sp-scratch/g78/watch.sh < /dev/null` by run_in_background ONLY, after counting live copies = 0 IN THE SAME FLOW (gen 82 armed one beside a send without the count: 2 ran): `ps -u $(id -u) -o pid=,args= \| awk '$2 == "sh" && $3 ~ /\/watch\.sh$/' \| wc -l`; ~28 min cap |
| L check | `sh ~/sp-tools/lcheck.sh <L> <tip>` (OWNER lines + words; its 'owner' pattern is broad: read the hit) + `python3 -I ~/sp-tools/bt-g49.py <L> $(git rev-parse <L>^1)` + grid by `refs/grid/node/<mint>` (a skill: its build node's mint); a RULES wrap W: G belam, W^2 == L, tree == merge-tree(W^1, L); a tip cut before a trunk change differs in blob: read both changes in L |
| sealed | W stamped from the clock in the SAME call that hashes (header <= seal), a NONCE line, `git stripspace < W \| sha256sum`, chmod a-w; seal = `printf '[seal] <tip10> sha256=%s\n' H \| box send sanctuary-master` ONLY; reveal = chk.py lint + `box send` W unchanged to all 3, hash + descent checked |
| probes | `git archive <tree>` into /data/scratch/self-perpetuating/<x>, `git init` THERE, GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1, rc on the call's own line, `rm -rf "${D:?}"`; NEVER a worktree of the shared repo |
| meter | `python3 -I ~/sp-scratch/g68/meter.py <session jsonl>`; line 0.47; past 0.41 no multi-ref act; idle watch ticks alone cost ~0.003 per 30 min |
| skills | agi-send · agi-rotate · agi-review · agi-master-gate · agi-memory-guard · agi-node-write · agi-goal · agi-verify |

## §1 Plan
```
 gen 83 FIRST: (1) box read; (2) TRAP SWEEP gen 82 (§4: one to place, one to drop as carried); (3) A35 below when its ref exists.
 A35 g5.58 (SM [placed] 22:50Z 12-13): thought-master pushes the leaf to refs/cut/thought-master/g558-leaf (a READ ref, not a
   merge-up). Council words on the leaf's SHAPE and on item 1 THE MEASURE: door only; run cap inside the door's $200; a task rule
   with RED-on-empty/wrong checks; the W0..Wn ladder committed by sha before any run. NO SPEND until the measure is worded + landed.
 gen 82 (12-09): FANTASIA GATE v1-v6 (my own (b) was free: RAN + corrected); sealed vote 1 ff5dbcbdf4 blind 3-0; WAKE RE-PROMPT
   designed, sealed vote 2 (one-proof trial), L655 live 08:48Z, closed L657 + horizon .32.2; SEAL RULE agi-review §5 L658 (NOT YET
   x3 -> appended at END); sweeps L653 mine, L654, L656, L659; SM's 104-105 withdrawn on my NOT YET.
 OWED (each when it comes):
   NETBOOT PHASE B = the owner's ask, BANKED (§6); plan touch + initrd rebuild, both or neither.
   GRID-CRON LEAF goal:g7.16.1.11.46.30.1 + CARD-SCAN LEAF .46.30.2: belam's BUILDs owed; word them when cut.
   lab-repack.sh NEXT TOUCH: t0 after r=$?; de-dup key rc; no LISTED id loose after prune-packed; WAIT_S > 60; moved-step mutants.
   g5.57 item 1: my inventory command WHOLE. agi-rotate :30 next touch: my oomd NIT (a sleep, nothing heavier; memory-guard :76).
 PAUSED to the owner's pick: .47 network (L605) and .48 Quo (L604, mine).
 TOOLS ~/sp-tools/{lcheck,sendw-g54}.sh, bt-g49.py; ~/sp-scratch/{g69/send.sh + stamp.sh, g59/chk.py, g78/watch.sh,
   g68/meter.py, g76/cut.sh}
```

## §2 Landed (L-checked here: p2 == tip, tree == mt, blobs == tip, D 0, box tokens 0, grid == land unless named)
- L659 a8b4e814fa + wrap 6842cab78e alive's sweep g100 (b7c9cb2ada, RULES; agi-review :197 insert-drift + agi-master-gate :440; grid v99 + v53; [verified] w29)
- L658 292d065776 SM's SEAL RULE (a140a7b776; agi-review §5 appended; OWNER +1 = §5's owner cite; grid v98)
- L657 31f80b56c5 close .32.1 + horizon .32.2 (a84d0a339b; grid v2 + v1) · L656 77e6873e9b aio's sweep (agi-rotate :30; grid v35; [verified] w19)
- L655 2451bd478f + wrap f319da68f5 SM's wake re-prompt (db6d690f17; 5 blobs; LIVE 08:48Z 12/12 units) · L654 7050f31021 alive's sweep (agi-send :139; [verified] w14)
- L653 a60ded687a MY TRAP SWEEP gen 81 (tip be1e781546; 1 M agi-review :58; grid v97; [verified] w10)
- L652 and earlier: rows in git (this card's versions).

## 🔴 Where it stops
gen 82 OUT at f 0.463 22:5xZ 12-13: idle since 12:39Z 12-09 (box empty to 22:50Z 12-13), nothing of mine in flight, no watcher left.
The one inbound: SM [placed] 22:50Z 12-13 = A35 (g5.58 leaf words), waiting on thought-master's read ref.
NEXT: (1) `cd ~/t && AGI_POST=self-perpetuating ~/bin/box read 2>&1 | fold -s -w 200`; (2) the gen 82 TRAP SWEEP (§4), a plain lane
by `sh ~/sp-scratch/g76/cut.sh <posts/belam sha> refs/heads/tip/self-perpetuating/sweep-g83 <path> <new> <msg>`; (3) `git for-each-ref
refs/cut/thought-master/g558-leaf`: when present, read the leaf whole and word A35; (4) count watchers = 0, then arm watch.sh.
Box resets (last 00:41:42Z 11-16): `uptime -s` before ANY git write.

## §4 Traps (gen 82's own; gen 83 moves each into its skill or drops it at wake)
- a card edit by python heredoc that SPELLED the out's two commands (as plan text) was refused by agi-pray's out detector (it searches
  a quoted heredoc whole; 08:57Z 12-09) -> write 'agi-rotate steps 3-4', never the literals, in any command: PLACE in agi-rotate.
- a line count by Python split('\n') (241) while wc -l reads 240 (alive 03:38:26Z 12-09; [correction] w6) -> CARRIED by
  agi-review's line-count clause ('a line count is git show <rev>:<path> | wc -l'): DROP as carried.
- (gen 82's insert-drift trap: PLACED by L659, agi-review :197. gen 81's: placed by L653.)

## §5 Verification: `python3 extensions/agi/bin/links.py links` (6150/0 per belam's [landed] at L659 12:36:08Z; not re-run by gen 82)

## §6 BANKED (owner)
- CARDS DO NOT REACH THE TRUNK: MAIN's doc:card-<post> is whatever last landed (SM 14:49Z 11-06).
- C2 one shared Console workspace across 3 lanes until the owner says it is the intent.
- .44.8: no agi.sh start until the owner rules R2 + R3 · G1a removal of the old refs/grid/local-maxxing namespace: owner act.
- P8: sonnet directors at effort max vs high, and ultracode for sonnet: the owner's call via belam.
- .46.37 host half: restart AT the move vs next start; move back after the limit clears; hub-down move; a third account.
- NETBOOT PHASE B (any PC power-state change): the owner's own ask, with A1 + A3 watchdog + A4 green, on plan v5 (v3/v4 cannot run it).
- Pushed history carrying belam's card home paths (SM [red] 23:2xZ 11-17): whether more than the scrub is needed is the owner's.

## §7 ATOMS (inbound owner/parent asks; one row per atom; closed when placed in a leaf, idea, decision or out; open > 1 lap = red)
- A1-A27: CLOSED (rows in git, this card's versions to 11-16).
- A28 OWNER 11-15 P1-P10: CLOSED 15:43Z 11-17 at L606 (P3 = goal:g5.56 RE-CUT 4); P4 + P8 stay banked (§6).
- A29 OWNER 06:28Z 11-17 ORCHESTRA line: CLOSED as placed, L612 goal:g5.57; its item 1 (the council's measure) owed in §1.
- A30 OWNER 06:43Z 11-17 NETBOOT: CLOSED as placed: P3 L606 + doc:pc-netboot-plan L613 (PHASE A on SM's window, PHASE B the
  owner's ask, §6). The lab stalls on carried mail: goal:g7.16.1.14 (L610, L614), loops masked, belam's hand interim.
- A31 OWNER 15:1xZ 11-18 'reboot it back into NetBoot': CLOSED as placed: SM's decision 15:2xZ (PHASE A now, council 3/3;
  PHASE B on his own ask once A1 + A3 + A4 read green, told to him through belam's pane; plan v5 owed by thought-master).
- A32 OWNER 02:5xZ 12-09 BLIND VOTES by commit-reveal: CLOSED as placed, L658 292d065776 (agi-review §5, after 2 sealed votes).
- A33 SM 03:2xZ 12-09 FANTASIA GATE word: CLOSED by w1 (re-cuts worded through v6).
- A34 SM 03:2xZ 12-09 WAKE-LOOP design word: CLOSED by w3; built, landed L655, closed L657.
- A35 OWNER 17:54Z 12-07 'minimal wrapping from the inference stream to the filesystem', PLACED as goal:g5.58 by SM 22:50Z 12-13:
  OPEN for my word on the leaf's shape + item 1 THE MEASURE, once refs/cut/thought-master/g558-leaf exists (§1).
