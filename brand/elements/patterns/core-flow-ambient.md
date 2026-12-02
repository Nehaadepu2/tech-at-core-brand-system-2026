---
title: "Core Flow Ambient (Pattern 2)"
type: brand-element
element_id: PAT-02
category: patterns
status: "approved; interim file"
vig_source: 'VIG p.13'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-flow-ambient, core-flow]
open_questions: [N-17]
---

# Core Flow Ambient (Pattern 2)

> **Element ID:** `PAT-02` · **Status:** approved; interim file · **VIG source:** VIG p.13 · **Open questions:** N-17 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Core Flow Ambient** is the same fingerprint artwork used quietly as a background. The VIG: "A subtle background for slides, documents and web pages at 10 to 15% opacity. Never behind body text if it reduces contrast." 

## 2. Purpose

Give light surfaces texture and recognition without competing with content.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Form | Same artwork as Core Flow Hero | `[Measured]` |
| Opacity | 10-15% | `[VIG]` |
| VIG placement | Right two-thirds of the frame, bleeding off top, right and bottom; also behind divider pages (brand model, colour, iconography, imagery, contents) | `[Measured]` |

Line weight, ends and gap rhythm: shared (`pattern-system.md` section 3).

**Opacity:** 10-15% `[VIG]`; default 12% `[Repo]`.

## 4. Approved variations

One artwork at 10-15%. `[Repo]` use 12% as the default (`--tac-opacity-pattern-ambient`).

## 5. Usage rules

Shared rules apply (`pattern-system.md` section 5). Specific:

1. Never behind body text if it reduces contrast `[VIG]`: check the darkest line pixel against the text colour.
2. Allowed on surfaces without a Hero; one Ambient per surface.
3. Not behind diagrams, tables or data `[Repo]`.

## 6. Placement and composition

- Behind headline areas and empty zones of dividers, covers, web sections.
- Large scale: the ridges should read as texture (core about 1/3 of the frame height).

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

Scale large: the full fingerprint 70-120% of the frame height.

## 9. Do's

- Soft Mint divider with Ambient behind the right two-thirds and a two-tone display title.
- Web section background at 12% behind a headline.

## 10. Don'ts

- Above 15% or below 10% opacity.
- Behind 14-16 px body text where it reduces contrast.
- Combined with a Hero on the same surface.

## 11. Correct usage examples

- VIG dividers: Soft Mint page, Ambient lines, display title, section number.

## 12. Incorrect usage examples

- Ambient at 40% behind a table.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Slides | Light dividers (S-03), agenda (S-02) |
| Documents | Cover back, section openers; not on text pages |
| Web | Section backgrounds, hero on mobile |
| Email | Header image only (baked into the image) |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- File: `brand/patterns/interim/core-flow-ambient.svg` (extracted unchanged from the VIG; not a master, N-17)
- Reference: `brand/foundation/reference/vig-20-pattern-core-flow-ambient.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
