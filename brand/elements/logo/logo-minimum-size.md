---
title: "Logo minimum size"
type: brand-element
element_id: LOGO-09
category: logo
status: "approved; horizontal print minimum pending"
vig_source: 'VIG pp.3-4'
last_updated: 2026-12-02
owner: Jay
tags: [logo, minimum-size]
open_questions: [N-02]
---

# Logo minimum size

> **Element ID:** `LOGO-09` · **Status:** approved; horizontal print minimum pending · **VIG source:** VIG pp.3-4 · **Open questions:** N-02 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The smallest sizes at which each logo may be reproduced. The VIG: "Avoid scaling the logo below these dimensions, as it may affect clarity and brand recognition."

## 3. Design specifications

| Version | Print | Digital | Source |
|---------|-------|---------|--------|
| Primary logomark | **10 mm (0.4 in) wide** | **45 px wide** | `[VIG]` |
| Horizontal logotype | 10 mm (0.4 in) wide as printed; **30 mm** interim | **120 px wide** | `[VIG]`, N-02, `[Repo]` |
| Horizontal logotype with tagline | 10 mm as printed; **40 mm** interim | 120 px (`[Repo]` 200 px recommended) | `[VIG]`, `[Repo]` |
| App icon tile | n/a | 16 px (favicon) | `[Repo]` platform standard |

## 5. Usage rules

1. Below 120 px, switch from the horizontal logotype to the logomark.
2. Below 45 px, do not use the logo; use the name in text or nothing.
3. Measure width of the artwork, excluding clearspace.

## 12. Incorrect usage examples

- A 90 px horizontal logotype in a mobile nav; a 7 mm logomark on a pen.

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
