---
title: "Letterheads"
type: brand-element
element_id: APP-12
category: applications
status: "approved design; specs [Repo]"
vig_source: 'VIG p.19 "Letterhead"'
last_updated: 2026-12-02
owner: Jay
tags: [application, letterheads]
open_questions: [N-23, N-28]
---

# Letterheads

> **Element ID:** `APP-12` · **Status:** approved design; specs [Repo] · **VIG source:** VIG p.19 "Letterhead" · **Open questions:** N-23, N-28 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG shows one letterhead: a Forest Green header band with the white horizontal logotype and arches, a white letter body, signature and a three-part footer.

## 3. Design specifications

**What the VIG shows `[Measured]`** (`reference/vig-28-app-letterhead.png`):

| Zone | Content |
|------|---------|
| Header band | Forest Green, about 12% of page height; white horizontal logotype left; Core Arches / fingerprint lines in Mint Green at 30% on the right |
| Body | Date ("10 July 2026"); salutation in Geist Bold ("Dear Jay Jagirapu,"); paragraphs in Manrope Regular, Charcoal, left-aligned; "Warm regards,"; handwritten signature in Forest Green; name/title in Geist Bold Forest Green |
| Watermark | Faint ghost letterform behind the body (N-28: do not use until confirmed) |
| Footer | Graphite Grey rule; website, email, city spread across the width |

**Production `[Repo]`:** A4, margins and type per `layout-patterns.md` 3.2; Word template for typed letters.

## 5. Usage rules

1. First page only carries the header band; continuation pages use the logomark top-left.
2. Footer data from `brand/data/company.json`.
3. Letter copy follows `voice-and-tone.md`.

## 6. Placement and composition

See layout-patterns 3.2.

## 7. Colour and background rules

Forest Green band with white logo (white on Forest Green is fine: logo is a graphic, 3:1).

## 8. Sizing and proportions

Logo 40-50 mm wide in the band.

## 10. Don'ts

- Body text in Forest Green; pattern behind the letter text; the ghost watermark before N-28.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-28-app-letterhead.png`
- Logo: `brand/logos/interim/tac-logo-horizontal-white.svg`
- Pattern: `brand/patterns/interim/core-arches.svg`

## 16. Related documentation

- `brand/foundation/layout-patterns.md` 3.2
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
