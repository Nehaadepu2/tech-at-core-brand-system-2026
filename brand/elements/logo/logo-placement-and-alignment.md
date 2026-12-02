---
title: "Logo placement and alignment"
type: brand-element
element_id: LOGO-07
category: logo
status: "approved alignment rule; placement [Measured]/[Repo]"
vig_source: 'VIG p.5, pp.17-22'
last_updated: 2026-12-02
owner: Jay
tags: [logo, placement, alignment]
open_questions: []
---

# Logo placement and alignment

> **Element ID:** `LOGO-07` · **Status:** approved alignment rule; placement [Measured]/[Repo] · **VIG source:** VIG p.5, pp.17-22

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Where the logo sits on each format, and the VIG's alignment rule: "Please do not change the alignment of the logo." The parts of the logo keep their drawn alignment; the logo as a whole aligns to the layout grid.

## 3. Design specifications

**Internal alignment `[VIG]`:** the `t`, the `c` segments, the wordmark and the tagline keep the positions in the files. No re-arranging, stacking, re-spacing or mirroring.

**External alignment `[Measured]` from VIG applications:**

| Format | Position | Alignment |
|--------|----------|-----------|
| Social post (4:5) | Top-left | Left edge on the left margin (about 6.7% of width) |
| Letterhead | Left in the header band, vertically centred in the band | Left edge on the text margin |
| Business card front | Centred-left, vertically centred | |
| Business card back | Logomark top-right | Right edge on the right safe line |
| Diary cover | Bottom-left (small) | Left edge on the cover margin |
| Merchandise (bags, bottles, mugs) | Centred on the printable area | |
| T-shirt | Left chest | |
| Slide cover `[Repo]` | Top-left at 64 / 64 px | |

## 5. Usage rules

1. Align the left edge of the mark (not the wordmark) to the left margin.
2. Vertical centring: centre the logo's bounding box in bands and tiles.
3. One logo per surface (a co-branded partner logo is separate, at equal optical height, separated by at least 2X).
4. Do not place the logo in a corner already occupied by a Core Flow Hero or supporting pattern; the pattern stays outside the clearspace.

## 10. Don'ts

- Logo centred in the middle of a content page as decoration; logo repeated on every slide; logo rotated along a spine.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
- `brand/foundation/layout-patterns.md`
