---
title: Brand foundation (start here for any design work)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, design-system, foundation, vig]
source: "brand/tac-vig-2026-12.pdf (t.a.c Visual Identity Guidelines 2026, December edition)"
---

# Brand Foundation

The design system for everything this repo produces: decks, documents, proposals, business cards, letterheads, social posts, web pages, email signatures and merchandise.

It is a complete read of the **2026-12 t.a.c Visual Identity Guidelines (VIG)**, plus the rules our GTM work needs on top of it. **Do not open the VIG PDF for routine design work.** Everything in it is here, in text, with reference frames in `reference/` and extracted artwork in `brand/logos/`, `brand/patterns/`, `brand/graphic-elements/` and `brand/icons/`.

The 2026-11 identity this foundation replaces is archived in `brand/_archive/2026-11-previous-identity/`. Nothing in the archive is an active rule.

---

## 1. Read order

| # | File | Read it when |
|---|------|-------------|
| 1 | `README.md` (this file) | Always. The quick reference below covers most small jobs. |
| 2 | `design-rules.md` | Always, before shipping anything. MUST / NEVER list, review checklist, superseded identities. |
| 3 | `brand-design-system.md` | You need the "why" or the summary: brand model, logo, colour, type, icons, patterns, imagery, applications. |
| 4 | `brand/elements/<element>/` | You are using a specific element (a colour, the logo, a pattern, an application). One detailed rule document per element; index in `brand/elements/README.md`. |
| 5 | `design-tokens.md` | You need an exact value: hex, RGB, contrast, type sizes, spacing, radius, opacity, logo sizes. JSON: `brand/tokens/`. |
| 6 | `layout-patterns.md` | You are building a format: slide templates S-01 to S-12, documents, letterhead, card, social. |
| 7 | `component-specifications.md` | You are building a part: eyebrow, pill, stat tile, card, table, footer (C-01 to C-17). |
| 8 | `print-and-production.md` | It is going to a printer or being exported. Preflight checklist. |
| 9 | `diagrams.md` | You are drawing architecture, a flow, a plan or a comparison. |
| 10 | `imagery.md` | You are using a photo, screenshot or (once allowed) an AI image. Redaction and consent. |
| - | `brand/adaptation.md` | You are tailoring for a persona, stage, sector or region: intensity levels 1-4. |
| - | `brand/artifacts/` | You are making a specific deliverable: catalogue of every artifact type (IDs, formats, word budgets). |
| - | `NEEDS_CONFIRMATION.md` (repo root) | A value is missing or marked `N-xx`. |

Provenance tags in every file: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG's pages, `[Repo]` decided for this repo.

---

## 2. Quick reference

### Colour

| | Name | Hex | Use |
|-|------|-----|-----|
| Primary | **Forest Green** | `#00943C` | The vibrant brand green. Brand fields, display accents, section numbers, buttons, pattern lines on white |
| Primary | **Pine Green** | `#064B32` | The deep brand green. Dark pages and dividers, business card and diary, logo `t`, headings on light |
| Secondary | Mint Green | `#4EE796` | Small energetic accents: tags, highlights, pattern lines on Forest Green. Never text on light |
| Secondary | Soft Mint | `#E9FFEF` | Light page and section backgrounds; text on dark |
| Secondary | Pure White | `#FFFFFF` | Default page, cards, logo on dark |
| Secondary | Warm Off-White | `#F4F1EE` | Warm light page, panels |
| Secondary | Charcoal | `#252525` | Headings and body text on light; dark neutral surface |
| Secondary | Graphite Grey | `#686868` | Supporting text, captions, icons, rules (at 40%) |

**Contrast in one line:** Charcoal or Pine Green text on any light colour; white or Soft Mint text on Pine Green or Charcoal; Forest Green text and white-on-Forest-Green only at large sizes (3.96:1); Mint Green never as text on light.

### Type

| Use | Font | Weight | Size (web / UI) |
|-----|------|--------|-----------------|
| Display / Hero | **Geist** | ExtraBold 800 | 120 / 120 |
| H1 page title | Geist | ExtraBold 800 | 72 / 72 |
| H2 section title | Geist | Bold 700 | 54 / 54 |
| H3 / H4 / H5 | Geist | Bold 700 | 32 / 24 / 20 |
| Body Large / Regular / Small | **Manrope** | Regular 400 | 20/27, 16/24, 14/21 |

Slide body 24 px (min 20). Print body 10 pt (min 8.5). Social body 32 px, labels 28 px min.

### Logo

- **Logomark:** lowercase `t` (Pine Green) joined to a split `c` (Forest Green). White version for dark backgrounds.
- **Horizontal logotype:** mark + `tech.at.core` wordmark; optional `TECH THAT FEELS HUMAN` tagline.
- **Clearspace:** 1/3 of mark width (logomark); 1/2 of mark height (horizontal).
- **Minimum:** logomark 10 mm / 45 px; horizontal 120 px digital (print minimum pending N-02, use 30 mm).
- Never recolour, outline, glow, skew, rotate, stretch or re-align. Files: `brand/logos/`.

### Graphic language

