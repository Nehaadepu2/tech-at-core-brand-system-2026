---
title: Design tokens
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, tokens, color, typography, spacing, contrast, opacity, radius]
source: "brand/tac-vig-2026-12.pdf (t.a.c Visual Identity Guidelines 2026, December edition)"
---

# Design Tokens

The numbers. Every colour, size, space, radius and opacity used in t.a.c work comes from this file. If you need a value that is not here, add it here first (with its provenance tag and status), then use it.

This file is the **canonical token source** (decision D-M10). `brand/templates/html/build_tokens.py` reads it and generates:

- `brand/templates/html/tokens.css` (CSS custom properties for every HTML template)
- `brand/tokens/*.json` (machine-readable tokens for code, Figma plugins and AI agents)

`build_tokens.py --check` fails if the tables, the CSS block and the JSON blocks in section 10 disagree. Never edit the generated files by hand.

**Provenance tags** (same as every foundation file):

| Tag | Meaning |
|-----|---------|
| `[VIG]` | Stated in the 2026-12 VIG. Do not change without a new VIG. |
| `[Measured]` | Not stated, but measured from the VIG's own pages (vector geometry or pixel sampling on its 1920 x 1080 frames). House default until the designer confirms. |
| `[Repo]` | A decision made for this repo's work. Not in the VIG. The repo owner can change it. |

**Status** (every token in the JSON carries one): `approved` (VIG), `measured`, `repo`, `needs-confirmation`. Open questions are numbered `N-xx` and tracked in `NEEDS_CONFIRMATION.md` at the repo root.

Two tiers, as before:

1. **Primitives:** raw values (`color.forest-green = #00943C`).
2. **Roles:** what a value is for (`text.body = color.charcoal`). Artifacts reference roles, so a palette change touches one line.

---

## 1. Colour primitives

### 1.1 Brand palette `[VIG]`

The complete approved palette. Eight colours, nothing else.

| Token | Name | Hex | RGB | Class |
|-------|------|-----|-----|-------|
| `color.forest-green` | Forest Green | `#00943C` | 0, 148, 60 | Primary |
| `color.pine-green` | Pine Green | `#064B32` | 6, 75, 50 | Primary |
| `color.mint-green` | Mint Green | `#4EE796` | 78, 231, 150 | Secondary |
| `color.soft-mint` | Soft Mint | `#E9FFEF` | 233, 255, 239 | Secondary |
| `color.pure-white` | Pure White | `#FFFFFF` | 255, 255, 255 | Secondary |
| `color.warm-off-white` | Warm Off-White | `#F4F1EE` | 244, 241, 238 | Secondary |
| `color.charcoal` | Charcoal | `#252525` | 37, 37, 37 | Secondary |
| `color.graphite-grey` | Graphite Grey | `#686868` | 104, 104, 104 | Secondary |

RGB values are computed from the hex values the VIG states (exact conversion, not an estimate).

### 1.2 Values seen in the VIG that are NOT tokens `[Measured]`

The VIG file itself renders a few colours that are not in its palette. They are recorded here so nobody samples them from the PDF and starts using them. **Do not use them.** Use the mapped token instead.

| Seen in the VIG | Where | Use instead | Open question |
|-----------------|-------|-------------|---------------|
| `#080809` near-black | Some headings on light pages; full-bleed dark pages (core values, imagery, merchandise divider) | `color.charcoal` | N-05 |
| `#1E1C1A` | Icon strokes and small labels | `color.charcoal` | N-05 |
| `#0A0A0A` to `#082414` radial gradient | Cover page only | `color.pine-green` or `color.charcoal` (no gradients) | N-06 |
| `#F6FFF8`, `#FAFFFB` | Page backgrounds of some application and contents pages | `color.soft-mint` or `color.pure-white` | N-05 |
| `#0E3F3A` at 14% | Row rules in the typography hierarchy table (a leftover from the superseded palette) | `border.default` (section 2) | N-07 |
| `#D2D2D2` | Hairline drawn around the white logo tile on the logo page (presentation only) | None (the tile has no outline) | N-08 |

### 1.3 Tints

**No tints are approved.** The VIG creates lighter and softer effects with opacity on approved colours (section 7), not with new mixed colours. The previous identity's tint ladder (`pine-teal-05` etc.) is deprecated. If a layout needs a subtle fill, use `color.soft-mint` or `color.warm-off-white`.

### 1.4 CMYK and Pantone

**The VIG gives no CMYK or Pantone values (N-01).** This file therefore lists none; a mathematical conversion is not a reliable print value and must not be used as one.

Until the designer supplies official values:

- Ask the printer to convert from the hex values with their profile and pull a hard proof (`print-and-production.md` section 2).
- Expect **Mint Green `#4EE796`** to print duller: it is outside common CMYK gamuts.
- Approve **Forest Green** and **Pine Green** side by side on the actual paper; both shift on uncoated stock.
- Record the approved values here, with `[VIG]` if the designer supplies them.

---

## 2. Colour roles `[Repo]`, derived from how the VIG uses colour

