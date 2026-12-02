---
title: "Website"
type: brand-element
element_id: APP-01
category: applications
status: "[Repo] rules from VIG elements"
vig_source: 'not in VIG (digital rules applied)'
last_updated: 2026-12-02
owner: Jay
tags: [application, website]
open_questions: [N-15, N-30]
---

# Website

> **Element ID:** `APP-01` · **Status:** [Repo] rules from VIG elements · **VIG source:** not in VIG (digital rules applied) · **Open questions:** N-15, N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How the identity applies to techatcore.com. The VIG shows no website, so this document applies the VIG's colour, type, pattern, imagery and logo rules to the web `[Repo]`.

## 3. Design specifications

| Element | Spec |
|---------|------|
| Grid | 12 col, max content 1200 px; breakpoints per `brand/elements/layout/responsive-behaviour.md` |
| Type | VIG hierarchy as-is (Display 120 ... Body 16/24); responsive steps |
| Colour | `tokens.css` roles; white pages, Soft Mint sections, Pine Green footer, Forest Green buttons and brand bands |
| Header | White or Pine Green, horizontal logotype 140-180 px, nav in Manrope 16 Medium |
| Hero | Two-tone display headline left; Core Flow Hero (desktop) or brand-atmosphere image right |
| Buttons | Primary: Forest Green fill, white Manrope 16 Medium is below large-text size: use 18.66 px bold or Pine Green fill for small buttons (N-09). Secondary: Pine Green outline 2 px |
| Links | Pine Green underlined on light; Mint Green underlined on dark |
| Focus | 3 px Pine Green outline, 2 px offset (Mint Green on dark) |
| Footer | Pine Green, white logo, Soft Mint text, Graphite-free |

## 5. Usage rules

1. One Core Flow Hero per page (hero only); Ambient for other sections.
2. Sections alternate white / Soft Mint; max one dark section mid-page.
3. Imagery in brand-atmosphere mode for heroes; documentary for team and proof.
4. Accessibility AA throughout; never small text on Forest Green.

## 6. Placement and composition

- Hero: text left (5-6 cols), visual right.
- Content sections: eyebrow + H2 + body; cards in 3-4 columns.
- Footer: logo, sitemap, legal links, social handles.

## 7. Colour and background rules

Allowed pairs only (`brand/elements/colour/colour-combinations-and-contrast.md`).

## 8. Sizing and proportions

Favicon from `brand/logos/interim/png/favicon.ico`; Open Graph image 1200 x 630.

## 9. Do's

- Two-tone display headline in the hero.
- Soft Mint feature cards with outline icons.

## 10. Don'ts

- Gradient hero backgrounds; carousels of stock images; Mint Green text links on white.

## 11. Correct usage examples

- Hero: white background, 'Tech that feels **human.**' with 'human.' in Forest Green at 120 px, Core Flow Hero bleeding right.

## 12. Incorrect usage examples

- Full-width Forest Green page with 16 px white body text.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- `brand/templates/html/tokens.css`, `fonts.css`
- Logos: `brand/logos/interim/`

## 16. Related documentation

- `brand/artifacts/web.md` (A-W01 landing page spec)
- `brand/elements/applications/landing-pages.md`, `ui-screens.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
