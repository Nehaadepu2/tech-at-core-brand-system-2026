---
title: "Responsive behaviour"
type: brand-element
element_id: LAY-04
category: layout
status: "needs confirmation (not in VIG)"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [layout, responsive, web, ui]
open_questions: [N-15]
---

# Responsive behaviour

> **Element ID:** `LAY-04` · **Status:** needs confirmation (not in VIG) · **VIG source:** not in VIG · **Open questions:** N-15 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How layouts adapt across screen sizes. The VIG shows no responsive guidance; everything here is `[Repo]` (N-15).

## 3. Design specifications

| Breakpoint | Width | Columns | Margin | Type changes |
|------------|-------|---------|--------|--------------|
| Mobile | < 768 px | 4 | 20 px | Display 56, H1 40, H2 32, H3 24 |
| Tablet | 768-1199 px | 8 | 32 px | Display 88, H1 56, H2 44, H3 28 |
| Desktop | 1200-1599 px | 12 | 64 px | VIG hierarchy |
| Wide | 1600 px+ | 12, content max 1200 px centred | auto | VIG hierarchy |

## 5. Usage rules

1. Text left half / visual right half on desktop becomes stacked (text first, visual second) on mobile.
2. Core Flow Hero is desktop-only; on mobile switch to Ambient or a supporting pattern crop.
3. Horizontal logotype in headers at 140 px+; below 360 px viewport switch to the logomark if the header is crowded.
4. Touch targets at least 44 x 44 px; body text never below 16 px on mobile.
5. Images: art-direct crops (16:9 desktop, 4:5 mobile); keep the human figure in frame.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new grid, margin or spacing value; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Snap every position and size to the grid and spacing tokens; report the template ID used.
7. Build mobile-first CSS using the breakpoints above and `tokens.css`.

## 16. Related documentation

- `brand/foundation/layout-patterns.md` (templates per format)
- `brand/foundation/design-tokens.md` sections 5 and 9
- `brand/tokens/layout.json`, `brand/tokens/spacing.json`
- `brand/elements/applications/website.md`, `ui-screens.md`