| Role token | On light surfaces | On dark surfaces (Pine Green, Charcoal) | On Forest Green |
|------------|-------------------|-----------------------------------------|-----------------|
| `surface.page` | `pure-white` | `pine-green` | n/a |
| `surface.page-soft` | `soft-mint` | n/a | n/a |
| `surface.page-warm` | `warm-off-white` | n/a | n/a |
| `surface.brand` | `forest-green` | n/a | n/a |
| `surface.inverse` | `pine-green` | `pure-white` | n/a |
| `surface.neutral-dark` | `charcoal` | n/a | n/a |
| `surface.card` | `pure-white` (on Soft Mint or Warm Off-White pages), `soft-mint` (on white pages) | n/a | n/a |
| `text.display` | `charcoal` | `soft-mint` or `pure-white` | `soft-mint` or `pure-white` |
| `text.display-accent` | `forest-green` (large text only, see 3) | `forest-green` (display size only) or `mint-green` | not used |
| `text.heading` | `charcoal` (or `pine-green`) | `pure-white` | `pure-white` |
| `text.body` | `charcoal` | `pure-white` or `soft-mint` | `pure-white` (large text only, see 3) |
| `text.muted` | `graphite-grey` | `soft-mint` | not used |
| `text.eyebrow` | `charcoal` | `soft-mint` | `soft-mint` |
| `text.link` | `pine-green`, underlined | `mint-green`, underlined | `pure-white`, underlined |
| `accent.primary` | `forest-green` | `mint-green` | `soft-mint` |
| `accent.number` (section numbers, list numbers) | `forest-green` | `mint-green` | `soft-mint` |
| `border.default` | `graphite-grey` at `opacity.rule` (40%), 2 px | `soft-mint` at `opacity.rule` (40%), 1 px | `soft-mint` at `opacity.rule` (40%), 1 px |
| `icon.default` | `charcoal` | `pure-white` | `pure-white` |
| `pattern.line` | `forest-green` | `soft-mint` at `opacity.pattern-on-dark` | `mint-green` at `opacity.pattern-on-dark` |

The `[Measured]` sources for these roles are listed per colour in `brand/elements/colour/`.

---

## 3. Contrast (WCAG 2.x, computed)

Ratios for text on background, computed from the hex values. AA needs **4.5** for body text and **3.0** for large text (24 px+ regular, or 18.66 px+ bold; 18 pt / 14 pt bold in print).

| Text \ Background | Forest Green | Pine Green | Mint Green | Soft Mint | Pure White | Warm Off-White | Charcoal | Graphite Grey |
|-------------------|------|------|------|------|------|------|------|------|
| **Forest Green** | - | 2.57 | 2.49 | 3.78 | 3.96 | 3.52 | 3.87 | 1.41 |
| **Pine Green** | 2.57 | - | 6.40 | 9.71 | 10.19 | 9.06 | 1.50 | 1.83 |
| **Mint Green** | 2.49 | 6.40 | - | 1.52 | 1.59 | 1.41 | 9.63 | 3.50 |
| **Soft Mint** | 3.78 | 9.71 | 1.52 | - | 1.05 | 1.07 | 14.61 | 5.31 |
| **Pure White** | 3.96 | 10.19 | 1.59 | 1.05 | - | 1.13 | 15.33 | 5.57 |
| **Warm Off-White** | 3.52 | 9.06 | 1.41 | 1.07 | 1.13 | - | 13.62 | 4.95 |
| **Charcoal** | 3.87 | 1.50 | 9.63 | 14.61 | 15.33 | 13.62 | - | 2.75 |
| **Graphite Grey** | 1.41 | 1.83 | 3.50 | 5.31 | 5.57 | 4.95 | 2.75 | - |

What this means:

1. **Forest Green is a large-text colour.** On white it reaches 3.96: fine for display headlines, section numbers, H1-H3 and bold labels at 24 px+, never for body text. The VIG uses it exactly like this (two-tone display headlines, section numbers, "HR Manager" signature label).
2. **White text on Forest Green is large text only** (3.96). Headlines, logos and buttons with 20 px+ medium or bold text pass as large text only at 24 px+ regular or 18.66 px+ bold. Small print (URLs, handles) on Forest Green needs to be at least 18.66 px bold, or move to Pine Green or Charcoal (N-09).
3. **Mint Green never carries text on light backgrounds** (1.41-1.59). It is a fill (pills, highlights) or text on Pine Green (6.40) and Charcoal (9.63).
4. **Soft Mint, Pure White and Warm Off-White never carry text on each other** (1.05-1.13).
5. **Graphite Grey is for supporting text on light surfaces only** (4.95-5.57). Never on Mint Green, Forest Green, Pine Green or Charcoal.
6. The safest text pairs: Charcoal on Pure White (15.33), Charcoal on Soft Mint (14.61), Soft Mint on Charcoal (14.61), Pine Green on Pure White (10.19), Soft Mint on Pine Green (9.71), Charcoal on Mint Green (9.63).

---

## 4. Typography

### 4.1 Families `[VIG]`

```
font.display = "Geist", "Inter", "Helvetica Neue", Arial, sans-serif
font.body    = "Manrope", "Inter", "Helvetica Neue", Arial, sans-serif
font.mono    = "Geist Mono", "JetBrains Mono", Menlo, monospace   [Repo]
```

Geist is the primary typeface (headings, display, interface, presentations, marketing). Manrope is the secondary typeface (longer content, body text). Fallbacks are `[Repo]`. Geist Mono is `[Repo]`, for code and technical identifiers only.

### 4.2 Weights

| Token | Value | Source |
|-------|-------|--------|
| `weight.x-light` | 200 | `[VIG]` specimen "X-Light" (mapped to ExtraLight 200, N-10) |
| `weight.light` | 300 | `[VIG]` specimen |
| `weight.regular` | 400 | `[VIG]` specimen and hierarchy (body) |
| `weight.medium` | 500 | `[VIG]` specimen |
| `weight.semibold` | 600 | `[Repo]` labels and buttons (N-11) |
| `weight.bold` | 700 | `[VIG]` hierarchy (H2-H5) |
| `weight.extrabold` | 800 | `[VIG]` hierarchy (Display, H1) |

Light and X-Light only at 36 px / 24 pt and above `[Repo]`.

### 4.3 VIG type hierarchy (px) `[VIG]`

The VIG's own hierarchy table. Sizes are px; line height is px. This is the master scale for web, UI and the 1920 x 1080 slide canvas.

