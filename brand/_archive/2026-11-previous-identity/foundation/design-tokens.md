---
title: Design tokens
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, tokens, color, typography, spacing, contrast, cmyk]
---

# Design Tokens

The numbers. Every colour, size, space and radius used in t.a.c collateral comes from this file. If you need a value that is not here, add it here first, then use it.

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from VIG pages, `[Repo]` repo decision. See `brand-design-system.md`.

Two tiers:

1. **Primitives** - raw values (`color.pine-teal = #0E3F3A`).
2. **Roles** - what a value is for (`text.heading = color.pine-teal`). Artifacts reference roles, so a palette change touches one line.

---

## 1. Colour primitives

### 1.1 Brand palette `[VIG]`

| Token | Name | Hex | RGB | CMYK (approx.) |
|-------|------|-----|-----|----------------|
| `color.pine-teal` | Pine Teal | `#0E3F3A` | 14, 63, 58 | 78, 0, 8, 75 |
| `color.fresh-mint` | Fresh Mint Green | `#4EE796` | 78, 231, 150 | 66, 0, 35, 9 |
| `color.soft-sky` | Soft Sky | `#8DC7CE` | 141, 199, 206 | 32, 3, 0, 19 |
| `color.golden-apricot` | Golden Apricot | `#EAB97E` | 234, 185, 126 | 0, 21, 46, 8 |
| `color.sage-mist` | Sage Mist | `#ABDBA7` | 171, 219, 167 | 22, 0, 24, 14 |
| `color.lavender-haze` | Lavender Haze | `#BEB2DD` | 190, 178, 221 | 14, 19, 0, 13 |
| `color.earth-walnut` | Earth Walnut | `#604827` | 96, 72, 39 | 0, 25, 59, 62 |

### 1.2 Neutrals `[Measured]`

| Token | Name | Hex | RGB | CMYK (approx.) |
|-------|------|-----|-----|----------------|
| `color.white` | White | `#FFFFFF` | 255, 255, 255 | 0, 0, 0, 0 |
| `color.canvas` | Canvas | `#F4F0ED` | 244, 240, 237 | 0, 2, 3, 4 |
| `color.cream` | Cream | `#F4EBDF` | 244, 235, 223 | 0, 4, 9, 4 |
| `color.mint-tint` | Mint Tint | `#E7F6E6` | 231, 246, 230 | 6, 0, 7, 4 |
| `color.ink` | Ink | `#1E1C1A` | 30, 28, 26 | 0, 7, 13, 88 |
| `color.slate` | Slate | `#5D5D5D` | 93, 93, 93 | 0, 0, 0, 64 |
| `color.ghost-teal` | Ghost Teal | `#1E4E44` | 30, 78, 68 | n/a (decorative) |

### 1.3 Tints `[Repo]`

Pine Teal and Earth Walnut mixed with white. For table stripes, dividers, subtle panels and chart gridlines. Do not invent other tints.

| Token | Hex | Use |
|-------|-----|-----|
| `color.pine-teal-05` | `#F3F5F5` | Zebra rows on white |
| `color.pine-teal-10` | `#E7ECEB` | Card fill on white, dividers |
| `color.pine-teal-20` | `#CFD9D8` | Borders, chart gridlines |
| `color.pine-teal-60` | `#6E8C89` | Muted text on white (large text only, 3.6:1) |
| `color.pine-teal-dark` | `#0A2F2C` | Footer band or panel on a Pine Teal page |
| `color.mint-20` | `#DCFAEA` | Highlight behind a key number or row |
| `color.walnut-10` | `#EFEDE9` | Warm divider on Canvas |

### 1.4 CMYK warning

**The CMYK values above are mathematical conversions, not printer profiles.** Fresh Mint `#4EE796` is outside the standard CMYK gamut and will print duller than on screen. Before the first print run:

- Ask the designer for the official CMYK and Pantone values (the VIG does not give them).
- Get one hard proof from the printer showing Pine Teal and Fresh Mint side by side.
- Record the approved values here and in `print-and-production.md`.

Until then, treat CMYK as `[Repo]` provisional.

---

## 2. Colour roles

