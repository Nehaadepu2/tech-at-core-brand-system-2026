---
title: "Core Split (supporting pattern)"
type: brand-element
element_id: PAT-03
category: patterns
status: "approved; interim file"
vig_source: 'VIG p.14'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-split, core-flow]
open_questions: [N-17, N-20]
---

# Core Split (supporting pattern)

> **Element ID:** `PAT-03` · **Status:** approved; interim file · **VIG source:** VIG p.14 · **Open questions:** N-17, N-20 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Core Split** is the fingerprint "cut and shifted" `[VIG]`. It suggests change, a new chapter, a break with the old.

## 2. Purpose

"For campaign visuals, covers and announcements." `[VIG]`

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Form | Fingerprint ridges cut along a vertical line; the parts offset from each other | `[VIG]` concept, `[Measured]` form |
| VIG crop | Ridges anchored to the left edge of the frame, offset half to the right | `[Measured]` |
| Colour in VIG | Forest Green lines (lighter rendering) on white, in a framed panel | `[Measured]` |

Line weight, ends and gap rhythm: shared (`pattern-system.md` section 3).

**Opacity:** not stated; `[Repo]` 100% on white, 30% on dark.

## 4. Approved variations

One artwork; may mirror horizontally `[Repo]`.

## 5. Usage rules

Shared rules apply (`pattern-system.md` section 5). Specific:

1. Use where the message is change or news: launches, announcements, campaign key visuals.
2. The cut line should run vertically through the composition, away from text.

## 6. Placement and composition

- Anchor the split ridges to one side edge; text on the opposite side.
- Works in landscape and portrait.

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

Scale so ridges stay at 1 px+; the split offset is part of the artwork, do not change it.

## 9. Do's

- Announcement post: Forest Green background, Core Split in Mint Green at 30% on the left, headline right.

## 10. Don'ts

- Re-cutting the fingerprint yourself at another angle or offset.
- Using it for calm, evergreen material (use Ambient).

## 11. Correct usage examples

- Campaign cover with Core Split bleeding off the left edge.

## 12. Incorrect usage examples

- Core Split combined with Core Arches on one post.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Social announcements | Left or right edge |
| Campaign landing page hero | One per page |
| Covers (campaign) | Instead of Hero |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- File: `brand/patterns/interim/core-split.svg` (extracted unchanged from the VIG; not a master, N-17)
- Reference: `brand/foundation/reference/vig-21-patterns-supporting.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
