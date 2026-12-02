---
title: "Presentations"
type: brand-element
element_id: APP-06
category: applications
status: "templates [Measured]/[Repo]"
vig_source: 'VIG itself is a 1920 x 1080 frame system'
last_updated: 2026-12-02
owner: Jay
tags: [application, presentations]
open_questions: [N-30]
---

# Presentations

> **Element ID:** `APP-06` · **Status:** templates [Measured]/[Repo] · **VIG source:** VIG itself is a 1920 x 1080 frame system · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Slide decks (A-D artifacts). The VIG is built as 1920 x 1080 frames, so its pages are the reference slide templates (S-01 to S-13 in `layout-patterns.md`).

## 3. Design specifications

| Element | Spec |
|---------|------|
| Slide size | 1920 x 1080 (PowerPoint 13.333 x 7.5 in) |
| Frame | 64 px margins; eyebrow 16 px at top 64; H2 54 px title; body 24/36; footer 20 px at 988 |
| Covers | S-01 Charcoal (or Pine Green), two-tone mega title, accent per background |
| Dividers | S-03 (Soft Mint + Ambient) and S-03d (Pine Green), section number 300 px |
| Content | S-04 text + visual on white |
| Closing | S-12 Forest Green with tagline |

## 5. Usage rules

1. Open with S-01, close with S-12; one idea per slide.
2. Max two dark slides in a row; one Hero slide per deck besides the cover.
3. Minimum text 20 px.
4. Footer `t.a.c {deck}. {year}` on every content slide.

## 6. Placement and composition

Text left, visuals right; nothing centred except the closing tagline.

## 7. Colour and background rules

Light slides default; dark punctuation.

## 8. Sizing and proportions

Logo on cover and closing only.

## 9. Do's

- Alternate light and dark dividers.

## 10. Don'ts

- Logo on every slide; bullet walls; gradients.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Generators: `brand/templates/html/deck/`, `brand/templates/pptx/build_deck_pptx.py`
- Reference frames: `brand/foundation/reference/`

## 16. Related documentation

- `brand/artifacts/decks.md`
- `brand/foundation/layout-patterns.md` section 2
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
