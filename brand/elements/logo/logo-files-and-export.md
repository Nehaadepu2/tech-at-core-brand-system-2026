---
title: "Logo files and export requirements"
type: brand-element
element_id: LOGO-11
category: logo
status: "interim files (extracted from VIG)"
vig_source: 'VIG pp.3-4 (artwork extracted)'
last_updated: 2026-12-02
owner: Jay
tags: [logo, files, export, formats]
open_questions: [N-04]
---

# Logo files and export requirements

> **Element ID:** `LOGO-11` · **Status:** interim files (extracted from VIG) · **VIG source:** VIG pp.3-4 (artwork extracted) · **Open questions:** N-04 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Which logo files exist, what they are, and which format to use where. **No designer master files have been received for the 2026-12 identity (N-04).** The files here were extracted unchanged (vector paths, original colours) from the VIG PDF on 2026-12-02. They are not redrawn and not retyped, but they are not masters either: replace them when masters arrive.

## 3. Design specifications

| File | Content | Format notes |
|------|---------|--------------|
| `tac-logomark-color.svg` | Full-colour mark, transparent | Vector, from VIG p.3 |
| `tac-logomark-white.svg` | White mark, transparent | Vector, from VIG p.3 |
| `tac-logomark-tile-forest.svg` | White mark on Forest Green rounded tile | Vector |
| `tac-logomark-tile-white.svg` | Full-colour mark on white rounded tile | Vector (no outline) |
| `tac-logo-horizontal-color.svg` | Full-colour horizontal logotype | Vector, from VIG p.4 minimum-size example |
| `tac-logo-horizontal-white.svg` | White horizontal logotype | Vector |
| `tac-logo-horizontal-on-forest.svg` | White horizontal logotype on Forest Green tile | Vector |
| `tac-logo-horizontal-tagline-white.svg` | White lockup with tagline | Vector |
| `tac-logo-horizontal-tagline-on-forest.svg` | White lockup with tagline on Forest Green tile | Vector |
| `pdf/*.pdf` | PDF versions of every SVG | For print and Office |
| `png/*` | 512 px high marks, 1200 px wide lockups, app icons 16-1024 px, `favicon.ico` | For Office, email, web |

## 5. Usage rules

| Use | Format |
|-----|--------|
| Web, HTML templates, Figma | SVG |
| Print (PDF/X-4 workflows) | PDF or SVG |
| PowerPoint, Word, Google | PNG at 2x the placed size, or SVG where supported |
| Email signature | PNG at 2x (e.g. 320 px wide for a 160 px display) |
| App stores, favicon | `png/tac-app-icon-forest-*.png`, `favicon.ico` |

Naming for future masters: `tac-logo-<variant>-<colourway>.<ext>` (existing convention).

## 13. Application-specific rules

**Still needed from the designer (N-04):** master AI/SVG/PDF for every variant; full-colour tagline lockup; one-colour versions (Pine Green, Charcoal, black) for single-colour production; embroidery-ready files; CMYK and spot-colour versions (N-01).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/` (all files)
- `brand/logos/README.md`
- Extraction script: `scripts/vig_extract.py` with `scripts/vig_extract_jobs.json`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
- `ASSET_INVENTORY.md`
