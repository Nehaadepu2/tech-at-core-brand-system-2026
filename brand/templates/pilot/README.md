---
title: D-02 pilot (deck tool comparison)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, templates, pilot, d-02, powerpoint, html]
---

# D-02 Pilot: Which Tool for Decks?

**Question:** should decks be built as PowerPoint files (from a master) or generated as HTML and exported to PDF? Documents are already decided (Word, Microsoft 365). Everything AI-generated that nobody edits afterwards is HTML. Canva is optional.

**Everything here is pilot material: placeholder content, not for buyers.**

> **2026-12-02:** the generators now use the 2026-12 identity (Charcoal cover with two-tone title, Forest Green closing, interim logos and Core Flow patterns inlined from the official files). Only the JSON inputs are kept here; re-render outputs with the commands in `brand/templates/README.md`. The 2026-11 outputs listed below are archived in `brand/_archive/2026-11-previous-identity/templates/pilot/`. The "Verified" notes below describe the 2026-11 run.

## What was built

| Output | File | Built by |
|--------|------|----------|
| First meeting deck, HTML version | `out-html/first-meeting-deck.pdf` (and `.html`) | `brand/templates/html/deck/render_deck.py` |
| First meeting deck, PowerPoint version | `out-pptx/first-meeting-deck.pptx` | `brand/templates/pptx/build_deck_pptx.py` |
| LinkedIn carousel, HTML | `out-html/linkedin-carousel.pdf` (and `.html`) | `brand/templates/html/linkedin/render_carousel.py` |

Both decks are generated from the **same content file** (`first-meeting-deck.json`), with the same 8 slides on the same templates (S-01 cover, S-05 statement, S-04 with DG-7 diagram, S-07 pillars, S-08 case study, S-09 process, S-05 next step, S-12 closing). Content comes from `context.md`, `playbooks/event-attendance.md` and the one-pager template's 6-week plan; everything that needs `proof/` or `brand/boilerplates.md` is a visible `{placeholder}`.

### Verified

- **HTML deck (2026-11 run):** rendered and checked visually, all 8 slides; fonts embedded in the PDF (Geist Black, Bold, SemiBold; Manrope).
- **Carousel:** rendered and checked visually, 8 pages at 1080 x 1350; counters, one call to action, dark pages only at cover, page 5 and closing.
- **PowerPoint (2026-11 run):** checked structurally (8 slides at 13.333 x 7.5 in, no shape outside the slide except the intentionally cropped ghost `t`, only brand fonts, brand theme colours and theme fonts set, source in speaker notes). **Not yet checked visually**: open it with the fonts installed (below).

## Before you compare

Install the brand fonts so PowerPoint shows the real design: open `brand/typography/files/static/`, double-click each `.ttf`, click Install. Without them PowerPoint substitutes another font and the comparison is unfair.

## Scorecard

Score each 1 (poor) to 5 (great). Ask one salesperson to do the editing tasks.

| Criterion | What to try | HTML | PowerPoint |
|-----------|-------------|------|------------|
| Brand fidelity | Do both look like the VIG? Spacing, type, colour | | |
| Edit a slide | Change the next-step sentence and a pillar title | | |
| Tailor for an account | Swap "Example GmbH" for a real account and reorder two slides | | |
| Present live | Present slides 1-4 on a shared screen | | |
| Send after the meeting | Produce a PDF under 10 MB for email | | |
| Buyer forwarding | Could a champion reuse a slide in their own internal deck? | | |
| AI generation | Regenerate the deck from changed JSON; how much manual fixing after? | | |
| Drift risk | After 3 people edit it, will it still be on brand? | | |

## How each option behaves (what we already know)

| | HTML (generated PDF) | PowerPoint (generated from templates) |
|-|----------------------|---------------------------------------|
| Brand fidelity | Exact, every time | Exact when generated; drifts as people edit |
| Who can edit | Only by changing the content file and regenerating | Anyone, directly in PowerPoint |
| Buyer reuse | PDF only | Slides can be copied into the buyer's decks |
| Fonts | Embedded in the PDF automatically | Must be installed or embedded on save |
| Live presenting | PDF in full screen, or browser | Native presenter view, notes, builds |
| Version control | Content and templates are text in git | Binary file; only the generator and content are in git |
| AI fit | Excellent | Good (generator places shapes; not yet using true master layouts) |

## Likely outcome to test against

A split, if the scorecard agrees: **PowerPoint for decks that sales presents and tailors** (A-D01, A-D03), generated from the content file so every deck starts on brand; **HTML for deck PDFs and anything nobody edits** (carousels, one-pagers, case studies). Record the final decision as D-02 in `brand/design-system-plan.md` section 14 and update the template register.

## Known pilot limitations

- (2026-11 run) Logo and patterns were dashed placeholders (E-01, E-04). The ghost `t` uses the Geist Black glyph as a stand-in for the logomark letterform.
- The PowerPoint generator draws shapes on a blank layout; a production master (T3.1) would also ship as a `.potx` with named slide layouts so people can add on-brand slides by hand.
- Only the templates used by this deck are implemented (S-01, S-04, S-05, S-07, S-08, S-09, S-12).

## Re-run

```bash
python3 brand/templates/html/build_tokens.py --check
python3 brand/templates/html/deck/render_deck.py brand/templates/pilot/first-meeting-deck.json brand/templates/pilot/out-html
python3 brand/templates/pptx/build_deck_pptx.py brand/templates/pilot/first-meeting-deck.json brand/templates/pilot/out-pptx
python3 brand/templates/html/linkedin/render_carousel.py brand/templates/pilot/linkedin-carousel.json brand/templates/pilot/out-html
```
