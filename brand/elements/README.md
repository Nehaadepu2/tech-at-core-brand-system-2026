---
title: Brand element documents (index)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, elements, index]
---

# Brand Element Documents

One detailed rule document per brand element and asset. Each follows the same 16-section structure (`_TEMPLATE.md`), so a designer or an AI agent always finds the same information in the same place: section 3 for specifications, 9-10 for do's and don'ts, 14 for AI design instructions, 15 for asset files.

**How these relate to the foundation:** `brand/foundation/` holds the system-level rules and the canonical token values; these element documents hold the detailed, element-specific rules. They reference tokens by name instead of repeating raw values wherever possible. If an element document and `brand/foundation/design-tokens.md` ever disagree, the tokens file wins and the element document gets fixed.

**Status values:** `approved` (VIG), `approved; interim file` (design approved, asset is an extraction pending masters), `partial` (some content not in the VIG), `[Repo]` (repo decision, not in the VIG), `needs confirmation`. Coverage overview: `BRAND_RULES_COVERAGE.md` at the repo root.

## A. Brand foundation

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| FND-01 | [Brand purpose](foundation/brand-purpose.md) | approved (VIG text) | - | The VIG purpose statement and how to use it. |
| FND-02 | [Brand positioning](foundation/brand-positioning.md) | partial (positioning lives in the GTM repo) | N-29 | What the VIG provides for positioning and where the real line lives. |
| FND-03 | [Brand personality](foundation/brand-personality.md) | partial (derived from VIG language) | N-29 | Personality traits evidenced by VIG wording. |
| FND-04 | [Brand principles (core values)](foundation/brand-principles.md) | approved (VIG text) | - | The four core values and their design behaviour. |
| FND-05 | [Voice and tone](foundation/voice-and-tone.md) | partial (VIG gives examples, not rules) | N-29 | Voice qualities, tone by context, writing mechanics. |
| FND-06 | [Brand essence and tagline](foundation/brand-essence.md) | approved (tagline); casing pending | N-27 | The tagline, its forms and rules. |
| FND-07 | [Core design philosophy](foundation/design-philosophy.md) | approved principles; wording [Repo] | - | Five design principles that guide undecided cases. |

## B. Logo system

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| LOGO-01 | [Primary logomark](logo/primary-logomark.md) | approved design; interim files | N-03, N-04, N-34 | The tc mark: construction, versions, colour, size. |
| LOGO-02 | [Horizontal logotype (secondary logo)](logo/horizontal-logotype.md) | approved design; interim files | N-02, N-04, N-26 | Mark plus wordmark on one line; the main lockup. |
| LOGO-03 | [Logo and tagline lockup](logo/horizontal-logotype-tagline.md) | approved design; interim files | N-02, N-27 | The only approved logo + tagline combination. |
| LOGO-04 | [Logo colour variations](logo/logo-colour-variations.md) | approved (two colourways) | N-04 | Exactly two colourways: full colour and white. |
| LOGO-05 | [Logo on light backgrounds](logo/logo-on-light-backgrounds.md) | approved | - | Full colour on Pure White, Soft Mint, Warm Off-White. |
| LOGO-06 | [Logo on dark backgrounds](logo/logo-on-dark-backgrounds.md) | approved | N-04 | White on Forest Green, Pine Green, Charcoal; never on Mint Green. |
| LOGO-07 | [Logo placement and alignment](logo/logo-placement-and-alignment.md) | approved alignment rule; placement [Measured]/[Repo] | - | Internal alignment is fixed; external placement per format. |
| LOGO-08 | [Logo clearspace](logo/logo-clearspace.md) | approved (basis for logomark pending) | N-03 | 1/3 mark width (logomark); 1/2 X (horizontal). |
| LOGO-09 | [Logo minimum size](logo/logo-minimum-size.md) | approved; horizontal print minimum pending | N-02 | Smallest permitted sizes per version and medium. |
| LOGO-10 | [Logo scaling and proportions](logo/logo-scaling-and-proportions.md) | approved | N-26 | Fixed proportions, uniform scaling only. |
| LOGO-11 | [Logo files and export requirements](logo/logo-files-and-export.md) | interim files (extracted from VIG) | N-04 | Available logo files, formats and what is still missing. |
| LOGO-12 | [Incorrect logo usage](logo/logo-misuse.md) | approved | - | The four VIG don'ts plus repo additions. |
| LOGO-13 | [App icon, favicon and avatar](logo/app-icon-and-favicon.md) | approved use; files interim | N-04 | Tile versions for icons and avatars. |

