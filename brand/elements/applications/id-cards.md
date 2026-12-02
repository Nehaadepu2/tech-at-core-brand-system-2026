---
title: "ID cards"
type: brand-element
element_id: APP-13
category: applications
status: "[Repo]"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [application, id-cards]
open_questions: [N-30]
---

# ID cards

> **Element ID:** `APP-13` · **Status:** [Repo] · **VIG source:** not in VIG · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Employee and visitor ID cards. Not in the VIG; built from the business card language.

## 3. Design specifications

Layout per `layout-patterns.md` 3.5: CR80 portrait; Pine Green top band with white horizontal logotype and Core Corner at 30%; white lower area with photo, name, role, ID; Forest Green bottom strip. Visitor cards: Soft Mint lower area, "VISITOR" in Geist Bold.

## 5. Usage rules

1. Photos: documentary headshot style.
2. Data from HR system; no personal data beyond name, role, ID.
3. Lanyard: Pine Green with the white logomark repeated, or Border Strip element `[Repo]`.

## 8. Sizing and proportions

Name 11 pt Geist Bold; nothing below 6.5 pt.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Logos and patterns as listed in `brand/elements/logo/`

## 16. Related documentation

- `brand/elements/applications/business-cards.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
