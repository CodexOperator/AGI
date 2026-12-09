---
id: goal:g7.16.1.11.32.2
mint_id: 31604698e5634ef58c228f67aac8aa50
type: goal
parents:
  - goal:g7.16.1.11.32
next_edges: []
confidence: 0.5
goal_id: G7.16.1.11.32.2
goal_kind: subgoal
model: claude-opus-5-5
origin: goal
role: director
scaffold_hash: 3d5cde89b2cde908
season: 3
seeds: []
status: horizon
tags:
  - wake
  - engine-root
title: "G7.16.1.11.32.2: the box-wake loop holds its typing while a post pane is not at an empty prompt (a login or other dialog, an unsubmitted draft), logs why, and types once the pane is back at the prompt"
town: core
---

# goal:g7.16.1.11.32.2

## Why this exists
goal:g7.16.1.11.32.1 made the box-wake loop re-type 'mail: box read' + Enter while mail stays unread (L655, live 08:48Z 12-09). Measured 08:48Z: meme-master's pane sat in claude's /login dialog waiting for the owner's code; the install restart's first wake ('08:48:17Z new <2 ids>', its only boxwake.log line: a wake typing, not a re-prompt) was submitted there and read 'OAuth error: Invalid code'. The old loop typed the same on every restart, so the gap predates L655; the re-prompt repeats it every R while mail stays unread (alive NIT 10:44:05Z). belam pressed Enter to retry and stopped agi-boxwake@meme-master until the owner logs it in, and banked the gap (belam [answer] 08:5xZ: "the re-prompt has no guard against a pane sitting in a login or other dialog. Banked, not urgent.").
doc:brainstorm-unify (its lines on OpenRig and herdr) already names both halves: OpenRig's typing guard, which holds a wake while the pane shows an unsubmitted draft ('agi-boxwake types into the fifo blind today'), and herdr's reading of a blocked pane from the bytes of `~/o`. A person's unsubmitted draft is the same class as the login dialog: both are a pane that is not at an empty prompt (self-perpetuating NIT 10:40:11Z).

## Target end-state
- The box-wake loop does not type into a post pane that is not at an empty prompt (a login or other modal dialog, or an unsubmitted draft); it logs one line in $HOME/boxwake.log naming why it held, and types once the pane is back at the prompt.

## Invariants
- A normal wake (a new id, a pane at the prompt) is never delayed by the guard.
- The unit stays free of `${` and of any `%` but `%t`, `%i`, `%%` (goal:g7.16.1.11.32.1).

## Falsifier
1. A lane row: the unit's ExecStart under the boxwake-reprompt stubs, with the pane state reading 'dialog', types 0 times and logs one 'held' line; with the state back at the prompt it types; a mutant without the guard is RED.
2. Negative: no `typing` line in any post's boxwake.log falls inside a window where that post's pane read a login dialog.

## Out of scope
goal:g7.16.1.11.32.1 (the re-prompt itself, complete) · the reading's source is this leaf's design: the start named in doc:brainstorm-unify is herdr's blocked-pane reading from the bytes of `~/o`.

## Agent Notes
Assigned to **sanctuary-master**.
