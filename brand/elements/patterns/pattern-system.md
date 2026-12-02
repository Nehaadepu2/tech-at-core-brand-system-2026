---
title: "Graphic pattern system (Core Flow family)"
type: brand-element
element_id: PAT-00
category: patterns
status: "approved; interim files"
vig_source: 'VIG pp.12-15'
last_updated: 2026-12-02
owner: Jay
tags: [patterns, core-flow, fingerprint, system]
open_questions: [N-17, N-19, N-20]
---

# Graphic pattern system (Core Flow family)

> **Element ID:** `PAT-00` · **Status:** approved; interim files · **VIG source:** VIG pp.12-15 · **Open questions:** N-17, N-19, N-20 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "The graphic pattern is inspired by the organic flow of a human fingerprint, symbolizing individuality, connection, and trust. Combined with smooth geometric forms, it represents the harmony between advanced technology and human centric design, reinforcing the idea of technology that feels intuitive and personal."

The family: two primary patterns (**Core Flow Hero**, **Core Flow Ambient**), three supporting patterns (**Core Split**, **Core Arches**, **Core Corner**) and twelve **graphic elements**. All share one line language.

## 2. Purpose

Carry the human idea ('tech that feels human') visually, give every layout a recognisable signature, and add variety without leaving the family.

## 3. Design specifications

**Line language `[Measured]`** (shared by every pattern and element; the VIG: "the same line weight, rounded ends and gap rhythm"):

| Property | Value |
|----------|-------|
| Line | Monoline: one colour, one weight, no fills |
| Ends | Rounded caps |
| Corners | Smooth, large-radius curves; ridges run as concentric rounded rectangles ("stadium" loops) |
| Breaks | Ridges break at irregular points, like real fingerprint ridges; the core has a small hook |
| Line weight | About 0.14% of the frame width (2.5-3 px on 1920 px); keep this ratio when scaling crops |
| Pitch | About 8x the line weight from one ridge to the next (about 24 px on 1920 px) |

**Registry:**

| Pattern | Type | Opacity `[VIG]` | Use `[VIG]` | Document |
|---------|------|-----------------|-------------|----------|
| Core Flow Hero | Primary | 100%, one per layout | Covers, title slides, key visual sections | `core-flow-hero.md` |
| Core Flow Ambient | Primary | 10-15% | Backgrounds of slides, documents, web pages | `core-flow-ambient.md` |
| Core Split | Supporting | not stated | Campaign visuals, covers, announcements | `core-split.md` |
| Core Arches | Supporting | not stated | Event backdrops, social posts, culture moments | `core-arches.md` |
| Core Corner | Supporting | not stated | Framing slides, cards, product moments | `core-corner.md` |

## 5. Usage rules

1. **Official artwork only:** crop and scale the files; never redraw or generate lookalike lines.
2. **Uniform scale only** `[Repo]`; never stretch or skew.
3. **Rotation** not specified by the VIG (N-20). `[Repo]`: Hero and Ambient stay upright; supporting patterns may rotate in 90-degree steps and mirror (the VIG shows Arches both rising and hanging).
4. **One brand pattern moment per surface**: one Hero per layout `[VIG]`; do not combine Hero with a supporting pattern on the same surface `[Repo]`; Ambient may sit behind content on surfaces without a Hero.
5. **Bleed:** patterns leave through at least one page edge; they are cropped, never shown as a complete floating object (graphic elements excepted).
6. **Text never sits on pattern lines** (Ambient at 10-15% excepted if contrast holds). Keep 24 px (screen) / 3 mm (print) between text and the nearest line.
7. **Logo clearspace stays free of lines.**
8. **Minimum line weight** `[Repo]`: 1 px on screen, 0.25 pt (0.09 mm) in print; otherwise use a larger crop.

## 7. Colour and background rules

| Background | Line colour | Opacity | Source |
|------------|-------------|---------|--------|
| Pure White | Forest Green | 100% (Hero, supporting) or 10-15% (Ambient) | `[VIG]` / `[Measured]` |
| Soft Mint | Forest Green | 10-15% | `[Measured]` (dividers) |
| Pine Green | Soft Mint | 30% | `[Measured]` (tagline page, business card, diary) |
| Forest Green | Mint Green | 30% | `[Measured]` (letterhead) |
| Charcoal | grey lines, value not stated | n/a | N-19: use Soft Mint at 30% `[Repo]` until confirmed |

Never: multi-colour lines, Mint Green lines on white, Charcoal or black lines (graphic elements excepted), gradients along lines.

## 13. Application-specific rules

| Medium | Default pattern |
|--------|-----------------|
| Deck cover, document cover | Core Flow Hero |
| Divider slides, web sections | Core Flow Ambient |
| Campaign, announcement | Core Split |
| Event, social, culture, hiring | Core Arches |
| Cards, product shots, slide frames | Core Corner |
| Business card, diary, letterhead | Arches/Hero crop at 30% on Pine Green or Forest Green |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new pattern or line motif; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Place the SVG file and crop it with the frame (`overflow: hidden`, a clipping mask or a picture crop); never redraw lines, generate "fingerprint-like" paths or trace the reference PNG.
7. Recolour only to the colourways in `pattern-system.md` section 7 by changing the fill of all paths together.

## 15. Asset references

- `brand/patterns/interim/core-flow-hero.svg`, `core-flow-ambient.svg`, `core-split.svg`, `core-arches.svg`, `core-corner.svg`
- References: `brand/foundation/reference/vig-18-patterns-divider.png` to `vig-22-graphic-elements.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 6
- `brand/elements/patterns/pattern-system.md` (shared construction and rules)
- `brand/patterns/README.md` (files)
- `brand/tokens/patterns.json`, `brand/tokens/opacity.json`
