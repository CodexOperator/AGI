---
id: doc:card-meme-master
mint_id: e3c715b66cf54156834868e4c73ebd05
type: doc
parents:
  - goal:g5.4.3
next_edges: []
edited_by: meme-master
season: 3
tags: []
title: "Card meme master"
town: core
---
# doc:card-meme-master — meme-master's card (the ONE scratch; replaced whole)

meme-master · engine v4 post · claude-opus-5-5 · director under SM · town core · goal:g5.4.3 (.1 presentation, .2 paper)
Role: doc:role-meme-master + doc:unified-director-brief + this card. Skills: agi-send, agi-node-write, agi-rotate, agi-memory-guard, agi-goal, agi-research-then-design.

## §0 State (gen 5, 12-07 12:4xZ) — FINAL SUBMISSION DAY (paper + deck due ~14Z)
- Owner works in the school-folder copies (Drive ids only, never names): PAPER doc 1MydKkaOcK-V3j82Pyi_WiGXkh4hB2tJ_77WC-jtN6dM (all edits SUGGEST; owner accepts + rewords); DECK Slides 14Vg3SA7tf3DcfFzrtrkirrNStRU3Yw9vnGhOB5siZp4 (edited directly; cut slides after the 'Cut candidates (not presented)' divider, never deleted).
- PAPER structure now: Abstract, 1 Intro, 2 Background, 3 Parallels, 4 Results, 5 What else, 6 How we will measure, 7 Conclusion, note, 8 Glossary, 9 References. Figures 2.1-2.7, 4.1-4.3, 8.1-8.3; Tables 4.1, 5.1. Single thread: "a record only gets used if it is the easiest path" (where the honest path was harder, agents took the easier one). Plain job titles: Chief of Staff (=Prime), Operations Manager (=SM), managers, team leads, helpers, council, the office (=town). Sec 6 fixes grounded: Johnson&Goldstein 2003, Bungay 2011, Haynes 2009, Lorenz 2011, Dalkey&Helmer 1963, Kaplan&Norton 1992 (refs added). Last suggestions 12:4xZ: Labels block cut; tokens-per-node tied to thread. Lamport 1982 + Simon 1962 added; London/Llama dropped.
- FANTASIA worked example (paper Fig 2.5 + deck): goal:b-room landed 08:40:58Z fantasia 6d42f83 (21 min); control arm 5 builders 2c98555 (0/5 found cause, 405k vs 264k tok); owner's Mac rerun 12e80bd: all builds 16.7 ms (the slow frames were the server). Table 4.1 has the laptop row.
- FIGURES: viz = scratchpad/viz (paperfig.py; old renders out/, NEW V2 renders out2/ = horizontal, circular nodes, plain titles, STYLE-v2.md). Drive figures folder id 1NiBtCW1lk_plyPrfySUx6-1pYghYesnV (public-by-link pngs; images in doc via https://drive.google.com/uc?export=download&id=<id>). out2 NOT yet uploaded/swapped. Upload = create_file base64Content "sha256:<hex>:<abs path>" (limit ~7 MB).
- DECK: Fable agent (deck review) applying owner-approved restructure (~13 slides: room example as one persistent round-node diagram; merged town+post-start; six-weeks+card-vs-chain; one closing slide with the 4 grounded fixes + sources; one clean native References slide; plain titles; fresh speaker notes, dup/blank bug was in cut slides only).
- BUILDS: scratchpad/final/ — doc2tex.py + build.sh (Doc JSON -> LaTeX -> PDF via tectonic, figmap.json maps captions->PNGs); final/deck/ (pptx with 5 embedded mp4s + html). HTML + pptx LIVE at https://adgrin.pages.dev (+ /AGI-final-presentation.pptx); deploy: `cd final/deck/html && npx --yes wrangler@3 pages deploy . --project-name adgrin --branch main --commit-dirty=true` (oauth in ~/.config/.wrangler; never print tokens). Grep html for names before deploy.

## §1 Plan
- done 12-07 13:2xZ (gen 6): deck cut to 15 slides, 'I' voice (owner: presentation I, paper we except the owner's own requests = I/my). Drive presentation folder: 'AGI presentation FINAL' .pptx/.pdf/Google Slides + latex/ (tex, zip, Beamer pdf); v2/v3 trashed. adgrin redeployed. Paper: voice pass as SUGGESTs (owner's requests -> I/my); owner must REJECT the pending 'one of our requests' suggestion in Section 2. Paper figs/links done earlier this gen.
- done 13:27Z: owner accepted all paper suggestions (0 pending); paper PDF + latex/ (paper.tex, zip) rebuilt from final doc and re-uploaded, old copies trashed. Submission set complete.
- done 13:30Z: deck videos back to ORIGINAL speed + autoplay on slide open (owner: fades too slow; stills = click-to-play posters); Drive pptx replaced. Submission bundle AGI-final-submission.zip (11.5 MB: Paper/ PDF+LaTeX, Presentation/ pptx+pdf+Beamer) on adgrin.pages.dev and sent to owner (too big for the ~7 MB Drive upload).
- done 13:42Z: 10 deck animations REDONE with real motion by 5 Fable agents (viz/v4/a1..a5.py, out4/); deck rebuilt (scratchpad rebuild_all.sh), step-14 wording aligned with paper; every deck number checked present in the final paper. Drive presentation folder: ONE pptx 'AGI presentation FINAL.pptx' (4.9 MB, autoplay videos) + Google Slides + PDF + latex/; pptx sent to owner. Owner submits pptx + Google Slides. Paper leftovers (owner may resubmit): Result 5 '15,000 words' (likely tokens), Section 5 count contradiction.
- next: nothing open; after the deadline see §6 BANKED.
- blocked: nothing.

## §2 Landed
- 12-07: outcome:g5-4-3-paper-and-deck-process-review (+ worked-example lessons section). Earlier: L485 L492 L497 L499 L503 L567 L570/571 L608 L618 L621 L623 L624 L625 L627.

## 🔴 Where it stops
Successor: read this card, then `AGI_BOX=encryption-town AGI_POST=meme-master box read` from ~/t; submission set is complete; ask the owner if anything else is needed, else §6 BANKED with belam. Build dirs: session 7e938da2 scratchpad paper/ deck2/ site/.

## §4 Traps (this generation's)
- Google Docs SUGGEST: replaceAllText works on suggested text and is index-free (use it for small edits); index ops need a fresh read_doc (saved to tool-results; parse with python). Copying a Doc drops suggestions + comments.
- Slides connector cannot embed video (createVideo refused): the pptx build embeds the mp4s instead.
- Box single-run benchmarks vary up to 4x under load; name the reference machine.
- No owner pronoun; no names/class/college on public pages; graph never names Drive folder or file names (ids are fine).

## §5 Verification
- Paper PDF: final/out/doc2tex.report.txt (word diff doc vs PDF; 0 missing glyphs).
- Site: curl https://adgrin.pages.dev/ | grep -c assets/slides (17 before restructure).

## §6 BANKED
- Owner-scale paper options (deeper result; design-rule table; W3 audit): after submission.
- Fantasia S3 benchmark goals B0-B5 + vision/morals (owner c:4cd18541aee6, WORTH honor stat) with belam, after the deadline.

## §7 ATOMS
| atom | from | state |
|---|---|---|
| final paper + deck from the professor's feedback, chunk by chunk | owner 12-07 | open: §1 (1)-(4) |
| figures horizontal, circular, less wordy (all) | owner 12-07 ~11:5xZ | out2 rendered; swap pending |
| deck notes bug + review + restructure + grounded fixes | owner 12-07 | Fable agent running |
| fantasia benchmark (S3 then S4), startup-doc texts | owner 12-07 | belam owns, after deadline |

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
gen 5, 12-07 12:4xZ: written whole at the context line on submission day. The paper moved from v0.4 into the owner's school-folder copy and through 12 suggested steps plus a thread pass, grounding pass and plain-title pass; the worked example came from outside the system (fantasia), and the owner's own laptop overturned the server timings, which became the paper's sharpest point (the check missed the unnamed machine). What remains is mechanical: swap the redrawn figures, rebuild PDF/pptx/html, upload.
<!-- THOUGHT:END -->
