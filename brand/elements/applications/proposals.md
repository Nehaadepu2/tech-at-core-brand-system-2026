---
title: "Proposals"
type: brand-element
element_id: APP-08
category: applications
status: "[Repo]"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [application, proposals]
open_questions: [N-30]
---

# Proposals

> **Element ID:** `APP-08` · **Status:** [Repo] · **VIG source:** not in VIG · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Proposals and SOWs (A-P01 to A-P03). Built in Word from the document styles.

## 3. Design specifications

| Element | Spec |
|---------|------|
| Cover | Pine Green full page, white horizontal logotype, Soft Mint title, Hero crop in Soft Mint 30% |
| Inner pages | White, eyebrow + Heading 1, Manrope 10/14 Charcoal |
| Tables | Pine Green header, Soft Mint zebra |
| Footer | `t.a.c x {Client} | {Document} | {date}`, page n / N |

## 5. Usage rules

1. Intensity 2.
2. Max one image per page; diagrams per `diagrams.md`.
3. Legal entity per geo from `brand/data/company.json`.

## 10. Don'ts

- Patterns on text pages; decorative imagery.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Word template `doc-proposal.dotx` (planned, `brand/templates/README.md`)

## 16. Related documentation

- `brand/artifacts/documents.md`
- `brand/foundation/layout-patterns.md` section 4
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
