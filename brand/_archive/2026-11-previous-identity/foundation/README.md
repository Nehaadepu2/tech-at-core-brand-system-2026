---
title: Brand foundation (start here for any design work)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, design-system, foundation, vig]
source: "brand/BRAND GUIDELINES UPDATED.pdf (2026 t.a.c Visual Identity Guidelines)"
---

# Brand Foundation

The design system for everything this repo produces: decks, the mini booklet, one-pagers, business cards, proposals, case studies, LinkedIn images and email signatures.

It is a one-time, complete read of the 2026 t.a.c Visual Identity Guidelines (VIG), plus the rules our GTM work needs on top of it. **Do not open the VIG PDF for routine design work.** Everything in it is here, in text, with reference images in `reference/`.

---

## 1. Read order

| # | File | Read it when |
|---|------|-------------|
| 1 | `README.md` (this file) | Always. The quick reference below covers most small jobs. |
| 2 | `design-rules.md` | Always, before shipping anything. MUST / NEVER list, review checklist, legacy assets. |
| 3 | `brand-design-system.md` | You need the "why" or the detail: brand model, logo, colour, type, icons, patterns, illustration. |
| 4 | `design-tokens.md` | You need an exact value: hex, CMYK, contrast, type sizes, spacing, radius, CSS variables. |
| 5 | `layout-patterns.md` | You are building a specific format: slide templates S-01 to S-12, booklet, one-pager, card, social. |
| 6 | `component-specifications.md` | You are building a part: stat tile, card, pill, QR block, footer, etc. (C-01 to C-17). |
| 7 | `print-and-production.md` | It is going to a printer or being exported. Preflight checklist. |
| 8 | `diagrams.md` | You are drawing architecture, a flow, a plan or a comparison. Fixed colour meanings, detail levels per persona, redaction. |
| 9 | `imagery.md` | You are using a photo, screenshot, illustration or stock/AI image. Redaction and consent rules. |
| - | `brand/adaptation.md` | You are tailoring for a persona, stage, sector or region: intensity levels 1-4 and what each allows. |
| - | `brand/artifacts/` | You are making a specific deliverable: catalogue of every artifact type (IDs, formats, word budgets) and per-family specs. |
| - | `reference/` | You need to see the logo, a pattern or the icon style. 13 PNG frames from the VIG. |

Provenance tags in every file: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG's pages, `[Repo]` decided for this repo.

---

## 2. Quick reference

### Colour

| | Name | Hex | Use |
|-|------|-----|-----|
| Primary | **Pine Teal** | `#0E3F3A` | Dominant brand colour, headings on light, dark pages |
| Primary | **Fresh Mint Green** | `#4EE796` | Accent. Display text on Pine Teal, highlights, pattern stripes |
| Secondary | Soft Sky | `#8DC7CE` | Fills, patterns, illustration |
| Secondary | Golden Apricot | `#EAB97E` | Fills, patterns, illustration (warmth) |
| Secondary | Sage Mist | `#ABDBA7` | Fills, patterns, illustration |
| Secondary | Lavender Haze | `#BEB2DD` | Fills, patterns, illustration |
| Secondary | Earth Walnut | `#604827` | Eyebrow labels, grounding accents |
| Neutral | Canvas | `#F4F0ED` | Default light page |
| Neutral | Cream | `#F4EBDF` | Warm light page |
| Neutral | Mint Tint | `#E7F6E6` | Light highlight page |
| Neutral | Ink | `#1E1C1A` | Strong text, print body |
| Neutral | Slate | `#5D5D5D` | Body text on screen |

**Contrast in one line:** Mint text only on Pine Teal (7.4:1). Never Mint or white text on light or pastel (1.1-2.0:1). Text on secondaries is Pine Teal or Ink.

### Type

| Use | Font | Weight |
|-----|------|--------|
| Display, headings, labels, numbers | **Geist** | 600-900 |
| Body, long text | **Manrope** | 400 (500/700 for emphasis) |

Both free on Google Fonts. Slide body 24 px (min 20). Print body 9-10 pt (min 8.5). Social min 32 px on 1080 wide.

### Logo

- Logomark: lowercase `t` in a rounded tile. Dark version (Pine Teal `t` on white) for light backgrounds, light version (white `t` on Pine Teal) for dark.
- Horizontal: tile + `tech.at.core` wordmark, optional `TECH THAT FEELS HUMAN` tagline.
- Clearspace: 1/3 of mark width (mark), 1/2 of mark height (horizontal). Min size: 10 mm print, 45 px digital.
- Never recolour, outline, glow, rotate, stretch, re-arrange, or place the teal tile on teal or green.

