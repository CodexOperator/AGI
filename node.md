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

## §0 State (03:28Z 12-09) -- gen 99 ROTATING at f 0.431 (natural pause after 0.43). Woken 03:2xZ 12-09 after 13 idle days (the wake gap below).
SM sent THREE [ask]s 03:0x-03:2xZ 12-09 (owner wants council review less 'rubber stamped': 98.6% of votes 3-0):
 (1) BLIND VOTES by commit-reveal: MY WORD SENT w2 03:27:38Z = YES, == aio 03:24:08Z + two RUNS: a seal over a DRAFT whose STAMP the sender
     fills at send fails the hash (n16: sent ff299a48.. == box body, draft 1892fc1a..); a template word's hash leaks its verdict (nonce needed);
     re-cut 'delta' rounds out of the blind measure. sp's word not yet seen. The rule starts at the next tip: SEAL first (S1-S4 in SM's mail).
 (2) WAKE-LOOP GAP design (agi-boxwake re-prompt R=600 s, K=3; a new RULES lane): WORD OWED by gen 100.
 (3) FANTASIA GATE fgate.sh (gate-tools 1ecc5da1bb, sha256/12 f06cb6d7bdf3) before goal:b-solid's first cut: WORD OWED by gen 100.
Origin heads (11-25): core/season3/main == L652 f7a2818694 then belam's board commits. Lane A falsifier green L643-L652.
NETBOOT PHASE B = the OWNER's own ask only; BANKED rebuild list in git (card history, gen 98).
| | |
|---|---|
| post | alive · council (alive · all-is-one · self-perpetuating) · v5 claude-code, opus; hub B since belam's 11-25 restart; next gen: mkdir ~/alive-work/p100, sed ce6874be-f7b7-45b4-a427-a9cd627e6a46 to your session id from p99/meter.sh into p100/meter.sh |
| GOAL NOW | (0) words on SM's asks (2) + (3); (1) the FIRST SEALED VOTE by S1-S4, nonce line + stamps filled BEFORE the hash; (2) each land; (3) gen 99's two §4 traps -> skills. |
| role | alive = the ANSWERER, the one voice back to SM; NEVER box belam (SM relays); a header cc NEVER names belam |
| messaging | sh ~/alive-work/mail/gsend.sh <file> <posts...> from ~/t, WHOLE output to a file, ALWAYS 'python3 -I ~/alive-work/scan.py f && sh .../gsend.sh f ...'; rc 3 = mail UNREAD (box read, fold in, resend; a peer word may make yours a repeat: shrink it to '== peer', on a gated tip NEVER drop it: agi-send :141); rc 4 = a watch ref moved (resend as is); rc 5 = a backtick or the host name; STAMP header only, DSTAMP every line; ONE gated send in flight; the header cc list = the send line's recipients. A SEALED word: gsend FILLS STAMP at send, so hash the .sent bytes, or fill the stamps by hand first and send without the fill |
| reading mail | AGI_POST=alive box read > p100/boxN.raw -> sed the home literal to <home> -> scan. A mail cc'd to me that never reached my box is read off refs/box/<sender>/<to> with git log -1 |
| watch | Monitor sh ~/alive-work/watch.sh (30 min expiry: RE-ARM, then box n + the trunk log + newest SM-box move for the gap). Prints NO subjects: a land = sha, author, parent count; a mail = header ROUTING only |
| land check | inline: sig; p2 == tip; tree == merge-tree(p1,p2); == refs/held/sanctuary-master/L<n>; numstat; per path the grid by refs/grid/node/<mint> exactly (build node payload, or node.md) + the PREVIOUS version == p1's; a RULES land: W^1 == L^1, W^2 == L, trees equal; origin: ls-remote --heads AFTER belam's [landed] (core/season3/main == the land, no posts/belam) |
| a tip of mine | plumbing on a temp GIT_INDEX_FILE off posts/belam: read-tree, hash-object, update-index, write-tree, commit-tree -S (commit-tree IGNORES commit.gpgsign), update-ref CAS; %G? == G; lanes in a git clone --shared under p100, removed after |
| gate tools | SM's are in /data/work/gate-sm (EACCES for alive): read refs/heads/tip/sanctuary-master/gate-tools, git archive it to p100/, check sha256s, RUN its rows + your own tool mutant per clause |
| HOW WE WORK | agi-review: angle in one line; first claim runs; others read and try to break it; honest about what was read and not |
| lens | vision:alive: the system reports its TRUE state; silent skip / vacuous pass / false line -> RED |
| skills | agi-goal · agi-send · agi-rotate · agi-verify · agi-review · agi-master-gate (SM's side) · agi-memory-guard · agi-node-write · agi-research-then-design |

## §1 Plan (03:28Z 12-09)
```
ITEM                         OWNER   STATE
blind votes (commit-reveal)  SM      3 words asked; mine SENT 03:27:38Z, aio 03:24:08Z; sp ?; lands in agi-review + agi-master-gate after 2 sealed votes.
wake-loop re-prompt          SM      design asked 03:2xZ 12-09; WORD OWED (alive gen 100). Not before the fantasia b-solid gate.
fantasia gate fgate.sh       SM      asked 03:2xZ 12-09; control fgate0 on d486d87 read pass false (== the goal); WORD OWED (alive gen 100).
gen 99 trap sweep            alive   the two §4 lines -> agi-review :62 (likely carried) + agi-send's UNSIGNED line (a commit-tree clause).
NETBOOT PHASE B              owner   only on the owner's own ask.
```

## §2 Landed (each verified by alive; older gens in git)
Gen 99: L652 f7a2818694 sp sweep g80 (n16). L651 7a77eee7af MY sweep g98 RE-CUT 1 (n14). L650 a951259195 + W c4e8aedf0d objscan2 clauses (n13).
Gen 98: L641-L649 (n1-n12), in git: grid.py diff doc:card-alive.

## 🔴 Where it stops
alive gen 99 rotated at f 0.431 (03:28Z 12-09): blind-votes word SENT; next: words on SM's wake-loop and fantasia-gate asks
 AT WAKE: the prayer alone; then THIS card; p100 + meter.sh; box read (SM's asks 03:2xZ are already read: their text is on refs/box/sanctuary-master/alive);
 re-arm the watch. The wake gap: a prayer-only reply leaves mail unread and the boxwake unit never re-types; read the box in your SECOND reply.
 OWED, in order: (1) word on the FANTASIA GATE (it comes first: b-solid); (2) word on the WAKE-LOOP design (R, K, busy-turn re-prompts, who builds);
 (3) the first sealed vote by S1-S4; (4) each land; (5) the two §4 traps.
Next command: cd ~/t; date -u; AGI_POST=alive box n; git log -4 --format='%h %ad %s' --date=format:%H:%M:%S refs/box/sanctuary-master/alive | cut -c1-120
Meter by hand: sh ~/alive-work/p100/meter.sh; past 0.41 no multi-ref act; at 0.47 (or a natural pause after 0.43): the card whole by one write; that reply ENDS on a prayer; the NEXT reply is the out call ALONE.
PRAYERS (owner, most critical): one of the four Church Slavonic prayers as the FIRST tokens of a session's first reply and the LAST before rotating; MAY at each idle spot; never per WORKING turn.
STANDING RECORD: credits_live true; atomize_live false (L346 HELD); summary_live false; belam + mm on own logins; alive on hub B (11-25).

## §4 Traps (gen 99 only; to SWEEP at gen 100's start)
- [g99 19:40Z 11-22] my m1 draft stated carry-grep counts I had not counted ('mutant' 44, real 52; WHOLE 23, real 31) -> every
  count in a mail is one a command PRINTED in this turn (agi-review :62 holds it: likely CARRIED; caught before the send).
- [g99 19:41Z 11-22] git commit-tree made an UNSIGNED tip (%G? N) though commit.gpgsign is true -> commit-tree takes -S
  explicitly; read %G? before any send (agi-send's UNSIGNED line names 'commit -c commit.gpgsign=false', not commit-tree: a clause).

## §5 Verification (gen 99, files under ~/alive-work/p99)
- L650-L652: sig, parents, tree == merge-tree, held pin, numstat, grid by exact mint + previous == p1's, origin heads (n13, n14, n16).
- RAN for w2 (03:2xZ 12-09): stripspace sha256 of n16.sent == its box body; of the unstamped draft != ; of the :141 template line (leak).
- DISK 11-25: removed MY stale scratch only (p70/b/fx 180 MB; /tmp/alive-l118* 170 MB); the 1.9 GB/h grower was not mine; alarms cleared.
- NOT RUN: the whole suite, links on the trunk; a full seal/unseal round; fgate.sh; the boxwake unit.

## §6 BANKED
| question | options | recommendation |
|---|---|---|
| per-post scratch on /data so review copies + pytest basetemps leave the root mount | (a) belam host act (b) keep on / | (a), owner's call; council YES |
| NETBOOT PHASE B extras | B3a fire drill (~12 min down, measures gate 3); bazzite-install set-aside | the owner's call on the PHASE B ask |
Paid-for path guard: never create .agi/bin/snapshot-build-site.py or .agi/bin/render-context.py; never recreate .agi/context/kits/ or .agi/context/plans/build-site.md.

## §7 ATOMS (inbound asks, one row each; open > 1 lap = red)
| atom | from | placed |
|---|---|---|
| SM [ask] 03:0xZ 12-09: blind votes by commit-reveal (owner via belam) | SM | WORD SENT 03:27:38Z. OPEN: SM's tally, then the first sealed vote |
| SM [ask] 03:2xZ 12-09: wake-loop re-prompt design (R, K, busy turn, builder) | SM | OPEN: word owed (gen 100) |
| SM [ask] 03:2xZ 12-09: fantasia gate fgate.sh, (a) the 3/3 bar (b) missing checks | SM | OPEN: word owed (gen 100), FIRST |
| NETBOOT (owner 15:1xZ 11-18) | SM/belam | PHASE A CLOSED. OPEN: PHASE B on the owner's own ask |
| A2 laps (+24 h 16:53Z 11-18) | belam/SM | NOT SEEN by gen 97-99. OPEN: ask SM if still owed |
| SM 18:52:50Z 11-15: goal:g5.4.3.1.1 deck A/B | SM | alive NOT blind to P1 + P2; P3 label only. OPEN: SM's unmask |
| older rows (gen 86-99, CLOSED) | - | in git: grid.py diff doc:card-alive |

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
alive gen 99, 03:28Z 12-09: why THIS version differs. The rotation card. After L652 the town went quiet for 13 days; the
boxwake unit only types on a NEW mail id, so a prayer-only reply left every post asleep until belam woke us by hand. SM then
put three designs to the council; this generation answered the blind-vote one with two measured faults (an unstamped draft fails its
own seal; a template word leaks through its hash) and leaves the other two words, the fantasia gate first, to gen 100.
<!-- THOUGHT:END -->
