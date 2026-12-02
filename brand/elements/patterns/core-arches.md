---
title: "Core Arches (supporting pattern)"
type: brand-element
element_id: PAT-04
category: patterns
status: "approved; interim file"
vig_source: 'VIG p.14'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-arches, core-flow]
open_questions: [N-17, N-19]
---

# Core Arches (supporting pattern)

> **Element ID:** `PAT-04` · **Status:** approved; interim file · **VIG source:** VIG p.14 · **Open questions:** N-17, N-19 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Core Arches** shows "ridges rising as arches" `[VIG]`: groups of concentric, U-shaped ridges that rise from an edge (or hang from it). It is the most-used pattern in the VIG applications.

## 2. Purpose

"For event backdrops, social posts and culture moments." `[VIG]`

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Form | Two groups of nested arches: one rising from the bottom edge, one hanging from the top edge | `[Measured]` |
| Arch shape | Tall U with straight sides and a rounded top, like the upper half of a fingerprint | `[Measured]` |
| Colour in VIG | Forest Green lines on white (pattern page); lighter green on Forest Green (hiring post, letterhead); grey on Charcoal (event post); lighter green on Pine Green (business card, diary) | `[Measured]` |

Line weight, ends and gap rhythm: shared (`pattern-system.md` section 3).

**Opacity:** `[Measured]` 30% on Forest Green and Pine Green; 100% on white.

## 4. Approved variations

Rising or hanging (90-degree rotations and mirroring allowed `[Repo]`); one group or both.

## 5. Usage rules

Shared rules apply (`pattern-system.md` section 5). Specific:

1. Arches always grow from a page edge; their open ends leave through the edge.
2. In social posts the VIG places one arch group in a corner (top-right or bottom-right).

## 6. Placement and composition

- Top-right or bottom-right corner on social posts; header-band right on the letterhead; lower-right on the business card front and diary.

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

Arches span 25-45% of the format width.

## 9. Do's

- Hiring post: Forest Green, arches top-right in Mint Green 30%.
- Event post: Charcoal, arches bottom-right.

## 10. Don'ts

- Arches floating mid-page.
- Text inside the arches.
- More than one arch group per corner.

## 11. Correct usage examples

- VIG letterhead header and social posts.

## 12. Incorrect usage examples

- Arches recoloured in Mint Green at 100% on white.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Social posts | Corner, 30% on colour fields |
| Event backdrops, booth walls | Large, bleeding from the floor edge |
| Letterhead, business card, diary | Right or lower-right at 30% |
| Culture / hiring | Default pattern |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- File: `brand/patterns/interim/core-arches.svg` (extracted unchanged from the VIG; not a master, N-17)
- Reference: `brand/foundation/reference/vig-21-patterns-supporting.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