| Token | Role | Font | Size / line height | Weight |
|-------|------|------|--------------------|--------|
| `type.display` | Display / Hero | Geist | 120 / 120 | 800 |
| `type.h1` | H1, page title | Geist | 72 / 72 | 800 |
| `type.h2` | H2, section title | Geist | 54 / 54 | 700 |
| `type.h3` | H3, subsection | Geist | 32 / 32 | 700 |
| `type.h4` | H4, component title | Geist | 24 / 24 | 700 |
| `type.h5` | H5, card heading | Geist | 20 / 20 | 700 |
| `type.body-lg` | Body Large | Manrope | 20 / 27 | 400 |
| `type.body` | Body Regular | Manrope | 16 / 24 | 400 |
| `type.body-sm` | Body Small | Manrope | 14 / 21 | 400 |

Notes:

- Heading line height is 1.0 in the VIG. For headings that wrap to two or more lines in running layouts, `[Repo]` allows up to 1.1 to avoid colliding ascenders and descenders (N-12).
- Letter spacing is not specified in the VIG (N-13). `[Measured]` display caps in the VIG are set tight (about -2%); everything else at 0.

### 4.4 Supporting roles `[Repo]` (not in the VIG hierarchy, N-11)

| Token | Role | Font | Size / line height | Weight | Case and tracking |
|-------|------|------|--------------------|--------|-------------------|
| `type.eyebrow` | Section label above a title | Geist | 16 / 20 | 600 | UPPER, +4% `[Measured]` size from VIG pages |
| `type.caption` | Captions, footnotes, image credits | Manrope | 14 / 20 | 400 | Sentence |
| `type.label` | Form labels, table headers, tags | Geist | 14 / 18 | 600 | Sentence |
| `type.button` | Buttons and pill links | Manrope | 16 / 20 | 500 | Sentence (`[Measured]` from the social posts) |
| `type.footer` | Running footer | Manrope | 20 / 24 | 400, year 600 | Sentence (`[Measured]` from VIG pages) |
| `type.section-number` | Big section numbers on dividers | Geist | 300 / 300 | 800 | Numerals (`[Measured]`) |
| `type.mega` | Cover display on the 1920 canvas | Geist | 200 / 180 | 800 | UPPER (`[Measured]` VIG cover and dividers) |

### 4.5 Slide scale (16:9, 1920 x 1080 px canvas) `[Measured]`

Measured from the VIG, which is itself built on 1920 x 1080 frames. In PowerPoint widescreen (13.333 x 7.5 in), 1 px = 0.5 pt. In HTML, use px as-is.

| Token | Font | Size / line height | Weight | Example in VIG |
|-------|------|--------------------|--------|----------------|
| `slide.mega` | Geist | 200 / 180 | 800 | "VISUAL IDENTITY GUIDELINES", "BRAND MODEL." |
| `slide.section-number` | Geist | 300 / 300 | 800 | "01" to "09" on dividers |
| `slide.h1` | Geist | 72 / 72 | 800 | "Core values", "Tech that feels human." |
| `slide.h2` | Geist | 54 / 54 | 700 | "Primary Logotype", "Core Flow Hero" |
| `slide.h3` | Geist | 44 / 48 | 700 | Core value names |
| `slide.h4` | Geist | 36 / 40 | 700 | Supporting pattern names |
| `slide.subhead` | Geist | 24 / 32 | 700 | "Clearspace", "Smallest size use" |
| `slide.body` | Manrope | 24 / 36 | 400 | Paragraph text |
| `slide.body-sm` | Manrope | 20 / 30 | 400 | Card body, captions |
| `slide.eyebrow` | Geist | 16 / 20 | 600 | "LOGO", "COLORS" |
| `slide.footer` | Manrope | 20 / 24 | 400 (year 600) | "t.a.c Visual Identity Guidelines. 2026" |
| `slide.page-number` | Manrope | 24 / 24 | 400 | Bottom-right page number |

`[Repo]` **Minimum on a slide: 20 px.** Exceptions at 16 px: diagram connector labels and table footnotes.

### 4.6 Print scale (pt) `[Repo]`

| Token | A4 document / letterhead | A6 booklet | Business card | Font / weight |
|-------|--------------------------|------------|---------------|---------------|
| `print.display` | 36-48 | 24-30 | n/a | Geist 800 |
| `print.h1` | 24 | 16 | 10 (name) | Geist 800 |
| `print.h2` | 14 | 11 | n/a | Geist 700 |
| `print.body` | 10 / 14 leading | 9 / 12.5 leading | 7.5 | Manrope 400 |
| `print.caption` | 8 | 7.5 | 6.5 | Manrope 500 |
| `print.eyebrow` | 8, tracked +6% | 7, tracked +6% | 6.5 | Geist 600 UPPER |

Hard floors: **body never below 8.5 pt** (booklet, documents), **nothing below 6.5 pt**, **no Light weights below 14 pt**.

### 4.7 Screen and social scale (px) `[Repo]`

Web and UI use the VIG hierarchy (4.3) directly. Social images are viewed on phones at a third of their size, so they get their own floor:

| Token | Size / line height | Font / weight |
|-------|--------------------|---------------|
| `social.display` | 96-120 / 1.0 | Geist 700-800 |
| `social.h1` | 64 / 1.05 | Geist 700 |
| `social.body` | 32 / 1.35 | Manrope 400 |
| `social.label` | 28 / 1.2 | Manrope 500 |

On a 1080 px wide social image, the smallest text is **28 px** (labels, handles) and body text is at least **32 px**.

---

## 5. Spacing

### 5.1 Screen and slide spacing `[Repo]`, base 8

| Token | px |
|-------|----|
| `space.1` | 4 |
| `space.2` | 8 |
| `space.3` | 16 |
| `space.4` | 24 |
| `space.5` | 32 |
| `space.6` | 48 |
| `space.7` | 64 |
| `space.8` | 96 |
| `space.9` | 128 |