### Graphic language

- **Brand moment:** one per surface at intensity 2+ (`brand-design-system.md` 9). Motifs M1 bend, M2 S-curve, M3 stadium loops (the fingerprint), M4 oval, M5 ring, M6 sparkles.
- **Core Flow** pattern: parallel rounded stripes (Soft Sky, Golden Apricot, Fresh Mint, Lavender Haze, Sage Mist) in bends and pill loops, cropped off edges. Hero (100%, covers), Ambient (5-10%, backgrounds), Focus (cropped shapes, emphasis).
- **Ghost `t`:** the logomark letter, huge, cropped off an edge.
- **Line icons**, one stroke weight, 16 px grid origin. Lucide as the stand-in library.
- **Diagrams** with fixed colour meanings: Pine Teal = what we build, Mint = AI, Apricot = human step, Sky = data, Lavender = governance, Sage = outcome, white = external (`diagrams.md`).
- **Eyebrow labels** in Earth Walnut caps above titles. **Pills** in Pine Teal with Mint text.

### Intensity (how much brand to use)

1 Sober (legal, security, procurement) · 2 Professional (proposals, case studies) · 3 Expressive (first meetings, booklet, LinkedIn) · 4 Playful (culture, hiring only). Set it in the frontmatter `intensity:` field; what each level allows is in `brand/adaptation.md`.

### The page system

Light Canvas pages by default, Pine Teal for covers, dividers and closings, full-bleed Fresh Mint for an agenda. 64 px margins on a 1920 x 1080 slide. Text left, visuals right, never centred body text. Footer: `t.a.c {name}. {year}` left, page number right.

### Name

`tech.at.core` in logos and formal first mentions. `t.a.c` in running text. Tagline: *Tech That Feels Human*. GTM line: always pulled from `positioning/one-liner.md` (`{one-liner}`), never typed into brand files.

---

## 3. What this foundation is for (and not for)

**For:** buyer-facing collateral in this repo (`slide-db/`, `pitches/`, `proof/`, `content/`, `brand/templates/`, print kits from `playbooks/event-attendance.md`).

**Not for:**
- Words. Voice and tone live in `brand/voice-and-tone.md` (planned, see `map.md`). Claims live in `positioning/` and `proof/`.
- niha product UI. That has its own foundation in the niha platform repo (`ux/foundation/`). See section 6 for a drift note.

---

## 4. Gaps (things the VIG does not provide)

The full build-out (artifact specs, adaptation rules, templates, rollout) is planned and tracked in `brand/design-system-plan.md`.

Ask the designer for these. Until they arrive, the `[Repo]` defaults in the foundation apply.

| # | Gap | Impact | Interim rule |
|---|-----|--------|--------------|
| 1 | **Master logo files** (SVG/PDF, all versions) | Print and templates | Interim files extracted unchanged from the VIG PDF in `brand/logos/interim/` (marks fully vector; horizontal lockups for Pine Teal backgrounds only). Masters still requested. |
| 2 | **Horizontal logotype on light backgrounds** (only the reversed version is shown) | Covers on Canvas, letterheads | Pine Teal tile, white `t`, Pine Teal wordmark, pending confirmation |
| 3 | **Official CMYK and Pantone values** | Print colour accuracy, especially Fresh Mint (out of gamut) | Provisional CMYK in `design-tokens.md`; hard proof before first run |
| 4 | **Pattern master files** (Core Flow Hero, Ambient, Focus) | Covers, booklet, social | Interim vector files extracted unchanged from the VIG in `brand/patterns/interim/`; motifs M1-M6 named in `brand-design-system.md` 6.2. Masters still requested |
| 5 | **Heavy weights in the type spec** (VIG lists X-Light to Medium but uses Bold/Black) | Headings | Follow the VIG's practice: Geist 600-900 for headings and display |
| 6 | **Photography guidance** | Case studies, social, booklet back cover | Covered by `imagery.md` (`[Repo]`); designer may refine |
| 7 | **Icon library** | All artifacts | Lucide, 1.5 px stroke on 24 px |
| 8 | **Master slide template** (PowerPoint master or HTML, per D-02 pilot) in the new identity | Every deck | Build from S-01 to S-12 in `layout-patterns.md`, file in `brand/templates/` |