| Role token | Light surface | Dark surface (Pine Teal) |
|------------|---------------|--------------------------|
| `surface.page` | `canvas` | `pine-teal` |
| `surface.page-warm` | `cream` | n/a |
| `surface.card` | `white` | `pine-teal-dark` |
| `surface.highlight` | `mint-tint` | n/a |
| `surface.inverse` | `pine-teal` | `canvas` |
| `text.display` | `pine-teal` | `fresh-mint` |
| `text.heading` | `pine-teal` (or `ink`) | `white` |
| `text.body` | `slate` (or `ink` for print) | `white` |
| `text.eyebrow` | `earth-walnut` | `fresh-mint` |
| `text.muted` | `pine-teal-60` (large only) | `pine-teal-20` |
| `text.link` | `pine-teal`, underlined | `fresh-mint`, underlined |
| `accent.primary` | `pine-teal` | `fresh-mint` |
| `accent.highlight` | `mint-20` behind `pine-teal` text | `fresh-mint` |
| `border.default` | `pine-teal-20` | `ghost-teal` |
| `icon.default` | `ink` | `white` |

`[Repo]` For **print** body text use `ink` instead of `slate`. Slate at small point sizes on uncoated stock goes grey and soft.

---

## 3. Contrast (WCAG 2.x, computed)

Ratios for text on background. AA needs 4.5 for body, 3.0 for large text (24 px+ / 18 pt+, or 19 px / 14 pt bold). Applies to slides and PDFs too: people read them on phones and projectors.

| Text \ Background | White | Canvas | Cream | Mint Tint | Pine Teal | Fresh Mint | Soft Sky | Apricot | Sage | Lavender |
|-------------------|-------|--------|-------|-----------|-----------|------------|----------|---------|------|----------|
| **Pine Teal** | 11.7 | 10.4 | 9.9 | 10.5 | - | 7.4 | 6.3 | 6.6 | 7.5 | 5.9 |
| **Ink** | 17.0 | 15.0 | 14.4 | 15.2 | 1.5 | 10.7 | 9.1 | 9.5 | 10.9 | 8.6 |
| **Slate** | 6.6 | 5.8 | 5.6 | 5.9 | 1.8 | 4.1 | 3.5 | 3.7 | 4.2 | 3.3 |
| **Earth Walnut** | 8.6 | 7.6 | 7.3 | 7.6 | 1.4 | 5.4 | 4.6 | 4.8 | 5.5 | 4.3 |
| **Fresh Mint** | **1.6** | **1.4** | **1.4** | **1.4** | 7.4 | - | 1.2 | 1.1 | 1.0 | 1.2 |
| **White** | - | 1.1 | 1.2 | 1.1 | 11.7 | **1.6** | 1.9 | 1.8 | 1.6 | 2.0 |

What this means:

1. **Fresh Mint is never text on a light background.** 1.6:1 is unreadable. Mint text lives on Pine Teal only.
2. **White is never text on Fresh Mint or any secondary.** Use Pine Teal or Ink.
3. **Secondaries are fills, not text colours.** On a secondary fill, text is Pine Teal or Ink.
4. **Slate fails on secondary fills** (3.3-4.2). Use Pine Teal or Ink there.
5. The two safest pairs in the system: Pine Teal on Canvas (10.4) and Fresh Mint on Pine Teal (7.4).

---

## 4. Typography

### 4.1 Families `[VIG]`

```
font.display = "Geist", "Inter", "Helvetica Neue", Arial, sans-serif
font.body    = "Manrope", "Inter", "Helvetica Neue", Arial, sans-serif
font.mono    = "Geist Mono", "JetBrains Mono", Menlo, monospace   [Repo]
```

`Geist Mono` is from the same family and is used only for code snippets, CLI output or technical identifiers in decks.

### 4.2 Weights `[Repo]` (see `brand-design-system.md` section 4)

| Token | Value |
|-------|-------|
| `weight.light` | 300 (large sizes only) |
| `weight.regular` | 400 |
| `weight.medium` | 500 |
| `weight.semibold` | 600 |
| `weight.bold` | 700 |
| `weight.black` | 800-900 (display only) |

### 4.3 Slide scale (16:9, 1920 x 1080 px canvas) `[Measured]`

Measured from the VIG, which is itself a 1920 x 1080 slide system. In PowerPoint widescreen (13.333 x 7.5 in), 1 px = 0.5 pt. In HTML, use px as-is.

