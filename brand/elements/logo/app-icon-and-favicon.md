---
title: "App icon, favicon and avatar"
type: brand-element
element_id: LOGO-13
category: logo
status: "approved use; files interim"
vig_source: 'VIG p.3 (tiles), p.18 (social)'
last_updated: 2026-12-02
owner: Jay
tags: [logo, app-icon, favicon, avatar]
open_questions: [N-04]
---

# App icon, favicon and avatar

> **Element ID:** `LOGO-13` · **Status:** approved use; files interim · **VIG source:** VIG p.3 (tiles), p.18 (social) · **Open questions:** N-04 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The logomark on a rounded square tile, for app icons, favicons and social profile pictures. The VIG lists these uses for the primary logomark and shows the mark on white and Forest Green tiles.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Tile | Square, corner radius 6.9% of width (22 px on 320 px) | `[Measured]` |
| Mark size in tile | 64% of tile height, centred (side padding 23%, top/bottom 18%) | `[Measured]` |
| Forest Green tile | White mark | `[VIG]` |
| White tile | Full-colour mark | `[VIG]` |

## 5. Usage rules

1. Default app icon and avatar: **Forest Green tile, white mark** (strongest recognition in feeds and docks).
2. Platform masks (circle avatars, iOS squircle) apply to the full tile; the mark stays centred. For circular avatars use the mark at 60% of the diameter `[Repo]`.
3. Favicon: 32 px and 16 px PNG / ICO from the Forest Green tile.

## 8. Sizing and proportions

- Sizes provided: 1024, 512, 180 (Apple touch), 32, 16 px and `favicon.ico` (16/32/48).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logomark-tile-forest.svg`, `brand/logos/interim/tac-logomark-tile-white.svg`
- `brand/logos/interim/png/tac-app-icon-forest-1024.png` ... `-16.png`, `brand/logos/interim/png/favicon.ico`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
- `brand/elements/applications/social-media.md`
