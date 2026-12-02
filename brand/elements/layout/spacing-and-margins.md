---
title: "Spacing, margins and padding"
type: brand-element
element_id: LAY-02
category: layout
status: "scale [Repo]; frame [Measured]"
vig_source: 'VIG page anatomy'
last_updated: 2026-12-02
owner: Jay
tags: [layout, spacing, margins, padding]
open_questions: []
---

# Spacing, margins and padding

> **Element ID:** `LAY-02` · **Status:** scale [Repo]; frame [Measured] · **VIG source:** VIG page anatomy

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Spacing tokens and how to use them for margins, padding and gaps.

## 3. Design specifications

**Spacing scale `[Repo]`** (base 8): 4, 8, 16, 24, 32, 48, 64, 96, 128 px (`space.1`-`space.9`).

**Print scale `[Repo]`** (base 2 mm): 2, 4, 6, 8, 12, 16 mm; bleed 3 mm; safe 5 mm (small) / 12 mm (A4).

**Padding `[Repo]`:** card 40 px (slide) / 24 px (web) / 5 mm (print); stat tile 32 px; pill 12 x 28 px (slide) / 8 x 20 px (web); table cell 12 x 16 px.

**Rhythm `[Measured]`** (slide): eyebrow to title 64 px (top to top), title to body 40 px, paragraph to paragraph one line (36 px), subhead to body 16 px.

## 5. Usage rules

1. Use only scale values; no 13 px or 37 px.
2. Related items closer than unrelated items (proximity): 8-16 px inside a group, 32-64 px between groups.
3. White space is part of the design; do not fill empty space with extra elements.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new grid, margin or spacing value; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Snap every position and size to the grid and spacing tokens; report the template ID used.

## 16. Related documentation

- `brand/foundation/layout-patterns.md` (templates per format)
- `brand/foundation/design-tokens.md` sections 5 and 9
- `brand/tokens/layout.json`, `brand/tokens/spacing.json`