## C. Colour system

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| COL-00 | [Colour system and hierarchy](colour/colour-system.md) | approved palette; hierarchy [Repo]/[Measured] | N-01, N-05 | Palette classes, hierarchy and digital vs print use. |
| COL-01 | [Forest Green #00943C](colour/forest-green.md) | approved | N-01, N-09 | Primary colour #00943C: uses, text pairs, restrictions. |
| COL-02 | [Pine Green #064B32](colour/pine-green.md) | approved | N-01 | Primary colour #064B32: uses, text pairs, restrictions. |
| COL-03 | [Mint Green #4EE796](colour/mint-green.md) | approved | N-01 | Secondary colour #4EE796: uses, text pairs, restrictions. |
| COL-04 | [Soft Mint #E9FFEF](colour/soft-mint.md) | approved | N-01 | Secondary colour #E9FFEF: uses, text pairs, restrictions. |
| COL-05 | [Pure White #FFFFFF](colour/pure-white.md) | approved | N-01 | Secondary colour #FFFFFF: uses, text pairs, restrictions. |
| COL-06 | [Warm Off-White #F4F1EE](colour/warm-off-white.md) | approved | N-01 | Secondary colour #F4F1EE: uses, text pairs, restrictions. |
| COL-07 | [Charcoal #252525](colour/charcoal.md) | approved | N-01, N-05 | Secondary colour #252525: uses, text pairs, restrictions. |
| COL-08 | [Graphite Grey #686868](colour/graphite-grey.md) | approved | N-01 | Secondary colour #686868: uses, text pairs, restrictions. |
| COL-09 | [Colour combinations and contrast](colour/colour-combinations-and-contrast.md) | computed; rules [Repo] | N-09 | Approved and forbidden text/background pairs with ratios. |

## D. Typography system

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| TYP-00 | [Typography system](typography/typography-system.md) | approved typefaces and hierarchy; supporting roles [Repo] | N-10, N-11, N-12, N-13 | Geist + Manrope, roles, pairing and alignment. |
| TYP-01 | [Geist (primary typeface)](typography/geist.md) | approved | N-10 | Primary typeface: weights, files, roles. |
| TYP-02 | [Manrope (secondary typeface)](typography/manrope.md) | approved | N-10 | Secondary typeface for longer content. |
| TYP-03 | [Type scale and hierarchy (display, headings, subheadings, body)](typography/type-scale-and-hierarchy.md) | approved (VIG hierarchy) | N-12, N-13 | The nine-level VIG hierarchy with responsive steps. |
| TYP-04 | [Supporting text roles (captions, buttons, labels, eyebrows)](typography/supporting-text-roles.md) | needs confirmation (not in VIG hierarchy) | N-11 | Captions, buttons, labels, eyebrows, footers (interim). |
| TYP-05 | [Typography across web, presentations, social media and documents](typography/typography-by-medium.md) | approved hierarchy; medium scales [Measured]/[Repo] | N-11, N-15 | Type scales per medium: web, slides, social, documents, email. |

## E. Graphic patterns

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| PAT-00 | [Graphic pattern system (Core Flow family)](patterns/pattern-system.md) | approved; interim files | N-17, N-19, N-20 | Shared line language, registry and rules of the Core Flow family. |
| PAT-01 | [Core Flow Hero (Pattern 1)](patterns/core-flow-hero.md) | approved; interim file | N-17, N-19 | Full fingerprint at 100%, one per layout. |
| PAT-02 | [Core Flow Ambient (Pattern 2)](patterns/core-flow-ambient.md) | approved; interim file | N-17 | Same artwork at 10-15% as background. |
| PAT-03 | [Core Split (supporting pattern)](patterns/core-split.md) | approved; interim file | N-17, N-20 | Cut-and-shifted fingerprint for campaigns and news. |
| PAT-04 | [Core Arches (supporting pattern)](patterns/core-arches.md) | approved; interim file | N-17, N-19 | Arches rising from an edge for events, social and culture. |
| PAT-05 | [Core Corner (supporting pattern)](patterns/core-corner.md) | approved; interim file | N-17, N-20 | Quarter fingerprint anchored in a corner to frame content. |

## F. Iconography

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| ICO-01 | [Iconography](iconography/iconography.md) | approved style; stroke and library pending | N-14, N-16 | Outline icons on a 16 px grid with consistent stroke. |

## G. Imagery and photography

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| IMG-00 | [Imagery and photography system](imagery/imagery-system.md) | approved style; source/licence pending | N-21 | Photography style, subjects, light, composition, colour, selection criteria, prohibitions. |
| IMG-01 | [Imagery principle 01: Natural light](imagery/natural-light.md) | approved | N-21 | Principle 01: Soft daylight through trees and glass. |
| IMG-02 | [Imagery principle 02: Human scale](imagery/human-scale.md) | approved | N-21 | Principle 02: A single figure gives space a sense of size. |
| IMG-03 | [Imagery principle 03: Built meets nature](imagery/built-meets-nature.md) | approved | N-21 | Principle 03: Clean structures set inside living green. |
| IMG-04 | [Imagery principle 04: Deep tones](imagery/deep-tones.md) | approved | N-21 | Principle 04: Dark, rich greens. Never bright or saturated. |
| IMG-05 | [AI-generated imagery](imagery/ai-image-generation.md) | policy pending (D-05); rules ready | N-21 | Prompt recipe, never-list and policy for AI images. |

## H. Illustrations and graphic elements

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| ILL-01 | [Illustrations and graphic elements](illustration/illustration-and-graphic-language.md) | no illustration style approved | N-18 | No illustration style; the drawn language is patterns and elements. |

## H. Illustrations and graphic elements (graphic elements)

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| GE-00 | [Graphic elements system](graphic-elements/graphic-elements-system.md) | approved; interim files | N-18 | The 12 VIG graphic elements and shared rules. |
| GE-01 | [Mark Full (graphic element)](graphic-elements/mark-full.md) | approved; interim file | N-18 | Marks: A complete small fingerprint. |
| GE-02 | [Mark Half (graphic element)](graphic-elements/mark-half.md) | approved; interim file | N-18 | Marks: The upper half of the fingerprint. |
| GE-03 | [Mark Quarter (graphic element)](graphic-elements/mark-quarter.md) | approved; interim file | N-18 | Marks: A quarter of the fingerprint. |
| GE-04 | [Bullet (graphic element)](graphic-elements/bullet.md) | approved; interim file | N-18 | Marks: A tiny three-ridge fingerprint used as a list marker. |
| GE-05 | [Bracket Frame (graphic element)](graphic-elements/bracket-frame.md) | approved; interim file | N-18 | Framing: Four double-line corner brackets with rounded corners, like a camera viewfinder. |
| GE-06 | [Corner Accent (graphic element)](graphic-elements/corner-accent.md) | approved; interim file | N-18 | Framing: Dashed quarter arcs radiating from one corner, like ridges fading out. |
| GE-07 | [Number Holder (graphic element)](graphic-elements/number-holder.md) | approved; interim file | N-18 | Framing: A rounded square drawn as a double outline with deliberate gaps. |
| GE-08 | [Pill Frame (graphic element)](graphic-elements/pill-frame.md) | approved; interim file | N-18 | Framing: A pill shape drawn as a double outline with gaps. |
| GE-09 | [Badge Seal (graphic element)](graphic-elements/badge-seal.md) | approved; interim file | N-18 | Accents: A small fingerprint inside a dashed circular ring, like a seal or stamp. |
| GE-10 | [Border Strip (graphic element)](graphic-elements/border-strip.md) | approved; interim file | N-18 | Lines: A repeating row of small nested arches. |
| GE-11 | [Underline (graphic element)](graphic-elements/underline.md) | approved; interim file | N-18 | Lines: Three stacked, gently curved strokes of decreasing length. |
| GE-12 | [Wave Strip (graphic element)](graphic-elements/wave-strip.md) | approved; interim file | N-18 | Lines: Three wavy, broken lines running horizontally. |

## I. Layout and composition

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| LAY-01 | [Grid system](layout/grid-system.md) | margins [Measured]; grids [Repo] | N-15 | Grids per format, derived from the VIG frame. |
| LAY-02 | [Spacing, margins and padding](layout/spacing-and-margins.md) | scale [Repo]; frame [Measured] | - | Spacing scale, padding values, vertical rhythm. |
| LAY-03 | [Composition, hierarchy and white space](layout/composition-and-hierarchy.md) | [Measured] from VIG; rules [Repo] | - | Hierarchy, density, white space, placement rules. |
| LAY-04 | [Responsive behaviour](layout/responsive-behaviour.md) | needs confirmation (not in VIG) | N-15 | Breakpoints, columns and adaptation rules (interim). |

## J. Brand applications

| ID | Document | Status | Open questions | Covers |
|----|----------|--------|----------------|--------|
| APP-01 | [Website](applications/website.md) | [Repo] rules from VIG elements | N-15, N-30 | Applying the identity to the website. |
| APP-02 | [Landing pages](applications/landing-pages.md) | [Repo] | N-30 | Campaign and event landing pages. |
| APP-03 | [UI screens](applications/ui-screens.md) | [Repo] from VIG elements | N-11, N-15, N-30 | Applying the identity to product UI. |
| APP-04 | [Social media](applications/social-media.md) | approved examples; formats [Repo] | N-09, N-19, N-24 | VIG social posts and the post system. |
| APP-05 | [LinkedIn creatives](applications/linkedin-creatives.md) | [Repo] from VIG social | N-24 | LinkedIn formats on the VIG post system. |
| APP-06 | [Presentations](applications/presentations.md) | templates [Measured]/[Repo] | N-30 | Slide system based on the VIG frames. |
| APP-07 | [Pitch decks](applications/pitch-decks.md) | [Repo] | N-30 | Pitch narrative on the slide templates. |
| APP-08 | [Proposals](applications/proposals.md) | [Repo] | N-30 | Proposal and SOW documents. |
| APP-09 | [Business documents](applications/business-documents.md) | [Repo] | N-23, N-30 | Document treatments by intensity. |
| APP-10 | [Email signatures](applications/email-signatures.md) | [Repo] | N-30 | Signature layout with system fonts. |
| APP-11 | [Business cards](applications/business-cards.md) | approved design; specs [Repo] | N-02, N-22, N-32 | VIG business card front and back. |
| APP-12 | [Letterheads](applications/letterheads.md) | approved design; specs [Repo] | N-23, N-28 | VIG letterhead anatomy. |
| APP-13 | [ID cards](applications/id-cards.md) | [Repo] | N-30 | ID card layout from the card language. |
| APP-14 | [Print materials](applications/print-materials.md) | [Repo] | N-01, N-22 | Booklets, posters, backdrops. |
| APP-15 | [Merchandise: goodies (mugs, tote bags, bottles)](applications/merchandise-goodies.md) | approved design; production pending | N-25 | Mugs, totes, bottles in two colourways. |
| APP-16 | [Merchandise: T-shirts](applications/t-shirts.md) | approved design; production pending | N-25 | Two T-shirt colourways, left chest logomark. |
| APP-17 | [Merchandise: company diary](applications/diary.md) | approved design; production pending | N-25 | Pine Green diary cover anatomy. |
| APP-18 | [Event materials](applications/event-materials.md) | [Repo] | N-30 | Booth, badges, stickers and event print. |
