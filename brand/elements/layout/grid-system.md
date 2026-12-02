---
title: "Grid system"
type: brand-element
element_id: LAY-01
category: layout
status: "margins [Measured]; grids [Repo]"
vig_source: 'VIG page anatomy (all frames)'
last_updated: 2026-12-02
owner: Jay
tags: [layout, grid]
open_questions: [N-15]
---

# Grid system

> **Element ID:** `LAY-01` · **Status:** margins [Measured]; grids [Repo] · **VIG source:** VIG page anatomy (all frames) · **Open questions:** N-15 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The grids every format is built on. The VIG states no grid; its pages are built on a consistent frame (64 px margins on 1920 x 1080, left text column, right visual area) which the grids below formalise.

## 3. Design specifications

| Format | Columns | Margins | Gutter | Source |
|--------|---------|---------|--------|--------|
| Slide 1920 x 1080 | 12 | 64 px | 32 px | margins `[Measured]`, grid `[Repo]` |
| Web desktop (1440 reference) | 12 | 64 px; max content 1200 px | 24 px | `[Repo]` (N-15) |
| Web tablet (768-1199) | 8 | 32 px | 24 px | `[Repo]` |
| Web mobile (< 768) | 4 | 20 px | 16 px | `[Repo]` |
| Social 1080 x 1350 | 6 | 72 px | 24 px | `[Repo]` |
| A4 document / letterhead | 12 | 20 mm | 6 mm | `[Repo]` |
| A6 booklet | 4 | 6 mm (8 mm spine) | 4 mm | `[Repo]` |
| Business card 85 x 55 mm | 6 | 5 mm safe | 3 mm | `[Repo]` |

**VIG content-page anatomy `[Measured]`:** eyebrow at 64/64; H2 title top at about 145; body from about 242; text column max about 840 px; visuals from x 960 (or 880-1160); footer at 988; page number right-aligned at 1856.

## 5. Usage rules

1. Every element starts and ends on a column edge or a spacing token.
2. Text columns: 5-7 of 12 columns on slides; visuals take the rest.
3. Patterns and full-bleed images may ignore the grid; they bleed off the edge.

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