### 5.2 Slide frame `[Measured]` (1920 x 1080)

| Token | Value |
|-------|-------|
| `slide.margin-x` | 64 px left and right |
| `slide.margin-top` | 64 px to the eyebrow top |
| `slide.eyebrow-to-title` | 64 px (eyebrow top 64, title top about 145) |
| `slide.title-to-body` | 40 px |
| `slide.footer-top` | 988 px from the top (footer text), page number right-aligned to the 64 px margin |
| `slide.text-column-max` | 840 px (left text column; the VIG's body copy never runs wider) |
| `slide.visual-column-x` | 960 px (right half starts at the centre line on most VIG content pages) |

### 5.3 Print spacing `[Repo]`, base mm

| Token | mm |
|-------|----|
| `print.bleed` | 3 |
| `print.safe-small` | 5 (business card, A6, ID card) |
| `print.safe-large` | 12 (A4 / Letter) |
| `print.gutter` | 4 (A6), 6 (A4) |
| `print.space-unit` | 2 (multiples: 2, 4, 6, 8, 12, 16) |

---

## 6. Shape

| Token | Value | Source |
|-------|-------|--------|
| `radius.logo-tile` | 6.9% of the tile width (22 px on a 320 px tile). Do not redraw: use the logo files. | `[Measured]` |
| `radius.card` | 24 px on a 1920 slide / 4 mm in print | `[Measured]` VIG panels and pattern frames (about 16-24 px) |
| `radius.frame` | 16 px / 3 mm | `[Measured]` supporting-pattern frames, social mock-ups |
| `radius.pill` | 999 px (fully round) | `[Measured]` "Tech Talks" tag, "Register Now" and "Apply Now" buttons |
| `stroke.rule` | 2 px on light, 1 px on dark | `[Measured]` contents page, imagery list, social posts |
| `stroke.pattern` | About 2.5-3 px on a 1920 px wide frame (about 0.14% of frame width); rounded ends | `[Measured]` Core Flow Hero |
| `stroke.icon` | About 1/16 of the icon size (1 px at 16 px, 1.5 px at 24 px) | `[Measured]` icon set (N-14) |

No drop shadows, gradients, bevels or glows anywhere `[Repo]`. The VIG is flat colour, line and photography.

---

## 7. Opacity

| Token | Value | Use | Source |
|-------|-------|-----|--------|
| `opacity.pattern-hero` | 100% | Core Flow Hero | `[VIG]` |
| `opacity.pattern-ambient` | 10-15% | Core Flow Ambient behind content | `[VIG]` |
| `opacity.pattern-on-dark` | 30% | Core Flow lines on Pine Green (Soft Mint lines) and Forest Green (Mint Green lines) | `[Measured]` tagline page, letterhead header |
| `opacity.rule` | 40% | Divider rules (`border.default`) | `[Measured]` contents page, imagery list |

---

## 8. Data visualisation `[Repo]`

The 2026-12 palette is green-led, so charts use **one hue family plus neutrals**, and labels carry the meaning:

| Order | Light background | Dark (Pine Green) background |
|-------|------------------|------------------------------|
| 1 (the series that matters) | Forest Green | Mint Green |
| 2 | Pine Green | Soft Mint |
| 3 | Mint Green | Pure White |
| 4 | Graphite Grey | Graphite Grey (lines only) |

- Max 4 series. More than that is a table.
- Gridlines `border.default`. Axis labels Graphite Grey, Manrope.
- Label directly on the chart; never rely on colour alone (`design-rules.md` section 6).
- Mint Green bars on white need a Pine Green outline or direct labels (1.59 contrast against white).

---

## 9. Logo and layout tokens

| Token | Value | Source |
|-------|-------|--------|
| `logo.mark.clearspace` | 1/3 of the logomark width, all sides | `[VIG]` |
| `logo.mark.min-print` | 10 mm (0.4 in) wide | `[VIG]` |
| `logo.mark.min-digital` | 45 px wide | `[VIG]` |
| `logo.mark.aspect` | 0.822 (width / height of the standalone mark) | `[Measured]` |
| `logo.horizontal.clearspace` | 1/2 of the logomark height (X), all sides | `[VIG]` |
| `logo.horizontal.min-print` | 10 mm (0.4 in) wide | `[VIG]` as printed; likely an error (N-02) |
| `logo.horizontal.min-digital` | 120 px wide | `[VIG]` |
| `logo.horizontal.aspect` | 6.53 (width / height) | `[Measured]` |
| `grid.slide` | 12 columns, 64 px margins, 32 px gutters | `[Repo]` (margins `[Measured]`) |
| `grid.web` | 12 columns; max content width 1200 px; gutters 24 px (desktop), 16 px (mobile); margins 64 / 32 / 20 px (desktop / tablet / mobile) | `[Repo]` (N-15) |
| `grid.social` | 1080 x 1350 (4:5) default; 72 px margins | `[Repo]` (4:5 `[Measured]` from the VIG social posts) |
| `grid.a4` | 12 columns, 20 mm margins, 6 mm gutters | `[Repo]` |

---

## 10. Machine-readable block

For HTML templates, AI-generated artifacts and code. `build_tokens.py` copies the CSS block into `brand/templates/html/tokens.css` and each JSON block into `brand/tokens/<name>.json`. Edit here, then run `python3 brand/templates/html/build_tokens.py`.

```css
:root {
  /* brand palette  [VIG] */
  --tac-forest-green: #00943C;
  --tac-pine-green: #064B32;
  --tac-mint-green: #4EE796;
  --tac-soft-mint: #E9FFEF;
  --tac-pure-white: #FFFFFF;
  --tac-warm-off-white: #F4F1EE;
  --tac-charcoal: #252525;
  --tac-graphite-grey: #686868;
  /* roles  [Repo] */
  --tac-surface-page: var(--tac-pure-white);
  --tac-surface-page-soft: var(--tac-soft-mint);
  --tac-surface-page-warm: var(--tac-warm-off-white);
  --tac-surface-brand: var(--tac-forest-green);
  --tac-surface-inverse: var(--tac-pine-green);
  --tac-surface-neutral-dark: var(--tac-charcoal);
  --tac-text-display: var(--tac-charcoal);
  --tac-text-display-accent: var(--tac-forest-green);
  --tac-text-heading: var(--tac-charcoal);
  --tac-text-body: var(--tac-charcoal);
  --tac-text-muted: var(--tac-graphite-grey);
  --tac-text-on-dark: var(--tac-pure-white);
  --tac-text-on-dark-soft: var(--tac-soft-mint);
  --tac-accent-primary: var(--tac-forest-green);
  --tac-accent-on-dark: var(--tac-mint-green);
  --tac-icon-default: var(--tac-charcoal);
  --tac-border: rgb(104 104 104 / 0.4);
  --tac-border-on-dark: rgb(233 255 239 / 0.4);
  /* opacity */
  --tac-opacity-pattern-hero: 1;
  --tac-opacity-pattern-ambient: 0.12;
  --tac-opacity-pattern-on-dark: 0.3;
  --tac-opacity-rule: 0.4;
  /* type */
  --tac-font-display: "Geist", "Inter", "Helvetica Neue", Arial, sans-serif;
  --tac-font-body: "Manrope", "Inter", "Helvetica Neue", Arial, sans-serif;
  --tac-font-mono: "Geist Mono", "JetBrains Mono", Menlo, monospace;
  --tac-type-display: 800 120px/120px var(--tac-font-display);
  --tac-type-h1: 800 72px/72px var(--tac-font-display);
  --tac-type-h2: 700 54px/54px var(--tac-font-display);
  --tac-type-h3: 700 32px/32px var(--tac-font-display);
  --tac-type-h4: 700 24px/24px var(--tac-font-display);
  --tac-type-h5: 700 20px/20px var(--tac-font-display);
  --tac-type-body-lg: 400 20px/27px var(--tac-font-body);
  --tac-type-body: 400 16px/24px var(--tac-font-body);
  --tac-type-body-sm: 400 14px/21px var(--tac-font-body);
  /* shape */
  --tac-radius-card: 24px;
  --tac-radius-frame: 16px;
  --tac-radius-pill: 999px;
  /* spacing */
  --tac-space-1: 4px;
  --tac-space-2: 8px;
  --tac-space-3: 16px;
  --tac-space-4: 24px;
  --tac-space-5: 32px;
  --tac-space-6: 48px;
  --tac-space-7: 64px;
  --tac-space-8: 96px;
  --tac-space-9: 128px;
}
```

```json colors
{
  "$schema": "https://design-tokens.github.io/community-group/format/",
  "$description": "t.a.c colour tokens. Generated from brand/foundation/design-tokens.md. Do not edit.",
  "color": {
    "forest-green":   { "$type": "color", "$value": "#00943C", "$description": "Primary. Growth, progress, forward-thinking innovation.", "rgb": [0, 148, 60],    "class": "primary",   "status": "approved", "source": "VIG p.6" },
    "pine-green":     { "$type": "color", "$value": "#064B32", "$description": "Primary. Stability, clarity, grounded thinking.",           "rgb": [6, 75, 50],     "class": "primary",   "status": "approved", "source": "VIG p.6" },
    "mint-green":     { "$type": "color", "$value": "#4EE796", "$description": "Secondary. Vibrancy and energy; progress, creativity.",     "rgb": [78, 231, 150],  "class": "secondary", "status": "approved", "source": "VIG p.7" },
    "soft-mint":      { "$type": "color", "$value": "#E9FFEF", "$description": "Secondary. Light, calming; clarity and approachability.",   "rgb": [233, 255, 239], "class": "secondary", "status": "approved", "source": "VIG p.7" },
    "pure-white":     { "$type": "color", "$value": "#FFFFFF", "$description": "Secondary. Clean, open space.",                             "rgb": [255, 255, 255], "class": "secondary", "status": "approved", "source": "VIG p.7" },
    "warm-off-white": { "$type": "color", "$value": "#F4F1EE", "$description": "Secondary. Clean, open space with warmth.",                  "rgb": [244, 241, 238], "class": "secondary", "status": "approved", "source": "VIG p.7" },
    "charcoal":       { "$type": "color", "$value": "#252525", "$description": "Secondary. Depth and contrast.",                            "rgb": [37, 37, 37],    "class": "secondary", "status": "approved", "source": "VIG p.7" },
    "graphite-grey":  { "$type": "color", "$value": "#686868", "$description": "Secondary. Balanced neutral for supporting text, icons and details.", "rgb": [104, 104, 104], "class": "secondary", "status": "approved", "source": "VIG p.7" }
  },
  "cmyk": { "status": "needs-confirmation", "question": "N-01", "$description": "Not supplied by the VIG. Do not derive." },
  "role": {
    "surface-page":         { "$type": "color", "$value": "{color.pure-white}",     "status": "repo" },
    "surface-page-soft":    { "$type": "color", "$value": "{color.soft-mint}",      "status": "repo" },
    "surface-page-warm":    { "$type": "color", "$value": "{color.warm-off-white}", "status": "repo" },
    "surface-brand":        { "$type": "color", "$value": "{color.forest-green}",   "status": "repo" },
    "surface-inverse":      { "$type": "color", "$value": "{color.pine-green}",     "status": "repo" },
    "surface-neutral-dark": { "$type": "color", "$value": "{color.charcoal}",       "status": "repo" },
    "text-display":         { "$type": "color", "$value": "{color.charcoal}",       "status": "repo" },
    "text-display-accent":  { "$type": "color", "$value": "{color.forest-green}",   "status": "repo", "$description": "Large text only (3.96:1 on white)." },
    "text-heading":         { "$type": "color", "$value": "{color.charcoal}",       "status": "repo" },
    "text-body":            { "$type": "color", "$value": "{color.charcoal}",       "status": "repo" },
    "text-muted":           { "$type": "color", "$value": "{color.graphite-grey}",  "status": "repo" },
    "text-on-dark":         { "$type": "color", "$value": "{color.pure-white}",     "status": "repo" },
    "text-on-dark-soft":    { "$type": "color", "$value": "{color.soft-mint}",      "status": "repo" },
    "accent-primary":       { "$type": "color", "$value": "{color.forest-green}",   "status": "repo" },
    "accent-on-dark":       { "$type": "color", "$value": "{color.mint-green}",     "status": "repo" },
    "icon-default":         { "$type": "color", "$value": "{color.charcoal}",       "status": "repo" },
    "border":               { "$type": "color", "$value": "{color.graphite-grey}",  "opacity": 0.4, "status": "measured" },
    "border-on-dark":       { "$type": "color", "$value": "{color.soft-mint}",      "opacity": 0.4, "status": "measured" }
  },
  "not-tokens": {
    "$description": "Seen in the VIG file but not part of the palette. Never use. See design-tokens.md 1.2.",
    "values": ["#080809", "#1E1C1A", "#F6FFF8", "#FAFFFB", "#0E3F3A", "#D2D2D2"]
  }
}
```

```json contrast
{
  "$description": "WCAG 2.x contrast ratios, text colour first. Generated from design-tokens.md section 3.",
  "aa_body": 4.5,
  "aa_large": 3.0,
  "pairs": {
    "charcoal/pure-white": 15.33, "charcoal/soft-mint": 14.61, "charcoal/warm-off-white": 13.62, "charcoal/mint-green": 9.63, "charcoal/forest-green": 3.87,
    "pine-green/pure-white": 10.19, "pine-green/soft-mint": 9.71, "pine-green/warm-off-white": 9.06, "pine-green/mint-green": 6.40,
    "soft-mint/pine-green": 9.71, "soft-mint/charcoal": 14.61, "soft-mint/forest-green": 3.78,
    "pure-white/pine-green": 10.19, "pure-white/charcoal": 15.33, "pure-white/forest-green": 3.96, "pure-white/graphite-grey": 5.57,
    "mint-green/pine-green": 6.40, "mint-green/charcoal": 9.63, "mint-green/pure-white": 1.59,
    "forest-green/pure-white": 3.96, "forest-green/soft-mint": 3.78, "forest-green/warm-off-white": 3.52,
    "graphite-grey/pure-white": 5.57, "graphite-grey/soft-mint": 5.31, "graphite-grey/warm-off-white": 4.95
  }
}
```

```json typography
{
  "$description": "t.a.c typography tokens. Generated from design-tokens.md section 4. Do not edit.",
  "font": {
    "display": { "$type": "fontFamily", "$value": ["Geist", "Inter", "Helvetica Neue", "Arial", "sans-serif"], "status": "approved", "role": "Primary typeface" },
    "body":    { "$type": "fontFamily", "$value": ["Manrope", "Inter", "Helvetica Neue", "Arial", "sans-serif"], "status": "approved", "role": "Secondary typeface" },
    "mono":    { "$type": "fontFamily", "$value": ["Geist Mono", "JetBrains Mono", "Menlo", "monospace"], "status": "repo" }
  },
  "weight": {
    "x-light": { "$type": "fontWeight", "$value": 200, "status": "needs-confirmation", "question": "N-10" },
    "light": { "$type": "fontWeight", "$value": 300, "status": "approved" },
    "regular": { "$type": "fontWeight", "$value": 400, "status": "approved" },
    "medium": { "$type": "fontWeight", "$value": 500, "status": "approved" },
    "semibold": { "$type": "fontWeight", "$value": 600, "status": "repo", "question": "N-11" },
    "bold": { "$type": "fontWeight", "$value": 700, "status": "approved" },
    "extrabold": { "$type": "fontWeight", "$value": 800, "status": "approved" }
  },
  "scale": {
    "display": { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "120px", "lineHeight": "120px", "fontWeight": 800 }, "role": "Display / Hero", "status": "approved" },
    "h1":      { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "72px",  "lineHeight": "72px",  "fontWeight": 800 }, "role": "H1, page title", "status": "approved" },
    "h2":      { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "54px",  "lineHeight": "54px",  "fontWeight": 700 }, "role": "H2, section title", "status": "approved" },
    "h3":      { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "32px",  "lineHeight": "32px",  "fontWeight": 700 }, "role": "H3, subsection", "status": "approved" },
    "h4":      { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "24px",  "lineHeight": "24px",  "fontWeight": 700 }, "role": "H4, component title", "status": "approved" },
    "h5":      { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "20px",  "lineHeight": "20px",  "fontWeight": 700 }, "role": "H5, card heading", "status": "approved" },
    "body-lg": { "$type": "typography", "$value": { "fontFamily": "{font.body}",    "fontSize": "20px",  "lineHeight": "27px",  "fontWeight": 400 }, "role": "Body Large", "status": "approved" },
    "body":    { "$type": "typography", "$value": { "fontFamily": "{font.body}",    "fontSize": "16px",  "lineHeight": "24px",  "fontWeight": 400 }, "role": "Body Regular", "status": "approved" },
    "body-sm": { "$type": "typography", "$value": { "fontFamily": "{font.body}",    "fontSize": "14px",  "lineHeight": "21px",  "fontWeight": 400 }, "role": "Body Small", "status": "approved" }
  },
  "supporting": {
    "eyebrow": { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "16px", "lineHeight": "20px", "fontWeight": 600, "letterSpacing": "0.04em", "textTransform": "uppercase" }, "status": "repo", "question": "N-11" },
    "caption": { "$type": "typography", "$value": { "fontFamily": "{font.body}", "fontSize": "14px", "lineHeight": "20px", "fontWeight": 400 }, "status": "repo", "question": "N-11" },
    "label":   { "$type": "typography", "$value": { "fontFamily": "{font.display}", "fontSize": "14px", "lineHeight": "18px", "fontWeight": 600 }, "status": "repo", "question": "N-11" },
    "button":  { "$type": "typography", "$value": { "fontFamily": "{font.body}", "fontSize": "16px", "lineHeight": "20px", "fontWeight": 500 }, "status": "measured", "question": "N-11" },
    "footer":  { "$type": "typography", "$value": { "fontFamily": "{font.body}", "fontSize": "20px", "lineHeight": "24px", "fontWeight": 400 }, "status": "measured" }
  },
  "slide": {
    "mega":           { "fontFamily": "{font.display}", "fontSize": "200px", "lineHeight": "180px", "fontWeight": 800, "status": "measured" },
    "section-number": { "fontFamily": "{font.display}", "fontSize": "300px", "lineHeight": "300px", "fontWeight": 800, "status": "measured" },
    "h1":             { "fontFamily": "{font.display}", "fontSize": "72px",  "lineHeight": "72px",  "fontWeight": 800, "status": "measured" },
    "h2":             { "fontFamily": "{font.display}", "fontSize": "54px",  "lineHeight": "54px",  "fontWeight": 700, "status": "measured" },
    "h3":             { "fontFamily": "{font.display}", "fontSize": "44px",  "lineHeight": "48px",  "fontWeight": 700, "status": "measured" },
    "h4":             { "fontFamily": "{font.display}", "fontSize": "36px",  "lineHeight": "40px",  "fontWeight": 700, "status": "measured" },
    "subhead":        { "fontFamily": "{font.display}", "fontSize": "24px",  "lineHeight": "32px",  "fontWeight": 700, "status": "measured" },
    "body":           { "fontFamily": "{font.body}",    "fontSize": "24px",  "lineHeight": "36px",  "fontWeight": 400, "status": "measured" },
    "body-sm":        { "fontFamily": "{font.body}",    "fontSize": "20px",  "lineHeight": "30px",  "fontWeight": 400, "status": "measured" },
    "eyebrow":        { "fontFamily": "{font.display}", "fontSize": "16px",  "lineHeight": "20px",  "fontWeight": 600, "status": "measured" },
    "footer":         { "fontFamily": "{font.body}",    "fontSize": "20px",  "lineHeight": "24px",  "fontWeight": 400, "status": "measured" },
    "min-text-px": 20
  },
  "print": {
    "body-min-pt": 8.5, "absolute-min-pt": 6.5, "light-weight-min-pt": 14, "status": "repo"
  },
  "social": {
    "display-px": [96, 120], "h1-px": 64, "body-px": 32, "label-min-px": 28, "status": "repo"
  }
}
```

```json spacing
{
  "$description": "Spacing tokens. Generated from design-tokens.md section 5.",
  "space": {
    "1": { "$type": "dimension", "$value": "4px" },
    "2": { "$type": "dimension", "$value": "8px" },
    "3": { "$type": "dimension", "$value": "16px" },
    "4": { "$type": "dimension", "$value": "24px" },
    "5": { "$type": "dimension", "$value": "32px" },
    "6": { "$type": "dimension", "$value": "48px" },
    "7": { "$type": "dimension", "$value": "64px" },
    "8": { "$type": "dimension", "$value": "96px" },
    "9": { "$type": "dimension", "$value": "128px" },
    "status": "repo"
  },
  "print": {
    "bleed-mm": 3, "safe-small-mm": 5, "safe-large-mm": 12, "gutter-a6-mm": 4, "gutter-a4-mm": 6, "unit-mm": 2, "status": "repo"
  }
}
```

```json layout
{
  "$description": "Layout and grid tokens. Generated from design-tokens.md sections 5.2 and 9.",
  "slide": {
    "width": 1920, "height": 1080, "margin-x": 64, "margin-top": 64, "eyebrow-to-title": 64, "title-to-body": 40,
    "footer-top": 988, "text-column-max": 840, "visual-column-x": 960, "columns": 12, "gutter": 32, "status": "measured"
  },
  "web": {
    "columns": 12, "max-content-width": 1200, "gutter-desktop": 24, "gutter-mobile": 16,
    "margin-desktop": 64, "margin-tablet": 32, "margin-mobile": 20, "status": "needs-confirmation", "question": "N-15"
  },
  "social": { "width": 1080, "height": 1350, "margin": 72, "status": "repo" },
  "a4": { "columns": 12, "margin-mm": 20, "gutter-mm": 6, "status": "repo" }
}
```

```json radius
{
  "$description": "Shape tokens. Generated from design-tokens.md section 6.",
  "radius": {
    "card":  { "$type": "dimension", "$value": "24px", "print": "4mm", "status": "measured" },
    "frame": { "$type": "dimension", "$value": "16px", "print": "3mm", "status": "measured" },
    "pill":  { "$type": "dimension", "$value": "999px", "status": "measured" },
    "logo-tile": { "$value": "6.9% of tile width", "status": "measured", "note": "Use the logo files; never redraw." }
  },
  "stroke": {
    "rule-light": { "$type": "dimension", "$value": "2px", "status": "measured" },
    "rule-dark":  { "$type": "dimension", "$value": "1px", "status": "measured" },
    "pattern":    { "$value": "about 0.14% of frame width (2.5-3px at 1920px)", "status": "measured" },
    "icon":       { "$value": "1/16 of icon size", "status": "needs-confirmation", "question": "N-14" }
  },
  "effects": { "shadow": "none", "gradient": "none", "status": "repo" }
}
```

```json opacity
{
  "$description": "Opacity tokens. Generated from design-tokens.md section 7.",
  "opacity": {
    "pattern-hero":    { "$type": "number", "$value": 1.0, "status": "approved" },
    "pattern-ambient": { "$type": "number", "$value": [0.10, 0.15], "status": "approved" },
    "pattern-on-dark": { "$type": "number", "$value": 0.30, "status": "measured" },
    "rule":            { "$type": "number", "$value": 0.40, "status": "measured" }
  }
}
```

```json logo
{
  "$description": "Logo tokens. Generated from design-tokens.md section 9. Files: brand/logos/.",
  "logomark": {
    "clearspace": "1/3 of logomark width", "min-print-mm": 10, "min-digital-px": 45, "aspect": 0.822,
    "status": "approved", "aspect-status": "measured"
  },
  "horizontal": {
    "clearspace": "1/2 of logomark height (X)", "min-print-mm": 10, "min-digital-px": 120, "aspect": 6.53,
    "status": "approved", "min-print-status": "needs-confirmation", "question": "N-02", "aspect-status": "measured"
  },
  "colors": {
    "full-colour": { "t": "{color.pine-green}", "c": "{color.forest-green}", "wordmark": "{color.forest-green}", "use-on": ["pure-white", "soft-mint", "warm-off-white"] },
    "white": { "all": "{color.pure-white}", "use-on": ["forest-green", "pine-green", "charcoal", "dark photography"] }
  }
}
```

```json iconography
{
  "$description": "Icon tokens. Generated from design-tokens.md sections 6 and brand/elements/iconography/iconography.md.",
  "grid-px": 16, "grid-status": "approved",
  "style": "outline", "caps": "round", "joins": "round", "style-status": "approved",
  "stroke": "1/16 of icon size", "stroke-status": "needs-confirmation", "question": "N-14",
  "sizes-px": [16, 20, 24, 32, 48], "sizes-status": "repo",
  "color": { "on-light": "{color.charcoal}", "on-soft-mint": "{color.charcoal}", "on-forest-green": "{color.pure-white}", "on-pine-green": "{color.pure-white}" },
  "library": "none approved (N-16); interim Lucide per D-M4", "library-status": "needs-confirmation"
}
```

```json patterns
{
  "$description": "Pattern and graphic-element registry. Generated from design-tokens.md. Rules: brand/elements/patterns/ and brand/elements/graphic-elements/.",
  "line": { "weight": "about 0.14% of frame width", "ends": "round", "pitch": "about 8x line weight", "status": "measured" },
  "patterns": {
    "core-flow-hero":    { "file": "brand/patterns/interim/core-flow-hero.svg",    "opacity": 1.0,          "max-per-layout": 1, "use": ["covers", "title slides", "key visual sections"], "status": "approved" },
    "core-flow-ambient": { "file": "brand/patterns/interim/core-flow-ambient.svg", "opacity": [0.10, 0.15], "use": ["slide backgrounds", "document backgrounds", "web page backgrounds"], "rule": "never behind body text if it reduces contrast", "status": "approved" },
    "core-split":        { "file": "brand/patterns/interim/core-split.svg",        "use": ["campaign visuals", "covers", "announcements"], "status": "approved" },
    "core-arches":       { "file": "brand/patterns/interim/core-arches.svg",       "use": ["event backdrops", "social posts", "culture moments"], "status": "approved" },
    "core-corner":       { "file": "brand/patterns/interim/core-corner.svg",       "use": ["framing slides", "cards", "product moments"], "status": "approved" }
  },
  "colourways": {
    "on-pure-white":   { "line": "{color.forest-green}", "opacity": "100% (Hero, supporting) or 10-15% (Ambient)", "status": "measured" },
    "on-soft-mint":    { "line": "{color.forest-green}", "opacity": "10-15%", "status": "measured" },
    "on-pine-green":   { "line": "{color.soft-mint}",    "opacity": 0.30, "status": "measured" },
    "on-forest-green": { "line": "{color.mint-green}",   "opacity": 0.30, "status": "measured" },
    "on-charcoal":     { "line": "needs-confirmation",   "question": "N-19" }
  },
  "graphic-elements": {
    "max-per-layout": 2,
    "items": {
      "mark-full":     { "category": "marks",   "file": "brand/graphic-elements/interim/ge-mark-full.svg" },
      "mark-half":     { "category": "marks",   "file": "brand/graphic-elements/interim/ge-mark-half.svg" },
      "mark-quarter":  { "category": "marks",   "file": "brand/graphic-elements/interim/ge-mark-quarter.svg" },
      "bullet":        { "category": "marks",   "file": "brand/graphic-elements/interim/ge-bullet.svg" },
      "bracket-frame": { "category": "framing", "file": "brand/graphic-elements/interim/ge-bracket-frame.svg" },
      "corner-accent": { "category": "framing", "file": "brand/graphic-elements/interim/ge-corner-accent.svg" },
      "number-holder": { "category": "framing", "file": "brand/graphic-elements/interim/ge-number-holder.svg" },
      "pill-frame":    { "category": "framing", "file": "brand/graphic-elements/interim/ge-pill-frame.svg" },
      "badge-seal":    { "category": "accents", "file": "brand/graphic-elements/interim/ge-badge-seal.svg" },
      "border-strip":  { "category": "lines",   "file": "brand/graphic-elements/interim/ge-border-strip.svg" },
      "underline":     { "category": "lines",   "file": "brand/graphic-elements/interim/ge-underline.svg" },
      "wave-strip":    { "category": "lines",   "file": "brand/graphic-elements/interim/ge-wave-strip.svg" }
    },
    "status": "approved", "files-status": "interim, extracted from VIG (N-18)"
  }
}
```