---

## 5. Conflicts found and resolved

| # | Conflict | Resolution |
|---|----------|-----------|
| 1 | Repo docs said "deep teal base, warm amber accent" (`context.md`, `map.md`, `playbooks/event-attendance.md`, `slide-db/decks/mini-booklet.md`). The updated VIG makes **Fresh Mint Green** the primary accent; Golden Apricot (the nearest "amber") is a secondary. | The VIG wins. References updated to "Pine Teal base, Fresh Mint accent". |
| 2 | `slide-db/decks/mini-booklet.md` pointed at `brand/guidelines.md`, which does not exist. | Points to `brand/foundation/` now. `map.md` updated. |
| 3 | The old brochure and master deck use the legacy blue identity (royal blue, Nunito / Poppins, outlined blue `t`). | Archived in `_archive/legacy-collateral/`. Design side covered in `design-rules.md` section 4. |

## 6. Drift note: niha platform foundation

The niha platform's `ux/foundation/brand-design-system.md` (April 2026) was derived from an **earlier** VIG: Clash Display + Manrope, with Tea Green `#BFE6C7`, Sunflower Gold `#F4D68D`, Bark Brown and Parchment `#F4F1EE`. The updated VIG used here replaces Clash Display with **Geist**, adds **Fresh Mint `#4EE796`** as a primary, and has a different secondary set. Pine Teal `#0E3F3A`, Earth/Bark Walnut `#604827` and Carbon/Ink `#1E1C1A` are unchanged. niha's product UI may intentionally diverge, but its brand-derived values should be re-checked against the updated VIG.

## 7. Change log

| Date | Change |
|------|--------|
| 2026-11-15 | Foundation created from `BRAND GUIDELINES UPDATED.pdf` (2026 VIG). |
| 2026-11-15 | Precision standard: MUST 0 and section 7 in `design-rules.md` (alignment, repeats, safe zones, clearance, line breaks, optical correction, method), rule 9.1.12, preflight item, `check_layout.py` tool; folio moved inside the cutting-safe zone. |
| 2026-11-15 | Colour restraint (hard rule 9.1.9: secondary colours only in patterns and illustrations, one Fresh Mint accent), plain-words rule 9.1.10 (no jargon, no "not slides"), diagrams default monochrome, C-09 AI-step accent; booklet pages 2, 3, 5, 6 and the one-pager reworked to match. |
| 2026-11-15 | Event one-pager redesign (A-R07): front M1 arching through the header, back M3 loops framing the waitlist QR, actor-coloured steps; rule 9.1.1 clarified to one graphic moment per surface. |
| 2026-11-15 | Booklet redesign: spreads, dark rhythm, brand moment per page (reference table in `layout-patterns.md` 3.1); folio and blind-folio rules (C-13); actor-coloured steps and outcome chips (C-09); expression rules 8-10 and opaque cards over motifs (`brand-design-system.md` 6.3, 9). |
| 2026-11-15 | Brand expression: Core Flow patterns extracted from the VIG (`brand/patterns/interim/`), motif catalogue M1-M6 and pattern usage rules (`brand-design-system.md` 6.1-6.3), new section 9 on brand expression, MUST 14 / NEVER 14, adaptation rows for Core Flow on Pine Teal and QR-in-loops, business card raised to intensity 3 with the M1/M3 design. |
| 2026-11-15 | Tooling: `design-tokens.md` is canonical (D-M10), `tokens.css` generated and checked; `walnut-10` added to the CSS block; tool references moved to Microsoft 365 + HTML (D-M11); fonts in `brand/typography/files/`. |
| 2026-11-15 | Phase 2: template variants S-01b and S-02b (intensity 2) added; email signature moved to `brand/artifacts/email.md`; slide 20 px minimum now lists its two 16 px exceptions; export matrix gained documents, case study, event post and landing page rows (file names now live only there). |
| 2026-11-15 | Phase 1: added `diagrams.md`, `imagery.md` (illustration and photography moved out of `brand-design-system.md`), accessibility section 6 and new MUST/NEVER items in `design-rules.md`; `brand/adaptation.md` created. |
| 2026-11-15 | Phase 0: format registry moved to `brand/artifacts/README.md`; positioning line and word budgets no longer hardcoded (now referenced from `positioning/` and `brand/artifacts/`); card finish moved to `brand/artifacts/print.md`. |
