---
title: "Logo and tagline lockup"
type: brand-element
element_id: LOGO-03
category: logo
status: "approved design; interim files"
vig_source: 'VIG p.4 "Horizontal logotype with tagline"'
last_updated: 2026-12-02
owner: Jay
tags: [logo, tagline, lockup]
open_questions: [N-02, N-27]
---

# Logo and tagline lockup

> **Element ID:** `LOGO-03` · **Status:** approved design; interim files · **VIG source:** VIG p.4 "Horizontal logotype with tagline" · **Open questions:** N-02, N-27 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The horizontal logotype with the tagline `TECH THAT FEELS HUMAN` set under the wordmark in tracked capitals. It is the only approved logo-and-tagline combination.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Structure | Mark left; wordmark right; tagline under the wordmark, left-aligned with it | `[VIG]` |
| Tagline | `TECH THAT FEELS HUMAN`, uppercase, wide tracking, no full stop | `[VIG]` |
| Tagline width | about the width of the wordmark (96%) | `[Measured]` |
| Tagline cap height | about 28% of the wordmark height | `[Measured]` |
| Aspect ratio | 4.66 : 1 (311.5 x 66.8 units) | `[Measured]` |

## 4. Approved variations

| Variation | File |
|-----------|------|
| White | `tac-logo-horizontal-tagline-white.svg` |
| White on Forest Green tile | `tac-logo-horizontal-tagline-on-forest.svg` |
| Full colour | Not supplied (N-04). Do not create one. |

## 5. Usage rules

1. Use on brand moments where the tagline adds meaning: business card front, diary cover, closing slides, event screens, document covers.
2. Not in small headers, footers, email signatures or app UI (tagline becomes unreadable).
3. Never set the tagline yourself next to the logo; use the lockup file.
4. One tagline per surface: if the lockup is present, do not repeat the tagline as text.

## 8. Sizing and proportions

- Digital minimum: **120 px wide** `[VIG]`; `[Repo]` recommend 200 px so the tagline stays legible.
- Print minimum: VIG 10 mm (N-02); `[Repo]` **40 mm** so the tagline cap height stays above about 1 mm.

## 10. Don'ts

- Do not re-set the tagline in another font, case or tracking.
- Do not place the tagline lockup on light backgrounds until a full-colour version exists.
- Do not combine it with other lines (slogans, campaign lines) in the same lockup.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Business card front | White, centred-left on Pine Green |
| Diary cover | The VIG cover separates them: tagline caps top, small horizontal logotype bottom-left |
| Closing slide | White, or use the display tagline (`brand/elements/foundation/brand-essence.md`) instead |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logo-horizontal-tagline-white.svg`, `brand/logos/interim/tac-logo-horizontal-tagline-on-forest.svg`
- Reference: `brand/foundation/reference/vig-07-logo-horizontal.png`, `vig-26-app-business-cards.jpg`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
- `brand/elements/foundation/brand-essence.md`
