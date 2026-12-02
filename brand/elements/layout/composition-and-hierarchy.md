---
title: "Composition, hierarchy and white space"
type: brand-element
element_id: LAY-03
category: layout
status: "[Measured] from VIG; rules [Repo]"
vig_source: 'VIG all frames'
last_updated: 2026-12-02
owner: Jay
tags: [layout, composition, hierarchy, white-space, alignment]
open_questions: []
---

# Composition, hierarchy and white space

> **Element ID:** `LAY-03` · **Status:** [Measured] from VIG; rules [Repo] · **VIG source:** VIG all frames

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How elements are arranged: hierarchy, alignment, density, white space, image/text and pattern placement. Derived from how the VIG composes its own pages.

## 3. Design specifications

**Layout principles `[Measured]` from the VIG:**

1. **Left-aligned text, right-side visuals.** Content pages put eyebrow, title and text on the left half; visuals on the right.
2. **Big contrast in scale.** Display type (120-300 px) next to small body; one dominant element per page.
3. **Generous white space.** Content pages are often less than half filled.
4. **Edge tension.** Patterns, section numbers and images bleed off edges; text stays inside margins.
5. **Split pages.** Coloured panel on one side, white on the other (tagline page, primary colours page).
6. **Calm grids of items.** Specimens, swatches and icons sit in even rows with equal gaps.

**Visual hierarchy order:** 1 display or title, 2 key visual, 3 body, 4 supporting (captions, footer).

**Content density `[Repo]`:** slides about 40 words body max; social 30 words; documents follow the artifact word budget (`brand/artifacts/`).

**Alignment:** one left edge per column; baseline-align adjacent text; numbers right-aligned in tables.

## 6. Placement and composition

**Image and text placement:** text never over a busy photo; text beside the image or on a solid band; caption pills allowed.

**Pattern placement:** patterns at the edges and corners, bleeding off; text in the calm area; one pattern moment per surface (`brand/elements/patterns/pattern-system.md`).

**Composition rules:**

- Rule of halves for slides (text half / visual half); rule of thirds for imagery.
- Section numbers bottom-right on dividers (VIG).
- Logo top-left; footer bottom; nothing important in the outer 5 mm of print.

## 9. Do's

- One idea per surface.
- Let the display headline breathe: at least one line height of space around it.

## 10. Don'ts

- Centred body text; filling every corner; two focal points; text on patterns.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new grid, margin or spacing value; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Snap every position and size to the grid and spacing tokens; report the template ID used.
7. Before presenting, describe the hierarchy (1-4) of each surface in one line.

## 16. Related documentation

- `brand/foundation/layout-patterns.md` (templates per format)
- `brand/foundation/design-tokens.md` sections 5 and 9
- `brand/tokens/layout.json`, `brand/tokens/spacing.json`
- `brand/foundation/design-rules.md` section 7 (precision)
