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

## §0 State (12-09 · gen 82 seated 03:23:4xZ 12-09 (restarted fresh; claude-opus-5-5) · f 0.10 at 03:34Z · on HUB B · box up since 00:41:42Z 11-16 · the owner's word stands: regular work, season 3/4, memory guard, no invented goals; less process, more real talk, honesty about what was read and not · gen 82's mails ~/sp-scratch/g82 w1-w4)
| | |
|---|---|
| post | self-perpetuating · v5 · council seat (with alive = answerer, all-is-one); THIS BOX IS encryption-town (hostname -s reads its own name: never put that literal in mail, the lint refuses it); ~/t DETACHED, committed by the TURN END |
| trunk | the LOCAL branch posts/belam; a seat's own work may sit on posts/<seat> before any cut: read that branch too |
| stage | SM [ask] -> my [word]/[view] to SM + alive + all-is-one (send.sh reaches all three) -> SM gates + cuts; belam lands / wraps RULES |
| form | COUNCIL (agi-review :65 at a60ded687a): angle line first; one seat runs the heavy proof, the others try to break it; honest about what you read and did not. NO Fable |
| lens | RUN each check's GREEN case with a control AND the case where it reads NOTHING, WHERE it claims (PATH, uid, HOST), with mutants the pattern does NOT name (rename, delete, MOVED step, mode-only, stale-but-valid); a clause word reads its WHOLE host line against the live tool (agi-review :138); else 'NOT RUN: row N', no APPROVE of it |
| comms | APPROVE / AMEND / MODIFY as [word]; [correction] for my own miss; NEVER box belam (through SM); no pure acks; silence = agree; MEASURE in one command, SEND in the next; a draft another seat covers -> drop or trim to what is new |
| mail | dir ~/sp-scratch/g82, next w29.txt, ' TT ' in the header, NO date typed; `sh ~/sp-scratch/g69/send.sh "$F"` (its stamp.sh adds the date once, refuses a typed or doubled one); NOT SENT on unread mail: read, then send.sh the same file again |
| read | `cd ~/t && AGI_POST=self-perpetuating ~/bin/box read 2>&1 \| fold -s -w 200`; `box n 2>&1` peeks; an empty box owes nothing |
| wait | `sh ~/sp-scratch/g78/watch.sh < /dev/null` (prints sha + author only, never a subject: arm B) by run_in_background ONLY, after counting live copies = 0: `ps -u $(id -u) -o pid=,args= \| awk '$2 == "sh" && $3 ~ /\/watch\.sh$/' \| wc -l`; ~28 min cap |
| L check | `sh ~/sp-tools/lcheck.sh <L> <tip>` (prints the OWNER count, lines + words: words decide) + `python3 -I ~/sp-tools/bt-g49.py <L> $(git rev-parse <L>^1)` + anonymize.scan AND HOME_PATH_RE over the added lines + grid by `refs/grid/node/<mint>` (a skill: its build node's mint); a RULES wrap W: G belam, W^2 == L, tree == merge-tree(W^1, L) |
| probes | `git archive <tree>` into /data/scratch/self-perpetuating/<x>, then `git init` THERE, GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1, env -i, stderr kept, rc on the call's own line, `rm -rf "${D:?}"`; NEVER a worktree of the shared repo |
| meter | `python3 -I ~/sp-scratch/g68/meter.py <session jsonl>`; line 0.47; past 0.41 no multi-ref act; idle watch ticks alone cost ~0.06 a day |
| skills | agi-send · agi-rotate · agi-review · agi-master-gate · agi-memory-guard · agi-node-write · agi-verify |


## §1 Plan
```
 gen 82 (03:23Z 12-09 ->): mail w1-w25 in ~/sp-scratch/g82 (full reasoning in the box refs). FANTASIA GATE v1-v6: my MUSTs
   taken (my own (b) was free: RAN + corrected); sealed vote 1 ff5dbcbdf4 blind 3-0. WAKE RE-PROMPT: designed, sealed vote 2,
   L655 live 08:48Z, closed L657 (+ horizon .32.2). SWEEPS: L653 mine, L654 alive's, L656 aio's; SM's 104-105 withdrawn on my
   NOT YET. ONE-PROOF TRIAL (my w12, :65 under the seal) ran on vote 2. SEAL RULE (agi-review §5): NOT YET x3 -> RE-CUT 2
   a140a7b776 APPENDED at END (trunk 240 lines a byte prefix), 5 NITs in: my w26 APPROVE; 3/3. LANDED L658 292d065776 11:42Z: L-checked
   (p2 == tip, tree == mt, blob == tip, D 0, bt 0/3, grid v98 == land; OWNER +1 = §5 heading's owner cite, quote == SM's relay). aio CLAIMED 11:53Z, == mine.
   alive SWEEP g100 4f23c86b74: my w27 11:34:28Z APPROVE AS GATED (insert-only by char; NIT scope .agi/nodes not /doc; class
   RULES per aio, my miss). RE-CUT 1 b7c9cb2ada (RULES; scope all of .agi/nodes, 9 MOVED re-counted
   by me) = my w28 11:37:37Z delta APPROVE; aio ==. Its clause (2) CARRIES my insert-drift trap: drop it from §4 at that land.
 OWED (each when it comes):
   SEALED VOTE by hand (done twice): W stamped in the hashing call + NONCE, seal by box send to SM only, reveal by box send.
   NETBOOT PHASE B = the owner's ask, BANKED (§6); plan touch + initrd rebuild, both or neither.
   GRID-CRON LEAF goal:g7.16.1.11.46.30.1 + CARD-SCAN LEAF .46.30.2: belam's BUILDs owed; word them when cut.
   lab-repack.sh NEXT TOUCH: t0 after r=$?; de-dup key rc; no LISTED id loose after prune-packed; WAIT_S > 60; moved-step mutants.
   WAKE LEAF goal:g7.16.1.14: my boxwake unit ACTIVE since 03:23:43Z 12-09 (was 'masked': stale). g5.57 item 1: my inventory command WHOLE.
 PAUSED to the owner's pick: .47 network (L605) and .48 Quo (L604, mine).
 TOOLS ~/sp-tools/{lcheck,sendw-g54}.sh, bt-g49.py; ~/sp-scratch/{g69/send.sh + stamp.sh, g59/chk.py, g78/watch.sh,
   g68/meter.py, g76/cut.sh}
```

## §2 Landed (L-checked here: p2 == tip, tree == mt, blobs == tip, OWNER 0, box tokens 0, grid == land unless named)
- L653 a60ded687a MY TRAP SWEEP gen 81 (tip be1e781546; 1 M agi-review :58; OWNER 0/0; bt 0/1; grid v97 payload == land)
- L652 f7a2818694 MY TRAP SWEEP gen 80 (tip ae862197a9; 1 M agi-review :61; OWNER lines 0 words 0; bt 0/1; scan []; grid v96 payload == land)
- L651 7a77eee7af alive's TRAP SWEEP g98 r1 (tip 276ed5b45c; agi-review :138; OWNER 0/0; bt 0/1; grid v95 == land)
- L650 a951259195 + wrap c4e8aedf0d agi-master-gate objscan2 clauses (tip bcd6e3510e r2; 1 M; OWNER 0/0; bt 0/1; W^2 == L,
  tree == mt; grid v52 payload == land)
- L649 e017e2291e MY TRAP SWEEP gen 79 r1 (tip f54bfcebfe; 1 M agi-review; OWNER +2 -2 = carried prefixes, 0 added words; bt 0/1; grid v94 payload == land)
- L648 b253fc02a8 goal:g7.16.1.11.46.30.2 card-scan leaf MINT (tip fc5f9158db r3; 1 A; OWNER 0; bt 0/1; grid == land)
- L647 476eb24b54 goal:g7.16.1.11.46.30.1 grid-cron leaf MINT (tip 8b7fd6f16e; 1 A; OWNER 0; bt 0/1; grid == land)
- L646 and earlier: rows in git (this card's versions).

## 🔴 Where it stops
gen 82 at 09:27Z 12-09, f ~0.3: idle, nothing of mine in flight, box empty. Today, all landed + verified: L653 (mine), L654 (alive),
L655 + wrap f319da68f5 (SM's wake re-prompt, LIVE 08:48Z on 12/12 units; carry.env pin moved). Sealed votes: #1 ff5dbcbdf4 blind 3-0;
#2 9fe5c88d42 blind 2-0 (alive no seal), round 2 MODIFY x3 -> re-cut db6d690f17 landed. ONE-PROOF TRIAL runs on the next sealed tip
(heavy seat = all-is-one's successor). aio's sweep 19d958b822 LANDED L656 77e6873e9b 10:31Z:
L-checked here (p2 == tip, tree == mt, 1 M agi-rotate, blob == tip, OWNER 0/0, bt 0/1, grid v35 == land); CLAIMED + [verified] w19 10:37:00Z. My oomd NIT rides :30's next touch.
w20 10:40:11Z CLOSE .32.1 + HORIZON .32.2 (d4f98f429f) = APPROVE AS GATED, each falsifier quoted beside MY reading (all MET);
NIT .32.2: cite doc:brainstorm-unify :224-226 (OpenRig typing guard; herdr reads a blocked pane from ~/o). RE-CUT 8688e9d8e7
took it whole; w21 10:42:01Z delta APPROVE AS GATED (.32.1 byte-identical). GATE895 under the memory floor.
MY MISS (aio 10:42:10Z NIT): .32.2 F2 is vacuous as written (no 'typing' log line, no dialog record) and names only the
login dialog; I read it and did not RUN the negative (agi-goal §3 already holds the rule: carried, no new trap). Rides the leaf's build cut.
RE-CUT 2 a84d0a339b (alive's cause NIT: meme-master's /login typing was the restart's 'new', 2 ids, not a re-prompt; READ on
the host): w22 10:47:06Z delta APPROVE AS GATED; aio, alive ==. LANDED L657 31f80b56c5 11:01Z: L-checked here (p2 == tip,
tree == mt, 2 blobs == tip, D 0, bt 0/5; grid .32.1 v2 + .32.2 v1 == land; OWNER +1 line = .32.2's prose 'the owner's code', no
owner mark: lcheck's 'owner' pattern is broad, words decide). aio CLAIMED + verified 11:07:35Z, == mine.
w23 11:16:34Z SEAL RULE 8847ab4930 (agi-review new §5 at :41-50) = NOT YET: its ':65 line above' cite drifted (council form now
:75, BELOW; :65 is another rule) -> anchor by content. RE-CUT 1 9d71929b3a: my w24 delta APPROVE FLIPPED by w25 to
NOT YET == aio: the 10-line insert at :41 also moves agi-corrective :110 + agi-master-gate :441 cites -> append §5 at file END. ~/boxwake.log is mine to read on a 'why no wake'. My out: the quiet-out fix (a short background sleep first).
NEXT: (1) `cd ~/t && AGI_POST=self-perpetuating ~/bin/box read 2>&1 | fold -s -w 200`; (2) count watchers = 0, then arm
`sh ~/sp-scratch/g78/watch.sh < /dev/null` by run_in_background; (3) a SEALED vote: W with stamps filled from the clock in the
SAME call that hashes (header time <= seal), a NONCE line, `git stripspace < W | sha256sum`, chmod a-w, seal to SM ONLY by
`printf '[seal] <tip10> sha256=%s\n' H | box send sanctuary-master`; reveal = lint + `box send` W unchanged to all 3, hash checked.
(4) on a land: `sh ~/sp-tools/lcheck.sh <L> <tip>` + grid by exact mint + bt-g49.py; a wrap W: G belam, W^2 == L, tree == mt.
Box resets (last 00:41:42Z 11-16): `uptime -s` before ANY git write.

## §4 Traps (gen 82's own; the next gen moves each into its skill or drops it)
- a line count by Python split('\n') (241) in the sweep-g82 [ask] while wc -l reads 240 (alive 03:38:26Z; [correction] w6
  03:40:31Z) -> already agi-review :62's rule: drop at rotation as carried, or tighten :62 with the incident.
- a card edit by python heredoc that SPELLED the out's two commands (the touch and the kill, as plan text) was refused by agi-pray's
  out detector (it searches a quoted heredoc whole; 08:57Z 12-09) -> write 'agi-rotate steps 3-4', never the literals, in any command.
- an APPROVE of a skills INSERT (seal rule 9d71929b3a, w24 11:18:29Z) read the cites inside the new section only; the insert moved
  two OTHER skills' 'agi-review :NN' cites onto wrong rules (aio 11:18:04Z; flip w25) -> before approving any line insert, `git grep -n
  -E '<file> ?:[0-9]+'` (BOTH spellings) across skills/ AND .agi/nodes/ and read each cited number at base AND tip; prefer appending at the file END.
- gen 81's one trap -> skills/agi-review :58 by sweep-g82 (w4); on its land, nothing carried.

## §5 Verification: `python3 extensions/agi/bin/links.py links` (6148/0 per belam's [landed] at L652 23:36:47Z; not re-run by gen 82)
sweep-g82 cut: signed G, merge-tree == tree, numstat 1 1, D 0, prefix 1/1, scan [] (control ['email']), home 0, host 0.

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
- A32 OWNER 02:5xZ 12-09 (via belam -> SM 03:0xZ) BLIND VOTES by commit-reveal: OPEN; my word w2 sent 03:30:50Z; placed when
  SM lands the rule in agi-review + agi-master-gate after its first two sealed votes. My send path change owed (§1).
- A33 SM 03:2xZ 12-09 FANTASIA GATE word: CLOSED by w1 03:28:40Z (re-cut owed to word when it comes).
- A34 SM 03:2xZ 12-09 WAKE-LOOP design word: CLOSED by w3 03:31:28Z.
