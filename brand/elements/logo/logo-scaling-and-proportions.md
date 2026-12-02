---
title: "Logo scaling and proportions"
type: brand-element
element_id: LOGO-10
category: logo
status: "approved"
vig_source: 'VIG pp.3-5'
last_updated: 2026-12-02
owner: Jay
tags: [logo, scaling, proportions]
open_questions: [N-26]
---

# Logo scaling and proportions

> **Element ID:** `LOGO-10` · **Status:** approved · **VIG source:** VIG pp.3-5 · **Open questions:** N-26 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How the logo may be resized. Proportions are fixed; scaling is uniform only.

## 3. Design specifications

| Version | Aspect (w : h) | Source |
|---------|----------------|--------|
| Logomark | 0.822 : 1 | `[Measured]` |
| Logomark in the horizontal lockup | about 0.92 : 1 (shorter `t`) | `[Measured]`, N-26 |
| Horizontal logotype | 6.53 : 1 | `[Measured]` |
| Horizontal logotype with tagline | 4.66 : 1 | `[Measured]` |
| App-icon tile | 1 : 1, corner radius 6.9% of width, mark height 64% of tile | `[Measured]` |

## 5. Usage rules

1. Scale proportionally (lock aspect ratio; in CSS set width or height, not both).
2. No stretching, condensing, skewing or rotating (VIG don't 4).
3. Vector files for print and large formats; PNG only at the exported size or smaller.
4. Signage and large formats: no maximum size; check line breaks of the split `c` at viewing distance.

## 10. Don'ts

- Non-uniform scaling to fit a box; rotating to follow a diagonal; flipping.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.
8. In HTML: `<img src=... style="height:auto" width="N">`; never `object-fit: fill`.

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
