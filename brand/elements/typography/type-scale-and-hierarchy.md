---
title: "Type scale and hierarchy (display, headings, subheadings, body)"
type: brand-element
element_id: TYP-03
category: typography
status: "approved (VIG hierarchy)"
vig_source: 'VIG p.10 "Typography hierarchy"'
last_updated: 2026-12-02
owner: Jay
tags: [typography, hierarchy, scale, headings, body]
open_questions: [N-12, N-13]
---

# Type scale and hierarchy (display, headings, subheadings, body)

> **Element ID:** `TYP-03` · **Status:** approved (VIG hierarchy) · **VIG source:** VIG p.10 "Typography hierarchy" · **Open questions:** N-12, N-13 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG's typography hierarchy: nine levels from Display to Body Small. It is the master scale for web, UI and the 1920 x 1080 slide canvas.

## 3. Design specifications

| Level | Use | Typeface | Size / line height | Weight | Letter spacing |
|-------|-----|----------|--------------------|--------|----------------|
| Display / Hero | Hero headlines, covers | Geist | 120 / 120 px | ExtraBold 800 | -2% `[Measured]` |
| H1, Page title | Page titles | Geist | 72 / 72 px | ExtraBold 800 | -1% `[Repo]` |
| H2, Section title | Section titles; VIG content-page titles | Geist | 54 / 54 px | Bold 700 | 0 |
| H3, Subsection | Subsections | Geist | 32 / 32 px | Bold 700 | 0 |
| H4, Component title | Component titles; subheadings | Geist | 24 / 24 px | Bold 700 | 0 |
| H5, Card heading | Card headings | Geist | 20 / 20 px | Bold 700 | 0 |
| Body Large | Lead paragraphs | Manrope | 20 / 27 px | Regular 400 | 0 |
| Body Regular | Body | Manrope | 16 / 24 px | Regular 400 | 0 |
| Body Small | Secondary body | Manrope | 14 / 21 px | Regular 400 | 0 |

Letter spacing is not specified by the VIG (N-13).

**Subheadings:** H4 (24 px Geist Bold) is the subheading level. On VIG slides the subheadings ("Clearspace", "Smallest size use") are 24 px Bold above 24 px body.

## 5. Usage rules

1. Skip no more than one level between consecutive headings (H2 then H4 is fine; Display then H5 is not).
2. Multi-line headings: line height 1.0 per VIG; `[Repo]` up to 1.1 when ascenders and descenders collide (N-12).
3. Body paragraphs: space after = one line height.
4. One H1 per page.

## 8. Sizing and proportions

**Responsive `[Repo]`** (VIG gives desktop values only, N-15):

| Level | Desktop | Tablet | Mobile |
|-------|---------|--------|--------|
| Display | 120 | 88 | 56 |
| H1 | 72 | 56 | 40 |
| H2 | 54 | 44 | 32 |
| H3 | 32 | 28 | 24 |
| H4 / H5 / body | unchanged | unchanged | unchanged |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-15-type-hierarchy.png`

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
