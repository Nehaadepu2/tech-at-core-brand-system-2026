---
title: "Core Flow Hero (Pattern 1)"
type: brand-element
element_id: PAT-01
category: patterns
status: "approved; interim file"
vig_source: 'VIG p.12'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-flow-hero, core-flow]
open_questions: [N-17, N-19]
---

# Core Flow Hero (Pattern 1)

> **Element ID:** `PAT-01` · **Status:** approved; interim file · **VIG source:** VIG p.12 · **Open questions:** N-17, N-19 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Core Flow Hero** is the full fingerprint at full strength. The VIG: "For high impact brand moments: covers, title slides and key visual sections. 100% opacity, one per layout." 

## 2. Purpose

Create the single strongest brand moment of a layout.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Form | A complete fingerprint: about 25 concentric, broken stadium-shaped ridges around a small hooked core | `[Measured]` |
| Proportion | Taller than wide (outer ridges about 1.15 : 1 height to width) | `[Measured]` |
| VIG placement | Core in the upper right; ridges cropped by the top, right and bottom edges; about 55% of the frame width | `[Measured]` |
| Colour in VIG | Forest Green lines on Pure White | `[VIG]` frame |

Line weight, ends and gap rhythm: shared (`pattern-system.md` section 3).

**Opacity:** 100% `[VIG]`. **Count:** one per layout `[VIG]`.

## 4. Approved variations

One artwork. Crops vary (core visible near an edge, or only outer ridges). Colourways per section 7.

## 5. Usage rules

Shared rules apply (`pattern-system.md` section 5). Specific:

1. One per layout `[VIG]`; at most one Hero slide per deck besides the cover `[Repo]`.
2. Keep the core inside the frame (the recognisable centre); crop outer ridges.
3. Text in the clear half of the layout only.

## 6. Placement and composition

- Position the core in the right or lower-right third; bleed off 2-3 edges.
- Covers: Hero right, title left (`layout-patterns.md` S-01, S-11).
- Leave the left 45% clear for text.

## 7. Colour and background rules

| Background | Line colour | Opacity | Source |
|------------|-------------|---------|--------|
| Pure White | Forest Green | 100% (Hero, supporting) or 10-15% (Ambient) | `[VIG]` / `[Measured]` |
| Soft Mint | Forest Green | 10-15% | `[Measured]` (dividers) |
| Pine Green | Soft Mint | 30% | `[Measured]` (tagline page, business card, diary) |
| Forest Green | Mint Green | 30% | `[Measured]` (letterhead) |
| Charcoal | grey lines, value not stated | n/a | N-19: use Soft Mint at 30% `[Repo]` until confirmed |

Never: multi-colour lines, Mint Green lines on white, Charcoal or black lines (graphic elements excepted), gradients along lines.

## 8. Sizing and proportions

Scale so the Hero spans 45-70% of the frame width; the line weight stays at or above 1 px / 0.25 pt.

## 9. Do's

- Use as the cover moment, bleeding off the right edge.
- Use on Pine Green as Soft Mint lines at 30% for document covers.

## 10. Don'ts

- Two Hero patterns on one surface.
- Text over the ridges.
- Showing the whole fingerprint floating in the middle with margins all round.
- Rotating it or tinting it multi-colour.

## 11. Correct usage examples

- Deck cover: white page, Hero bleeding off the top, right and bottom, two-tone title left.
- Closing slide: Forest Green, Hero lines at low opacity behind a centred tagline (VIG closing).

## 12. Incorrect usage examples

- Hero behind a paragraph of body text at 100%.
- Hero plus Core Arches on the same slide.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Deck cover / S-11 | Forest Green on white, or Soft Mint 30% on Pine Green |
| Website hero | One per page; right side, desktop only; mobile switches to Ambient |
| Document cover | Soft Mint 30% on Pine Green |
| Closing | Behind centred tagline at low opacity (Ambient rules then apply) |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- File: `brand/patterns/interim/core-flow-hero.svg` (extracted unchanged from the VIG; not a master, N-17)
- Reference: `brand/foundation/reference/vig-19-pattern-core-flow-hero.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
