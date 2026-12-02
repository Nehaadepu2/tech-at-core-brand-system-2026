---
title: "Landing pages"
type: brand-element
element_id: APP-02
category: applications
status: "[Repo]"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [application, landing-pages]
open_questions: [N-30]
---

# Landing pages

> **Element ID:** `APP-02` · **Status:** [Repo] · **VIG source:** not in VIG · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Single-purpose campaign and event pages (artifact A-W01). Same rules as the website with a tighter structure.

## 3. Design specifications

| Module order | Spec |
|--------------|------|
| 1 Hero | Horizontal logotype top-left; two-tone headline; one-line subline; primary button; Core Split (campaigns) or Core Arches (events) |
| 2 Why | 2-3 lines on Soft Mint |
| 3 What you get | 3 cards with icons (C-05, C-08), Bullet graphic element allowed |
| 4 Proof | One stat tile or quote from `proof/` |
| 5 Form / CTA | White, labels Geist 14/600, inputs with 2 px Graphite Grey 40% border |
| 6 Footer | Pine Green, legal entity per geo |

## 5. Usage rules

1. One goal, one primary button repeated at most twice.
2. Under 1 MB first load; OG image 1200 x 630 in the brand layout.
3. Event pages use Core Arches; campaign pages Core Split.

## 6. Placement and composition

Mobile-first; hero stacks text above visual.

## 7. Colour and background rules

As website.

## 9. Do's

- Short URL and tracked parameters.

## 10. Don'ts

- Multiple competing CTAs; autoplay video; tech logo walls.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Same as website

## 16. Related documentation

- `brand/artifacts/web.md`
- `brand/elements/applications/website.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
