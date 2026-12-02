---
title: "Logo on light backgrounds"
type: brand-element
element_id: LOGO-05
category: logo
status: "approved"
vig_source: 'VIG pp.3-4'
last_updated: 2026-12-02
owner: Jay
tags: [logo, background, light]
open_questions: []
---

# Logo on light backgrounds

> **Element ID:** `LOGO-05` · **Status:** approved · **VIG source:** VIG pp.3-4

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Which logo to use, and how, on the light colours of the palette.

## 3. Design specifications

| Background | Logo | Contrast note |
|------------|------|---------------|
| Pure White `#FFFFFF` | Full colour | Pine Green 10.19:1, Forest Green 3.96:1 (graphic element, passes 3:1 for non-text) |
| Soft Mint `#E9FFEF` | Full colour | 9.71 / 3.78 |
| Warm Off-White `#F4F1EE` | Full colour | 9.06 / 3.52 |
| Light photography | Full colour only on calm, light, low-detail areas; otherwise use a solid panel | check 3:1 for every part |

## 5. Usage rules

1. Full-colour versions only.
2. On light images, the area behind the logo plus clearspace must be calm (no foliage detail, edges or text).
3. Mint Green is not a light background for logos (the `c` and wordmark disappear at 2.49:1).

## 10. Don'ts

- White logo on white or Soft Mint; full-colour logo on Mint Green; logo over busy light foliage.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logomark-color.svg`, `brand/logos/interim/tac-logo-horizontal-color.svg`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
