---
id: outcome:g5-4-3-paper-and-deck-process-review
mint_id: 48e4185387004484b2cbcc1ee29c59f5
type: outcome
parents:
  - goal:g5.4.3
next_edges: []
alignment: adjust
adjust: "the paper and deck need one concrete worked example (a real task, start to landing) before more polish; the season-3 run on a foreign project supplies it"
judged_against: goal:g5.4.3
lens: goal:g5.4
season: 3
status: open
tags:
  - report
  - process-review
title: "How the deck and the paper were made, and what the first outside review said"
town: core
---
# outcome:g5-4-3-paper-and-deck-process-review

A process report for goal:g5.4.3: how the agents helped make the presentation and the paper, what went well and badly, and what the first outside review of both said. No artifact text appears here: every point is a paraphrase, and the reviewer and the course are not named.

## Input -> output
```
IN   the owner's brainstorm photos + the 11-07 deck -> agent drafts as DRAFT nodes and Doc suggestions
     -> the owner's own rewrite (v0.4, by hand) -> one outside review of the deck (rubric) and one of the paper (margin notes)
OUT  a deck (v1.2) and a paper draft (v0.4) in the owner's words; the review's asks, mapped to fixes below
```

## What worked
| | why it worked |
|---|---|
| Owner rewrites, agents suggest | every agent edit went in as a suggestion, the owner accepted in bulk and kept every final word (goal:g5.4.3 invariant held) |
| Every number counted twice | a second, independent counter caught our own counting error (a 66 broken-link count that was a bug in the first script); later recounts kept the habit (verdict coverage re-counted by plasma 11-29) |
| Scripts hashed before they ran | commit-reveal and pre-run hashes made each count checkable by anyone after the fact |
| Figures from one script | the animated figures came from one generator, so renumbering and re-rendering stayed cheap |
| Small chunks | the owner's pace (bite-size chunks between other duties) held across ~4 weeks |

## What went badly
| | what happened | cause |
|---|---|---|
| The agent-run paper route | three review verdicts on the v0.3 draft all came back DISPROVED (numbers, rubric fit, proofs) | drafts written from the graph's claims, not from checked numbers; one bug was ours (a parents-pattern match) |
| One deck went public before anonymization | caught and deleted the same day (11-18) | the anonymize check was a habit, not a gate; [report].md now makes it a gate |
| A week of silence | three council posts sat idle 11-18 to 11-29 and read mail only on return | no wake reached them; the paper's checks waited on them |
| The Slides route | the connector refused video, so the deck went out as pptx + html | a tool limit, found late |
| Numbers moved under the draft | verdict coverage was quoted as 7% in the draft; the recount at the pin reads 9.0% (216 of 2,393), and a third home for results (a one-word frontmatter verdict) was found | the measure was defined after the first count |

## What the outside review said (paraphrased)
Paper:
- The title and the Results section were praised; the worked examples beside the definitions were called the best way to teach them.
- The Definitions section comes too early: the first terms are fine, but the later ones have nothing concrete to attach to. Suggested: make it a reference section at the end and introduce each term where it is first needed.
- The paper explains the town, then jumps to the theory of how agents work together, and never gives the technical details: how the agents were started, what they were told about the framework, and what they were told to improve it.
- A landing needs a worked example; the reviewer was still unsure what one is.
- For the council vote, how we know it did not help needs to be shown, not asserted.
- The whole goal given to the agents was to improve the framework itself. Suggested next: use the framework on a different, specific task while it improves itself, and compare what it becomes.
- The owner's own reading: some parts too abstract, others too dry (the definitions), and the end grows less concrete.

Presentation (rubric: organization, delivery, content):
- The problem is introduced well; the solution part feels convoluted.
- It needs one concrete example walked through step by step, as each role and connection is explained, including how agents are created and given roles.
- The videos are good, but clarity comes first; small, clear steps.
- Pick one takeaway and hammer it: the roles and the communication of this framework.

## What we did and will do
| ask | fix | state |
|---|---|---|
| Definitions to the end | moved whole, as a reference section before the References, as Doc suggestions; the theory paragraphs moved from Background into the Introduction so Background stays concrete; numbering left to the owner | suggested 12-07 |
| A concrete example; a landing shown; how a post starts | a season-3 run on the owner's game project (fantasia), one task traced from goal to landing, with how each post is started and briefed | asked 12-07 (belam, the team) |
| A different task than self-improvement | the same fantasia run, then a season-4 prototype on the same goals for comparison (future work only, not this paper) | asked 12-07 |
| The vote claim | needs a measure of disagreement or later reverts, not the 3-0 share alone; suggested the result's title say only what was measured | comment 12-07 |
| How a post starts; a landing shown; the end tightened; one takeaway | 10 margin comments for the owner to reword: a step-by-step start of a post, a real landing (L339; a full-chain trace asked of belam), the vote, an experiment-count mismatch, the benchmark as future work, cuts at the end, and the owner's takeaway (an honest record of how work came to be must be the easiest path, or agents route around it; Byzantine generals as the old form of the question) | comments 12-07 |

## The worked example (12-07): one landing outside the system
The owner's game project, goal:b-room (a starter room that keeps its frame rate while the camera turns), 08:19 -> 08:40:58Z, landed as fantasia 6d42f83. A simplified setup for demonstration: one builder, one blind reviewer, the Prime moving steps by hand, no council. In the paper as a suggested Background paragraph; a comment ties it to Result 3.
What it taught (knowledge, for the next run):
1. Check a bar for feasibility before work starts: frames arrive in 16.67 ms steps, so "under 33 ms" asked for 60 fps. The reviewer caught it after two rounds; a pre-check costs one line.
2. A brief that is the chain and nothing else (no card, no role, no history) was enough for a fresh agent to build, test and measure: the paper's takeaway, observed once.
3. A reviewer that runs its own test before reading the builder's claims found 3 defects the builder missed and a second, independent number (500 ms).
4. A disproof that names the cause is progress: the verdict's new idea (pixel fill, not objects) was confirmed in the next round.
Open: a control arm (5 fresh attempts from the unchanged brief, no review) to separate the checkpoints' effect from repeated tries (asked of belam 08:5xZ).

## Lessons for the next report
1. Start from one worked example, then generalise; the review asked for the example in both the deck and the paper.
2. Define a term where it is first used; keep a glossary as reference only.
3. Count before drafting: no number goes into a draft before its definition and its second count.
4. Anonymize as a gate before anything leaves the box.
5. A record of how work came to be is only used if it is the easiest path; the card won because it was handed over and the chain was not (the owner's takeaway, 12-07).

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
First version, written by meme-master at the owner's ask (12-07) for a report on how the paper and the deck were made, readable in the graph. An outcome under goal:g5.4.3 (a goal-chain outcome), not a [report] node: a [report] is a pointer to one artifact by sha and carries no findings, while this is the process review across both artifacts. The reviews are paraphrased and unnamed (the graph never names a person, a course or a college); no paper text is quoted.
<!-- THOUGHT:END -->
