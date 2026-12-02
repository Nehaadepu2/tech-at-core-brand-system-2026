---
title: "Social media"
type: brand-element
element_id: APP-04
category: applications
status: "approved examples; formats [Repo]"
vig_source: 'VIG p.18 "Social media"'
last_updated: 2026-12-02
owner: Jay
tags: [application, social-media]
open_questions: [N-09, N-19, N-24]
---

# Social media

> **Element ID:** `APP-04` · **Status:** approved examples; formats [Repo] · **VIG source:** VIG p.18 "Social media" · **Open questions:** N-09, N-19, N-24 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Our social media presence reflects the brand's identity through consistent use of approved logos, colors, typography, imagery across all platforms. Every post, story, banner, and profile should maintain a clean, professional, and recognizable visual style that aligns with the brand's values. Consistent layouts, balanced spacing, and clear messaging help strengthen brand recognition, build trust, and create a cohesive experience for audiences across every digital touchpoint." 

## 3. Design specifications

**VIG examples `[Measured]`** (`reference/vig-27-app-social-media.png`):

| | Hiring post | Event post |
|-|-------------|------------|
| Format | 4:5 portrait | 4:5 portrait |
| Background | Forest Green | Charcoal |
| Logo | White horizontal logotype, top-left | White horizontal logotype, top-left |
| Pattern | Core Arches, top-right, lighter green | Core Arches, bottom-right, grey |
| Tag | n/a | Mint Green pill, Charcoal text "Tech Talks" |
| Headline | "We are hiring." white Geist Bold, 2 lines | "Designing technology that feels human." white Geist Bold, last word Soft Mint |
| Supporting | Role "UI/UX DESIGNER" Soft Mint caps; details "2 to 3 years · Hyderabad · Full-time" | Subline "A live session on building products people love to use." |
| CTA | Soft Mint pill "Apply Now" (Forest Green text) bottom-right; URL bottom-left; rule above | Forest Green pill "Register Now" (white text); URL and handle on the bottom row |

**Formats `[Repo]`** (N-24): feed 1080 x 1350 (default), square 1080 x 1080, story 1080 x 1920 (safe zone 250 px top and bottom), carousel 1080 x 1350 per page, profile avatar = app-icon tile.

## 5. Usage rules

1. Every post: logo top-left, one pattern (usually Core Arches) in a corner, one headline, one CTA.
2. Backgrounds rotate between Forest Green, Charcoal, Pine Green, white and Soft Mint across a week.
3. Text sizes on 1080 wide: headline 88-120 px, body 32 px, labels/URLs 28 px minimum (bold if on Forest Green, N-09).
4. Max 30 words per post image; alt text always.
5. Photos: brand-atmosphere or documentary, text in a solid band.

## 6. Placement and composition

Margins 72 px; headline in the upper-middle; CTA row at the bottom; pattern in the corner opposite the headline's longest line.

## 7. Colour and background rules

Forest Green posts: white headline, Soft Mint secondary text, Mint Green pattern lines at 30%. Charcoal posts: white text, Soft Mint highlight word, Mint Green tag, Forest Green button.

## 8. Sizing and proportions

Logo at least 180 px wide on 1080 px images.

## 9. Do's

- Reuse the two VIG layouts as templates (hiring, event).

## 10. Don'ts

- Small (under 28 px) white details on Forest Green.
- Text on photos; multiple patterns; stock imagery.

## 11. Correct usage examples

- VIG hiring and event posts.

## 12. Incorrect usage examples

- A post with Core Arches and Core Split together and three CTAs.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-27-app-social-media.png`, `brand/applications/vig-reference/vig-app-social-media.jpg`
- Pattern: `brand/patterns/interim/core-arches.svg`

## 16. Related documentation

- `brand/artifacts/linkedin.md`
- `brand/elements/applications/linkedin-creatives.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
