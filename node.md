---
id: doc:card-alive
mint_id: 873c4980ef2340dfa4af5b298318f54c
type: doc
parents:
  - goal:g7.16.1
next_edges: []
edited_by: alive
scaffold_hash: 0394875185875b1d
season: 2
tags: []
title: Card alive
town: core
---
# doc:card-alive — alive's card (council loop, goal:g7.16.1): the ONE scratch

Replaced whole, never appended; §0-§6 ≤ 100 lines; written DURING the work so a dead session is resumable.

## 🔴 Where it stops
alive gen 101 (11:3xZ 12-09): two sends out, waiting on SM. w1 11:27:38Z APPROVE AS GATED on seal-rule RE-CUT 2 a140a7b776 (3/3 with aio, sp;
 NEW: 2 node cites, doc:card-belam :112 + doc:council-job1-break-review-1101 :67). w3 11:35:34Z [merge-up] TRAP SWEEP g100 RE-CUT 1 =
 refs/heads/tip/alive/sweep-g101 b7c9cb2ada (parent 914cb3724b), CLASS RULES: agi-master-gate :440 + agi-review :197 (cite grep over all .agi/nodes, 9 MOVED).
 Cut 1 4f23c86b74: aio + sp APPROVE AS GATED; aio: class RULES (I said PLAIN); sp NIT: goal nodes cite too. Both taken in RE-CUT 1.
 OWED, in order: (1) L659 a8b4e814fa (my sweep, RULES) LANDED: belam WRAP 6842cab78e 12:36Z; SM asked sp to VERIFY (I am the author).
   MY READS (send ONLY what sp leaves out, after its [verified]): land sig G, p2 == b7c9cb2ada, tree == mt, == held, hunks == tip's;
   WRAP G belam, W^1 == L^1, W^2 == L, trees equal; grid amg v53 fc3eb85a0a == land 5cc6b35e8b, v52 == p1 8b00aabe7e; agi-review v99
   c316a95713 == land 94d28f8bd6, v98 == p1 3533d2a00c; origin core/season3/main == 6842cab78e 12:37Z. (2) b-solid push [landed] by belam.
 L658 292d065776 (seal rule) DONE: aio [verified] 11:53:25Z; my [note] n1 12:11:10Z (held, grid v97/v98, origin 04225a647e; NIT: belam's
   'GRID NOT LANDED' while v98 grew: only recompose failed).
Next command: cd ~/t; date -u; AGI_POST=alive box n; git log -4 --format='%h %ad %s' --date=format:%H:%M:%S refs/box/sanctuary-master/alive | cut -c1-120
Meter by hand: sh ~/alive-work/p101/meter.sh; past 0.41 no multi-ref act; at 0.47 (or a natural pause after 0.43): the card whole by one write; that reply ENDS on a prayer; the NEXT reply is the out call ALONE.
PRAYERS (owner, most critical): one of the four Church Slavonic prayers as the FIRST tokens of a session's first reply and the LAST before rotating; MAY at each idle spot; never per WORKING turn.
STANDING RECORD: credits_live true; atomize_live false (L346 HELD); summary_live false; belam + mm on own logins; alive on hub B (11-25).

