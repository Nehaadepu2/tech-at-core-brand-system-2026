---
title: "Logo clearspace"
type: brand-element
element_id: LOGO-08
category: logo
status: "approved (basis for logomark pending)"
vig_source: 'VIG pp.3-4'
last_updated: 2026-12-02
owner: Jay
tags: [logo, clearspace]
open_questions: [N-03]
---

# Logo clearspace

> **Element ID:** `LOGO-08` · **Status:** approved (basis for logomark pending) · **VIG source:** VIG pp.3-4 · **Open questions:** N-03 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Clearspace is the empty margin around the logo that "no text, graphics, or other visual elements should enter" `[VIG]`.

## 3. Design specifications

| Version | Clearspace on all sides `[VIG]` | Worked example |
|---------|---------------------------|----------------|
| Primary logomark | **1/3 of the logo's width** | Mark 48 px wide: 16 px |
| Horizontal logotype (with or without tagline) | **1/2 of the logomark height (X)** | Lockup 180 px wide: X = 27.6 px, clearspace 13.8 px (round up to 14 px) |

`[Repo]` For the logomark, "logo's width" is read as the width of the mark itself, not of an app-icon tile (N-03). Inside an app-icon tile the tile padding replaces clearspace.

## 5. Usage rules

1. Clearspace is a minimum; more is better.
2. Patterns, graphic elements, photo edges, other logos and text all stay out.
3. The page edge or trim may not cut into the clearspace (keep the logo at least clearspace + safe zone from the trim).
4. Round clearspace up to the nearest spacing token on screen (8 px grid).

## 9. Do's

- Logo on a Forest Green header band with at least 1/2 X above and below.

## 10. Don'ts

- Pattern lines running behind the logo; a headline starting 4 px from the wordmark; the logo touching the page edge.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.
8. Compute clearspace from the rendered size and keep that rectangle empty; report the value used.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-06-logo-primary-logomark.png`, `vig-07-logo-horizontal.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
