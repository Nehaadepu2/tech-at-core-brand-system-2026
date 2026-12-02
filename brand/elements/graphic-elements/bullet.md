---
title: "Bullet (graphic element)"
type: brand-element
element_id: GE-04
category: graphic-elements
status: "approved; interim file"
vig_source: 'VIG p.15'
last_updated: 2026-12-02
owner: Jay
tags: [graphic-elements, bullet, marks]
open_questions: [N-18]
---

# Bullet (graphic element)

> **Element ID:** `GE-04` · **Status:** approved; interim file · **VIG source:** VIG p.15 · **Open questions:** N-18 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Bullet** is a graphic element in the **Marks** category `[VIG]`. A tiny three-ridge fingerprint used as a list marker.

## 2. Purpose

Bullets in brand lists (feature lists, values, agenda points) where a plain dot feels generic.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Category | Marks | `[VIG]` |
| Construction | A tiny three-ridge fingerprint used as a list marker. | `[Measured]` |
| Line | Monoline, rounded ends, Core Flow line family | `[VIG]` |
| VIG rendering | Black lines on white (presentation) | `[Measured]` |

## 5. Usage rules

Shared rules: `graphic-elements-system.md` section 5 (one or two per layout, one colour, uniform scale, never redraw).

## 6. Placement and composition

Vertically centred on the first line of each item; indent the text by 1.5x the bullet width.

## 7. Colour and background rules

One colour: Charcoal, Pine Green or Forest Green on light surfaces; Soft Mint, Mint Green or Pure White on Pine Green, Forest Green or Charcoal `[Repo]` (N-18).

## 8. Sizing and proportions

Cap height of the list text (about 0.7 em); 12-20 px on screen, 2.5-4 mm in print. `[Repo]`

## 9. Do's

- Feature lists on landing pages and slides.

## 10. Don'ts

- Do not use in dense documents or legal text (plain bullets).
- Do not mix with other bullet styles in one list.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new graphic element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Count graphic elements per layout; stop at two.
7. Use the SVG file; recolour all paths together to one approved colour.

## 15. Asset references

- File: `brand/graphic-elements/interim/ge-bullet.svg` (extracted unchanged from the VIG; not a master)
- Reference: `brand/foundation/reference/vig-22-graphic-elements.png`

## 16. Related documentation

- `brand/elements/graphic-elements/graphic-elements-system.md` (shared rules)
- `brand/elements/patterns/pattern-system.md` (the Core Flow line family)
- `brand/graphic-elements/README.md` (files)
- `brand/tokens/patterns.json`