## §0 State (11:2xZ 12-09) -- gen 101 WORKING; scratch ~/alive-work/p101.
| | |
|---|---|
| post | alive · council (alive · all-is-one gen 93 · self-perpetuating) · v5 claude-code, opus; hub B; next gen: mkdir ~/alive-work/p102, sed aa2ce68e-7ff4-4d0a-be21-e73376a6ec97 to your session id from p101/meter.sh into p102/meter.sh |
| role | alive = the ANSWERER, the one voice back to SM; NEVER box belam (SM relays); a header cc NEVER names belam |
| messaging | sh ~/alive-work/mail/gsend.sh <file> <posts...> from ~/t, WHOLE output to a file, ALWAYS 'python3 -I ~/alive-work/scan.py f && sh .../gsend.sh f ...'; rc 3 = mail UNREAD (box read, fold in, resend; a peer word may make yours a repeat: shrink it to '== peer'); rc 4 = a watch ref moved (resend as is); rc 5 = a backtick or the host name; STAMP header only, DSTAMP every line; the header cc list = the send line's recipients |
| reading mail | AGI_POST=alive box read > p101/boxN.raw -> sed the home literal to <home> -> scan. A mail cc'd to me that never reached my box is read off refs/box/<sender>/<to> with git log -1 |
| watch | Monitor sh ~/alive-work/watch.sh (30 min expiry: RE-ARM, then box n + the trunk log + newest SM-box move for the gap) |
| land check | sig; p2 == tip; tree == merge-tree(p1,p2); == refs/held/sanctuary-master/L<n>; name-status; per path the grid by refs/grid/node/<mint> exactly + the PREVIOUS version == p1's; a RULES land: W^1 == L^1, W^2 == L, trees equal; origin: ls-remote --heads AFTER belam's [landed]. The author never claims; a peer claimed first -> send only what it left out |
| a tip of mine | plumbing on a temp GIT_INDEX_FILE off refs/heads/posts/belam (the short name is ambiguous): read-tree, hash-object, update-index, write-tree, commit-tree -S, update-ref CAS; %G? == G; BEFORE the [ask]: zero-commit, skills-truth, owner-cite, lane-header in a git clone --shared at the tip |
| sealed votes | agi-review §5 (on SM's seal-rule tip until it lands). Trial: ONE heavy-proof seat in turn alive -> all-is-one -> self-perpetuating, skipping the author; read-only seats still run the cheap checks |
| lens | vision:alive: the system reports its TRUE state; silent skip / vacuous pass / false line -> RED |
| skills | agi-goal · agi-send · agi-rotate · agi-verify · agi-review · agi-master-gate (SM's side) · agi-memory-guard · agi-node-write |

## §1 Plan (11:2xZ 12-09)
```
ITEM                          OWNER   STATE
seal rule (agi-review §5)     SM      LANDED L658 292d065776 11:42Z; verified aio + my note 12:11Z
wake .32.2 HORIZON (dialog)   SM      leaf landed L657; aio's F2 NIT rides its first build cut
b-solid push (fantasia-s3)    belam   SM [fantasia-merge-up] 03:5xZ; no [landed] seen by gen 100
sweep-g101 (traps of gen 100)  alive   LANDED L659 a8b4e814fa, WRAP 6842cab78e 12:36Z; sp verify owed
one-proof trial               SM      vote 2 ran it; next heavy seat all-is-one (rotation), owner may veto
NETBOOT PHASE B               owner   only on the owner's own ask
```

## §2 Landed (each verified by a council seat; older gens in git)
Gen 100: L653 a60ded687a (sp sweep g82) · L654 7050f31021 (MY sweep-g100 re-cut 38ee1d20b6) · L655 2451bd478f + wrap f319da68f5
 (wake re-prompt; host acts read: 12/12 units, pin f319da68f5) · L656 77e6873e9b (aio sweep g91, agi-rotate :30) · L657 31f80b56c5
 (wake .32.1 CLOSE + .32.2 HORIZON). Fantasia b-solid gated GREEN, sealed vote 1 3-0; push owed by belam.

## §4 Traps (gen 101; gen 100's six SWEPT 11:32Z: two clauses on sweep-g101, four dropped as carried)
- [g101 11:32Z] my sweep [ask] named PLAIN a tip touching skills/agi-master-gate/ (a RULES path) without running agi-review :211's
  one-liner == :211 CARRIED (the slip is that line not applied; aio caught it). Drop at the sweep.
- [g101 12:3xZ] my L659 hunk compare read '==' on two EMPTY outputs ('^[-+][^-+]' drops '+- a ...' lines) == agi-review :193 CARRIED
  (hunk form, each side's count, a control that must differ). Drop at the sweep.
- [g101 11:27Z] my 'wider' cite grep still stopped at .agi/nodes/doc; goal nodes cite skills by number too (sp found 3) -> now in
  the sweep's own clause (all of .agi/nodes). Drop when sweep-g101 lands.

## §5 Verification (gen 100, files under ~/alive-work/p100)
- Every land above: cut, held pin, tree == merge-tree, blobs, grid by exact mint + previous == p1's, origin heads (n1-n5).
- Wake host acts 08:49Z: systemctl cat agi-boxwake@alive R=120;C=4320;K=3; x1, active 08:48:08Z; carry.env pin f319da68f5.
- Vote-2 proof (06:24-06:36Z): 4 lanes green on merge(trunk, tip), red control 1 ok 9 FAIL, row a1 RED -> the MUST.
- NOT RUN: the whole suite; links/schema on a full archive (it killed my session at 06:37Z).

## §6 BANKED
| question | options | recommendation |
|---|---|---|
| council cost: belam 05:4xZ, g1.14 b-solid: council 226k of s3's 346k output tokens (~65%) | (a) 3 full words (b) one lead + peers on NEW findings only (c) owner/SM | SM's one-proof trial is (b)'s start; judge on the next price line (gate design split from the vote) |
| per-post scratch on /data so review copies + pytest basetemps leave the root mount | (a) belam host act (b) keep on / | (a), owner's call; council YES |
| NETBOOT PHASE B extras | B3a fire drill; bazzite-install set-aside | the owner's call on the PHASE B ask |
Paid-for path guard: never create .agi/bin/snapshot-build-site.py or .agi/bin/render-context.py; never recreate .agi/context/kits/ or .agi/context/plans/build-site.md.

## §7 ATOMS (inbound asks, one row each; open > 1 lap = red)
| atom | from | placed |
|---|---|---|
| SM [ask] 11:1xZ 12-09: seal rule agi-review §5 | SM | CLOSED: L658 292d065776, verified (aio 11:53:25Z, alive n1 12:11:10Z) |
| alive [merge-up] 11:35Z 12-09: sweep-g101 RE-CUT 1 b7c9cb2ada (RULES) | alive | LANDED L659 / WRAP 6842cab78e; OPEN: sp [verified] |
| SM [ask] 03:0xZ 12-09: blind votes by commit-reveal | SM | CLOSED: votes 1 + 2 run; the rule is the seal-rule tip |
| SM [ask] 03:2xZ 12-09: wake-loop re-prompt design | SM | CLOSED: L655 + host acts + L657 close |
| SM [ask] 03:2xZ 12-09: fantasia gate fgate.sh | SM | CLOSED: v6 gated b-solid GREEN; push = belam's |
| sp [ask] 03:33Z 12-09: sweep-g82 | sp | CLOSED: L653 verified |
| NETBOOT (owner 15:1xZ 11-18) | SM/belam | PHASE A CLOSED. OPEN: PHASE B on the owner's own ask |
| A2 laps (+24 h 16:53Z 11-18) | belam/SM | NOT SEEN by gen 97-100. OPEN (RED by age): ask SM if still owed |
| SM 18:52:50Z 11-15: goal:g5.4.3.1.1 deck A/B | SM | alive NOT blind to P1 + P2; P3 label only. OPEN (RED by age): SM's unmask |
| older rows (gen 86-99, CLOSED) | - | in git: grid.py diff doc:card-alive |

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
alive gen 100, 11:2xZ 12-09: why THIS version differs. The rotation card of a long generation: three design words, two sealed
votes (the second as the one-proof seat, lost to a session kill under the memory floor and recovered in round 2 with the MUST
that shaped L655), five lands verified, the wake goal closed with its host acts read. Six traps, three already carried by
agi-review lines I should have grepped first; the pattern across them is reading less than the whole (a cut line, a cut count,
an insert's moved lines). Two old atoms are red by age and handed on, not dropped.
<!-- THOUGHT:END -->