| Token | Font | Size / line height | Weight | Case | Example in VIG |
|-------|------|--------------------|--------|------|----------------|
| `slide.mega` | Geist | 480 / 1.0 | 900 | - | Section numbers "01", "02" |
| `slide.display` | Geist | 200 / 0.95 | 900 | UPPER | "BRAND MODEL", "VISUAL IDENTITY GUIDELINES" |
| `slide.h1` | Geist | 56 / 1.15 | 700 | Title | "Primary Logotype" |
| `slide.h2` | Geist | 36 / 1.2 | 600 | Title | Card and column titles |
| `slide.h3` | Geist | 28 / 1.25 | 600 | Sentence | "Clearspace", "Pine Teal" |
| `slide.body` | Manrope | 24 / 1.5 | 400 | Sentence | Paragraph text |
| `slide.body-sm` | Manrope | 20 / 1.45 | 400 | Sentence | Card body, captions |
| `slide.eyebrow` | Geist | 14 / 1.2, tracking +4% | 600 | UPPER | "BRAND MODEL", "LOGO" |
| `slide.footer` | Manrope | 18 / 1.2 | 400 (year 600) | - | "t.a.c Visual Identity Guidelines. 2026" |
| `slide.stat` | Geist | 96 / 1.0 | 700 | - | Big numbers |

`[Repo]` **Minimum on a slide: 20 px.** Anything smaller is unreadable on a projector or a shared screen. Only exceptions, at 16 px: diagram connector labels and node sub-labels (`diagrams.md` 2), and table footnotes such as pricing assumptions (`brand/artifacts/decks.md` A-D03).

### 4.4 Print scale (pt) `[Repo]`

| Token | A4 one-pager | A6 booklet | Business card | Font / weight |
|-------|--------------|------------|---------------|---------------|
| `print.display` | 36-48 | 24-30 | n/a | Geist 800 |
| `print.h1` | 24 | 16 | 10 (name) | Geist 700 |
| `print.h2` | 14 | 11 | n/a | Geist 600 |
| `print.body` | 10 / 14 leading | 9 / 12.5 leading | 7.5 | Manrope 400 |
| `print.caption` | 8 | 7.5 | 6.5 | Manrope 500 |
| `print.eyebrow` | 8, tracked +6% | 7, tracked +6% | 6.5 | Geist 600 UPPER |
| `print.stat` | 32 | 22 | n/a | Geist 700 |

Hard floors: **body never below 8.5 pt** (booklet, one-pager), **nothing below 6.5 pt** anywhere, **no Light weights below 14 pt**.

### 4.5 Screen and social scale (px) `[Repo]`

For LinkedIn images, email headers, HTML one-pagers and web. Base 16 px.

| Token | Size / line height | Font / weight |
|-------|--------------------|---------------|
| `screen.display` | 64 / 1.0 | Geist 900 |
| `screen.h1` | 40 / 1.15 | Geist 700 |
| `screen.h2` | 28 / 1.2 | Geist 600 |
| `screen.h3` | 20 / 1.3 | Geist 600 |
| `screen.body` | 16 / 1.6 | Manrope 400 |
| `screen.small` | 14 / 1.5 | Manrope 400 |
| `screen.eyebrow` | 12 / 1.2, tracking +6% | Geist 600 UPPER |

Social images are viewed on phones at a third of their size. On a 1080 px wide LinkedIn image, the smallest text is **32 px**.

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
| `slide.margin-top` | 64 px to eyebrow top |
| `slide.eyebrow-to-title` | 48 px |
| `slide.title-to-body` | 32 px |
| `slide.footer-baseline` | 1000 px from top (80 px from bottom) |
| `slide.content-max-width` | 880 px for a text column (about 60% of width) |

### 5.3 Print spacing `[Repo]`, base mm

| Token | mm |
|-------|----|
| `print.bleed` | 3 |
| `print.safe-small` | 5 (business card, A6) |
| `print.safe-large` | 12 (A4 / Letter) |
| `print.gutter` | 4 (A6), 6 (A4) |
| `print.space-unit` | 2 (multiples: 2, 4, 6, 8, 12, 16) |

---

## 6. Shape

| Token | Value | Source |
|-------|-------|--------|
| `radius.card` | 24 px on a 1920 slide / 4 mm in print | `[Measured]` VIG cards and panels |
| `radius.frame` | 16 px / 3 mm | `[Measured]` pattern frames, photo frames |
| `radius.pill` | 999 px (fully round) | `[Measured]` "Tagline" pill |
| `radius.logo-tile` | Do not redraw. Use master logo artwork. | `[VIG]` |
| `stroke.hairline` | 1 px / 0.25 pt | `[Measured]` frame borders, connectors |
| `stroke.connector` | 2 px / 0.5 pt, with 10 px dot terminal | `[Measured]` core-values connectors |
| `stroke.icon` | 1.5 px on 24 px grid (scale proportionally) | `[Repo]` |
| `stroke.pattern` | Stripe width about 1/40 of frame width, gap about 0.5x stripe | `[Measured]` |

