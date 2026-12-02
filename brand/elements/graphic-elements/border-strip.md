---
title: "Border Strip (graphic element)"
type: brand-element
element_id: GE-10
category: graphic-elements
status: "approved; interim file"
vig_source: 'VIG p.15'
last_updated: 2026-12-02
owner: Jay
tags: [graphic-elements, border-strip, lines]
open_questions: [N-18]
---

# Border Strip (graphic element)

> **Element ID:** `GE-10` · **Status:** approved; interim file · **VIG source:** VIG p.15 · **Open questions:** N-18 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Border Strip** is a graphic element in the **Lines** category `[VIG]`. A repeating row of small nested arches.

## 2. Purpose

Decorative band along the top or bottom edge of a page, ticket, badge lanyard or packaging.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Category | Lines | `[VIG]` |
| Construction | A repeating row of small nested arches. | `[Measured]` |
| Line | Monoline, rounded ends, Core Flow line family | `[VIG]` |
| VIG rendering | Black lines on white (presentation) | `[Measured]` |

## 5. Usage rules

Shared rules: `graphic-elements-system.md` section 5 (one or two per layout, one colour, uniform scale, never redraw).

## 6. Placement and composition

Along an edge, aligned to the margin, repeated whole arches only.

## 7. Colour and background rules

One colour: Charcoal, Pine Green or Forest Green on light surfaces; Soft Mint, Mint Green or Pure White on Pine Green, Forest Green or Charcoal `[Repo]` (N-18).

## 8. Sizing and proportions

Arch height 12-24 px on screen; 3-6 mm in print; repeat to fill the edge. `[Repo]`

## 9. Do's

- Bottom edge of an event ticket or ID card back.

## 10. Don'ts

- Do not cut an arch in half at the ends; adjust the count.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new graphic element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Count graphic elements per layout; stop at two.
7. Use the SVG file; recolour all paths together to one approved colour.

## 15. Asset references

- File: `brand/graphic-elements/interim/ge-border-strip.svg` (extracted unchanged from the VIG; not a master)
- Reference: `brand/foundation/reference/vig-22-graphic-elements.png`

## 16. Related documentation

- `brand/elements/graphic-elements/graphic-elements-system.md` (shared rules)
- `brand/elements/patterns/pattern-system.md` (the Core Flow line family)
- `brand/graphic-elements/README.md` (files)
- `brand/tokens/patterns.json`
