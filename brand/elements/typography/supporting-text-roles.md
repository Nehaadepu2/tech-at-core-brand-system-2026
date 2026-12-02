---
title: "Supporting text roles (captions, buttons, labels, eyebrows)"
type: brand-element
element_id: TYP-04
category: typography
status: "needs confirmation (not in VIG hierarchy)"
vig_source: 'VIG pages (measured)'
last_updated: 2026-12-02
owner: Jay
tags: [typography, captions, buttons, labels, eyebrow]
open_questions: [N-11]
---

# Supporting text roles (captions, buttons, labels, eyebrows)

> **Element ID:** `TYP-04` · **Status:** needs confirmation (not in VIG hierarchy) · **VIG source:** VIG pages (measured) · **Open questions:** N-11 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Text roles the VIG uses on its pages but does not define in its hierarchy. Values are `[Measured]` from the VIG where it shows them, otherwise `[Repo]`. All pending N-11.

## 3. Design specifications

| Role | Font | Size / line height | Weight | Case, tracking | Colour (light / dark) | Source |
|------|------|--------------------|--------|----------------|-----------------------|--------|
| Eyebrow | Geist | 16 / 20 px | 600 | UPPER, +4% | Charcoal / Soft Mint | `[Measured]` (VIG "LOGO", "COLORS") |
| Caption | Manrope | 14 / 20 px | 400 | Sentence | Graphite Grey / Soft Mint | `[Repo]` |
| Image label | Manrope | 14 px | 500 | Sentence, "01 Natural Light" | White on a dark pill | `[Measured]` |
| Button / pill | Manrope | 16 / 20 px (web), 20-32 px (slides, social) | 500 | Sentence | per C-06 | `[Measured]` (social posts) |
| Form label | Geist | 14 / 18 px | 600 | Sentence | Charcoal | `[Repo]` |
| Table header | Geist | 16 / 20 px | 700 | Sentence | Charcoal, 2 px rule under | `[Measured]` (hierarchy table) |
| Footer | Manrope | 20 / 24 px (slide) | 400, year 600 | "t.a.c {Name}. {Year}" | Charcoal / Soft Mint | `[Measured]` |
| Page number | Manrope | 24 px (slide) | 400 | Numerals | Charcoal / Soft Mint | `[Measured]` |
| Tag in list (category) | Manrope | 12-14 px | 400 | Sentence | Graphite Grey | `[Measured]` (graphic elements page: "Marks", "Framing") |

## 5. Usage rules

1. Eyebrows: 1-3 words, never a sentence.
2. Buttons: verb first ("Register now", "Apply now"); the VIG capitalises each word ("Register Now"); `[Repo]` sentence case in UI, title case allowed on social to match the VIG.
3. Minimum sizes: 14 px on screen, 20 px on slides, 28 px on 1080 px social images, 6.5 pt in print.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.
8. Mention in your summary that supporting roles are interim (N-11).

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
