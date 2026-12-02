---
title: "AI task: Presentation / deck task"
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# AI Task: Presentation / deck task

Prerequisite: `AI_BRAND_INSTRUCTIONS.md` steps 1-3 done.

1. Read `brand/elements/applications/presentations.md`, `pitch-decks.md` (sales decks), `brand/artifacts/decks.md` (word budgets, slide order) and `brand/foundation/layout-patterns.md` section 2.
2. Choose templates per slide (S-01 to S-14). Implemented in the generators: S-01, S-04, S-05, S-07, S-08, S-09, S-12. For others, build in HTML with `deck.css` conventions.
3. Write the content JSON (shape: `brand/templates/pilot/first-meeting-deck.json`). Use `*word*` in the S-01 title for the two-tone accent.
4. Render: `python3 brand/templates/html/deck/render_deck.py <json> <out>` and/or `python3 brand/templates/pptx/build_deck_pptx.py <json> <out>`.
5. Check: 20 px minimum text; one idea per slide; about 40 words body max; footer on every slide; max two dark slides in a row.
6. Report with the compliance report.
