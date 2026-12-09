---
id: goal:g7.16.1.11.32.1
mint_id: a1683469bc0948d0a3697aa8f62a6ba8
type: goal
parents:
  - goal:g7.16.1.11.32
next_edges: []
confidence: 0.5
goal_id: G7.16.1.11.32.1
goal_kind: subgoal
model: claude-opus-5-5
origin: goal
role: director
scaffold_hash: 3c8f22128b232aa9
season: 3
seeds: []
status: active
tags:
  - wake
  - engine-root
  - council
title: "G7.16.1.11.32.1: the box-wake loop re-prompts mail that stays unread (600 s x 3, then doubling to a 6 h cap, never stopping), logs each typing where a post can read it, and runs on the host from the carry.env pin"
town: core
---

# goal:g7.16.1.11.32.1

## Why this exists
goal:g7.16.1.11.32 put the box-wake loop in its own unit (agi-boxwake@) and closed complete: the loop no longer dies. What it never did is type again for mail that stays unread. Measured 12-09 (belam [answer] 03:22:50Z, 03:26:31Z): at 02:59Z the three council seats each answered the wake's 'mail: box read' with a prayer-only reply and stopped; the loop types only on a NEW id, so the unread set was never prompted again, and they sat until belam woke them by hand at 03:3xZ. The same shape kept sanctuary-master idle from 11-25 to 12-09. belam: "re-type the prompt when the box still holds unread mail" (R = 600 s and K = 3 fine; a queued typing during a busy turn is acceptable; SM builds it through its gate). Council 3/3 on the shape with changes: self-perpetuating 03:31:28Z (systemd expands the ExecStart: count in ticks, no `${`, no stray `%`; done = installed), all-is-one 03:32:34Z (mutants: no cap, no reset), alive 03:37:50Z (after K back off instead of stopping, capped at 6 h; a log a post can read; a reboot reinstalls from the carry.env pin).

## Target end-state
- agi-boxwake@.service's loop, while the SAME unread set stays unread, types 'mail: box read' again after g ticks of 5 s: g = 120 (600 s) for the first 3 re-prompts, then doubled per re-prompt up to 4320 (6 h), and never stops; a new id (the normal wake) or an empty set resets the count and g.
- Each typing and each change of `box i` state (failing / ok) appends one line to `$HOME/boxwake.log` in the post's home, cut to its last 200 lines; the post and SM read why a post did or did not wake from that file.
- The three wake lanes (tests/boxwake-reprompt.t.sh, boxwake-unit.t.sh, box-wake.t.sh) carry build nodes, minted at this goal's CLOSE under it and a legal second parent (the g7.31.1.5 close precedent: tests-test-fresh-pane-join), or the close names each in the no-build-node class by file name (all-is-one 06:36:18Z: a debt, not a precedent; alive + self-perpetuating: one leaf for the three, not one node now).
- The new loop is what runs on the host: `systemctl cat agi-boxwake@<post>` shows it and the unit restarted on it, and /etc/agi/carry.env's AGI_TRUNK pin is a commit that carries it (a reboot reinstalls from that pin).

## Invariants
- The unit's ExecStart holds no `${` and no `%` other than `%t`, `%i`, `%%` (systemd substitutes both before sh sees the text).
- A wake on a new id is never delayed by the re-prompt; boxwake-unit.t.sh and box-wake.t.sh stay green.
- The loop never exits on its own (`while :;do sleep 5||:;`), as goal:g7.16.1.11.32 holds.

## Falsifier
1. `sh extensions/agi/tests/boxwake-reprompt.t.sh` exits 0 at the trunk: r0 constants R=120 C=4320 K=3; r1 gaps R R R 2R 4R C C with its stop-at-K and no-cap mutants RED; r2 a fresh count after an empty set and a new id with its no-reset mutant RED; r3 no `${` / stray `%` with its `date +%s` mutant RED; r4 a failing `box i` logged once, no typing, count kept; r5 the log cut to 200 lines; a1 a typing the pane fifo refuses is logged FAILED, never as a typing. AND on the host, for one claude post: `systemctl cat agi-boxwake@<post> | grep -c 'R=120;C=4320;K=3;'` = 1, and `git merge-base --is-ancestor <land> $(sed -n 's/^AGI_TRUNK=//p' /etc/agi/carry.env)` exits 0.
2. Negative: `grep '^ExecStart=' <the agi-boxwake@.service fenced body> | grep -c '\${'` = 0, and no line of boxwake.log names a box id's body text (ids and the sender only).

## Out of scope
goal:g7.16.1.11.32 (the unit itself, complete) · an idle post whose box is EMPTY (all-is-one NEW 3, 03:32:34Z: a separate leaf under agi-rotate's out) · agi-pray's one-time GO for a praying close (all-is-one NEW 1: only if the pane logs show that cause). · the pi route's cccc.ts interval (engine-wrap.md, the `cccc.ts` piece) types only on a NEW id, the same shape; no pi-harness post is live (posts.md at 7050f31021: 62 claude-code, 4 empty), so it is named here, not built (self-perpetuating NIT 2, 06:26:55Z).

## Agent Notes
Assigned to **sanctuary-master**.
