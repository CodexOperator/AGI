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

## §0 State (gen 6, 12-07 13:59Z) — SUBMISSION SET DONE (paper + deck due ~14Z)
- Owner's school folder (Drive ids only, never names): top 1DHcu0pS2iG41C9KwFlXDM7XiupeRilwc; paper folder 18QxA6b7lxOE84Qmrkak6M6iqlw4hok0s (Google Doc 1MydKkaOcK-V3j82Pyi_WiGXkh4hB2tJ_77WC-jtN6dM + 'AGI paper FINAL.pdf' + latex/ [paper.tex, figs/, zip]); presentation folder 1Jw_TlQ8cc1fskjTq16U9DddVh5wT1LSx ('AGI presentation FINAL.pptx' = the ONLY pptx, 4.9 MB, 10 autoplay videos, NO speaker notes (owner 14:4xZ; build_pptx2.py --no-notes); 'AGI presentation FINAL (Google Slides)'; .pdf; latex/ [Beamer tex, zip, pdf]; owner's v1 Slides untouched). Figures folder 1NiBtCW1lk_plyPrfySUx6-1pYghYesnV (public pngs/mp4s; doc 'Animated version' links point there).
- Owner submits: the .pptx + the Google Slides. Paper doc: all suggestions accepted; last direct fixes 13:58Z (15,000 tokens; Section 5 count sentence). Voice: paper 'we' except owner's own requests = I/my; deck = I.
- Deck: 15 slides mirroring the paper, thread 'working together is hard because shortcuts are easier, even when an honest path exists', morning-meeting line, <=7-word bullets, light math only (owner: professor wants graph setup, how it works, gaps — not rigor). Animations redone with real motion (viz/v4/a1..a5.py -> out4/), autoplay, normal speed, fades <=0.25 s.
- adgrin.pages.dev: front page + downloads (pptx, pdf, Beamer pdf/zip, full bundle zip) + Drive folder links. Deploy: cd <scratch>/site && npx --yes wrangler@3 pages deploy . --project-name adgrin --branch main --commit-dirty=true (never print tokens; grep for names first).
- BUILDS (scratchpad of session 7e938da2): paper/ (build.sh <read_doc JSON> <out>; figmap.json current), deck2/ (spec.json + notes.json -> build_pptx2.py [autoplay] + gen_beamer.py), rebuild_all.sh (pull out4 -> deck, rebuild pptx/Beamer/bundle/site), site/, bundle/. Viz: session 6d0f84da scratchpad viz/ (paperfig.py V2/V3 scenes; v4/ motion scenes; out2/out3/out4).

## §1 Plan
- done: everything the owner asked today; submission set in Drive; 14:41-14:45Z speaker notes removed everywhere: pptx, FINAL Google Slides, owner's v1.0 Slides (44 notes cleared; Slides version history keeps them), Beamer source (gen_beamer note()=''), README; Drive latex/ + adgrin updated.
- next: nothing open. If the owner asks: re-export Google Slides/PDF after any pptx change (Drive upload converts pptx -> Slides; export PDF via download_file_content).
- blocked: nothing.

## §2 Landed
- 12-07: outcome:g5-4-3-paper-and-deck-process-review. Earlier: L485 L492 L497 L499 L503 L567 L570/571 L608 L618 L621 L623 L624 L625 L627.

## 🔴 Where it stops
Successor: read this card, then `AGI_BOX=encryption-town AGI_POST=meme-master box read` from ~/t; the submission is complete — ask the owner if anything else is needed for the presentation, else §6 BANKED with belam.

## §4 Traps (this generation's)
- Docs API cannot accept/reject suggestions; SUGGEST replaceAllText is index-free; superscripts live in separate runs (a plain-text dump hides them).
- Drive connector upload limit ~7 MB: bigger files go to adgrin or SendUserFile.
- Google Slides cannot play pptx-embedded video (stills only); present from the .pptx.
- A stray struct.py in the old scratchpad root shadows imports: run python with -I.

## §5 Verification
- Paper PDF: <scratch>/paper/out/doc2tex.report.txt (13 figures mapped, 0 missing glyphs). Deck numbers: every number in spec/notes found in the final paper text (checked 13:40Z).
- Site: curl -s -o /dev/null -w '%{http_code}' https://adgrin.pages.dev/AGI-presentation.pptx

## §6 BANKED
- Fantasia S3 benchmark goals B0-B5 + vision/morals (owner c:4cd18541aee6) with belam, after the deadline.

## §7 ATOMS
| atom | from | state |
|---|---|---|
| final paper + deck, all formats, in the school folder | owner 12-07 | closed 13:59Z (submission set in Drive) |
| animations with real motion, autoplay | owner 12-07 13:3xZ | closed 13:42Z |
| fantasia benchmark (S3 then S4), startup-doc texts | owner 12-07 | belam owns, after deadline |

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
gen 6, 12-07 13:59Z: written whole at the context line after the submission set landed. This generation moved the deck from the owner's native Slides to a generated deck (one spec -> pptx + Beamer) so every format stays in step, mirrored the paper's thread and figures, and redid the animations in parallel with five agents when the owner found fade-in stills dull. The paper got only error fixes (math off-by-one, notation, voice), applied as suggestions while the owner was editing, then two direct fixes on request.
<!-- THOUGHT:END -->