`[Repo]` **No drop shadows** in collateral. The VIG uses flat colour and subtle depth only (the core-values puzzle is an illustration, not a UI convention). Use colour blocks and borders to separate content.

---

## 7. Opacity

| Token | Value | Use |
|-------|-------|-----|
| `opacity.pattern-ambient` | 5-10% | `[VIG]` Core Flow Ambient |
| `opacity.ghost-t` | 8-12% equivalent (use Ghost Teal on Pine Teal rather than real transparency) | `[Measured]` |

---

## 8. Data visualisation `[Repo]`

Order categorical series like this so adjacent series stay distinguishable and the first series is always the brand colour:

| Order | Light background | Dark (Pine Teal) background |
|-------|------------------|-----------------------------|
| 1 | Pine Teal | Fresh Mint |
| 2 | Soft Sky | Soft Sky |
| 3 | Golden Apricot | Golden Apricot |
| 4 | Lavender Haze | Lavender Haze |
| 5 | Earth Walnut | Sage Mist |

- Highlight one thing: Pine Teal (light) or Fresh Mint (dark) for the series that matters, everything else in `pine-teal-20`.
- Max 5 series. More than that is a table.
- Gridlines `pine-teal-20`, 1 px. Axis labels Slate, Manrope.
- Label directly on the chart, not in a legend, wherever possible.

---

## 9. Machine-readable block

For HTML-built one-pagers, landing pages, email signatures and AI-generated artifacts. Paste as-is.

```css
:root {
  /* brand  [VIG] */
  --tac-pine-teal: #0E3F3A;
  --tac-fresh-mint: #4EE796;
  --tac-soft-sky: #8DC7CE;
  --tac-golden-apricot: #EAB97E;
  --tac-sage-mist: #ABDBA7;
  --tac-lavender-haze: #BEB2DD;
  --tac-earth-walnut: #604827;
  /* neutrals  [Measured] */
  --tac-white: #FFFFFF;
  --tac-canvas: #F4F0ED;
  --tac-cream: #F4EBDF;
  --tac-mint-tint: #E7F6E6;
  --tac-ink: #1E1C1A;
  --tac-slate: #5D5D5D;
  --tac-ghost-teal: #1E4E44;
  /* tints  [Repo] */
  --tac-pine-teal-05: #F3F5F5;
  --tac-pine-teal-10: #E7ECEB;
  --tac-pine-teal-20: #CFD9D8;
  --tac-pine-teal-60: #6E8C89;
  --tac-pine-teal-dark: #0A2F2C;
  --tac-mint-20: #DCFAEA;
  --tac-walnut-10: #EFEDE9;
  /* roles */
  --tac-surface-page: var(--tac-canvas);
  --tac-surface-card: var(--tac-white);
  --tac-text-heading: var(--tac-pine-teal);
  --tac-text-body: var(--tac-slate);
  --tac-text-eyebrow: var(--tac-earth-walnut);
  --tac-border: var(--tac-pine-teal-20);
  /* type */
  --tac-font-display: "Geist", "Inter", "Helvetica Neue", Arial, sans-serif;
  --tac-font-body: "Manrope", "Inter", "Helvetica Neue", Arial, sans-serif;
  --tac-font-mono: "Geist Mono", "JetBrains Mono", Menlo, monospace;
  /* shape */
  --tac-radius-card: 24px;
  --tac-radius-frame: 16px;
  --tac-radius-pill: 999px;
}
```

```json
{
  "color": {
    "pine-teal": "#0E3F3A", "fresh-mint": "#4EE796",
    "soft-sky": "#8DC7CE", "golden-apricot": "#EAB97E", "sage-mist": "#ABDBA7",
    "lavender-haze": "#BEB2DD", "earth-walnut": "#604827",
    "white": "#FFFFFF", "canvas": "#F4F0ED", "cream": "#F4EBDF", "mint-tint": "#E7F6E6",
    "ink": "#1E1C1A", "slate": "#5D5D5D", "ghost-teal": "#1E4E44"
  },
  "font": { "display": "Geist", "body": "Manrope", "mono": "Geist Mono" }
}
```
