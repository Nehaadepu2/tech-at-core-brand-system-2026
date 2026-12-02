---
title: "Core Corner (supporting pattern)"
type: brand-element
element_id: PAT-05
category: patterns
status: "approved; interim file"
vig_source: 'VIG p.14'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-corner, core-flow]
open_questions: [N-17, N-20]
---

# Core Corner (supporting pattern)

> **Element ID:** `PAT-05` · **Status:** approved; interim file · **VIG source:** VIG p.14 · **Open questions:** N-17, N-20 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Core Corner** is "a quarter fingerprint anchored in a corner" `[VIG]`. It frames content from the corner of a slide, card or product shot.

## 2. Purpose

"For framing slides, cards and product moments." `[VIG]`

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Form | Fingerprint ridges cropped to a quadrant and anchored at a corner; the VIG panel shows two mirrored fingerprint halves meeting at the centre line | `[Measured]` |
| Colour in VIG | Forest Green lines on white, in a framed panel | `[Measured]` |

Line weight, ends and gap rhythm: shared (`pattern-system.md` section 3).

**Opacity:** not stated; `[Repo]` 100% on white, 30% on dark.

## 4. Approved variations

Any of the four corners (rotate in 90-degree steps / mirror `[Repo]`).

## 5. Usage rules

Shared rules apply (`pattern-system.md` section 5). Specific:

1. Anchor exactly to the corner of the frame (slide, card, image); the quarter's centre sits on the corner.
2. Content sits diagonally opposite.

## 6. Placement and composition

- One corner per frame; on cards, the corner furthest from the text.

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

Quarter radius 20-35% of the frame's shorter side.

## 9. Do's

- Product card with Core Corner top-right and the product shot bottom-left.
- ID card top band with Core Corner at 30%.

## 10. Don'ts

- Two corners on one frame.
- Corner pattern not touching the corner.

## 11. Correct usage examples

- Slide frame with Core Corner bottom-right behind empty space.

## 12. Incorrect usage examples

- Core Corner centred on a card.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Slides | Feature and product slides |
| Cards (web, deck) | Corner of the card |
| ID cards, badges | Top band |
| Product shots | Framing the image corner |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- File: `brand/patterns/interim/core-corner.svg` (extracted unchanged from the VIG; not a master, N-17)
- Reference: `brand/foundation/reference/vig-21-patterns-supporting.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