- **Core Flow** fingerprint pattern: monoline concentric ridges with rounded ends. **Hero** 100%, one per layout (covers, title slides). **Ambient** 10-15% (backgrounds). Supporting: **Core Split** (campaigns, announcements), **Core Arches** (events, social, culture), **Core Corner** (framing slides, cards, product moments).
- **Graphic elements:** 12 small pieces (marks, frames, lines, accents); one or two per layout.
- **Icons:** outline, 16 px grid, consistent stroke.
- **Imagery:** quiet architecture, deep nature, natural light, a single human figure for scale, deep greens.
- **Two-tone display headlines:** "BRAND **MODEL.**" (Charcoal + Forest Green on light; white + Forest Green on Charcoal; Soft Mint + Mint Green on Pine Green; single colour on Forest Green).

### Intensity (how much brand to use)

1 Sober (legal, security, procurement) · 2 Professional (proposals, case studies) · 3 Expressive (first meetings, social, events) · 4 Playful (culture, hiring). Set it in the frontmatter `intensity:` field; what each level allows: `brand/adaptation.md`.

### The page system

White pages by default; Soft Mint for light dividers and colour-feature pages; Pine Green for dark dividers, covers and closings; Forest Green for brand fields (closing, social, letterhead band). 64 px margins on a 1920 x 1080 slide. Eyebrow at top-left, H2 title, text left, visuals right; never centred body text. Footer: `t.a.c {name}. {year}` left (year bold), page number right.

### Name

`tech.at.core` in logos and formal first mentions. `t.a.c` in running text. Tagline: *Tech that feels human.* (casing N-27). GTM line: always pulled from the GTM repo's `positioning/one-liner.md`, never typed into brand files.

---

## 3. What this foundation is for (and not for)

**For:** buyer-facing collateral and brand touchpoints: decks, documents, print, social, web, email, merchandise.

**Not for:**
- Words. Voice and tone: `brand/elements/foundation/voice-and-tone.md`. Claims live in the GTM repo's `positioning/` and `proof/`.
- niha product UI. That has its own foundation in the niha platform repo. See section 6.

---

## 4. Gaps (things the VIG does not provide)

Every gap is tracked with an ID, owner and interim rule in **`NEEDS_CONFIRMATION.md`**. The biggest:

| # | Gap | Interim rule |
|---|-----|--------------|
| N-01 | CMYK and Pantone values | Printer converts from hex; hard proof before any run |
| N-02 | Horizontal logotype print minimum (VIG repeats 10 mm) | 30 mm minimum |
| N-04 | Master logo files and one-colour versions | Interim SVGs extracted unchanged from the VIG in `brand/logos/interim/` |
| N-11 | Captions, buttons, labels, eyebrows not in the type hierarchy | `[Repo]` values in `design-tokens.md` 4.4 |
| N-14, N-16 | Icon stroke value and icon library | Lucide, stroke 1/16 of size |
| N-17, N-18 | Pattern and graphic-element master files | Interim SVGs extracted unchanged from the VIG |
| N-21 | Imagery source/licence; AI imagery policy (D-05) | No AI images on external material |
| N-30 | Specs for decks, documents, web, email signature, ID cards (not in the VIG) | `[Repo]` rules in `brand/elements/applications/` |

---

## 5. Conflicts found and resolved

| # | Conflict | Resolution |
|---|----------|-----------|
| 1 | The 2026-11 VIG (Pine Teal + Fresh Mint, pastel secondaries, ribbon patterns, `t`-tile logo) vs the 2026-12 VIG (Forest Green + Pine Green, monoline fingerprint pattern, `tc` logo). | The 2026-12 VIG wins (decision D-M12). Old foundation archived; every active file rewritten. |
| 2 | Same hex `#4EE796` was "Fresh Mint Green" (primary accent) and is now "Mint Green" (secondary). | Token renamed `color.mint-green`; demoted to small accents; never text on light (unchanged). |
| 3 | VIG heading "Primary Logotype" describes the logomark; "Primary Black Logotype" labels a full-colour mark. | This repo says "logomark" for the mark and "full colour" / "white" for colourways (N-34). |
| 4 | VIG renders off-palette colours (`#080809`, `#1E1C1A`, `#0E3F3A` rules, page tints). | Not tokens; mapped to Charcoal / Soft Mint / Pure White (`design-tokens.md` 1.2). |
| 5 | Previous rule "Geist 600-900, Black for display" (D-M3) vs VIG hierarchy (Bold 700, ExtraBold 800). | VIG hierarchy wins; D-M3 superseded. Black 900 no longer used. |
| 6 | Previous Ambient opacity 5-10% vs VIG 10-15%. | 10-15% (VIG). |
| 7 | Previous AI-image ban (D-05 pending) vs a VIG imagery page that looks rendered. | Ban stays until D-05 is decided (N-21); practical generation rules prepared. |

## 6. Drift note: niha platform foundation

The niha platform's `ux/foundation/brand-design-system.md` was derived from an **earlier** VIG (Clash Display + Manrope, Tea Green, Sunflower Gold, Bark Brown, Parchment `#F4F1EE`). The 2026-12 VIG keeps Manrope and `#F4F1EE` (now "Warm Off-White") but changes everything else. niha's product UI may intentionally diverge (decision D-01), but its brand-derived values must be re-checked against this foundation.

## 7. Change log

Moved to `CHANGELOG.md` at the repo root. The 2026-11 history is preserved in `brand/_archive/2026-11-previous-identity/foundation/README.md`.
