---
title: Brand design system (VIG transcription)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, vig, logo, color, typography, iconography, patterns]
source: "brand/BRAND GUIDELINES UPDATED.pdf (2026 t.a.c Visual Identity Guidelines, 13 pages + dividers)"
---

# Brand Design System

The 2026 t.a.c Visual Identity Guidelines (VIG), read once and written down in full so nobody has to open the PDF again. If this file and the PDF ever disagree, the PDF wins and this file gets fixed.

**Provenance tags used in every foundation file:**

| Tag | Meaning |
|-----|---------|
| `[VIG]` | Stated in the VIG. Do not change without a new VIG. |
| `[Measured]` | Not stated, but measured from the VIG's own pages (pixel sampling or geometry at 1920 px width). Treat as the house default. |
| `[Repo]` | A decision made for this repo's work (GTM collateral for enterprise buyers). Not in the VIG. Can be changed by the repo owner. |

Visual reference frames from the PDF live in `reference/`. Open them when a description is not enough (logo, patterns, icons).

---

## 1. Brand model `[VIG]`

**Company name:** `tech.at.core` (full, lowercase, with dots). Short form in running text: `t.a.c`.

**Tagline:** Tech That Feels Human. In the horizontal lockup it is set as tracked uppercase: `TECH THAT FEELS HUMAN`.

**Purpose:**
> We exist at the intersection of humanity and technology, where code meets character and innovation serves real lives. Our work connects advanced technology with real world needs, building products, platforms, and experiences shaped by a deep understanding of how people interact with technology in their everyday lives. This allows us to turn complex challenges into solutions that are structured, reliable, and easy to use.
>
> At tech.at.core, innovation is driven by purpose. Every line of code, interface, and system we create is designed to solve real problems and deliver lasting value for organisations and the people they serve.

**Core values** (each value in the VIG maps to one secondary colour and one line icon, see `reference/vig-01-core-values.png`):

| Value | Statement | VIG pairing |
|-------|-----------|-------------|
| Humanity First | People are never secondary to product. Every solution must improve lives, not complicate them. | Soft Sky, heart-in-hand icon |
| Craftsmanship Matters | Details are respect. Precision is care. Quality is not an upgrade, it is the baseline. | Golden Apricot, palette-and-brush icon |
| Curious & Bold | We question assumptions. We explore fearlessly. We innovate with intention. | Sage Mist, raised-fist icon |
| Simple Brilliance | Complex problems deserve elegant solutions. If it's not clear, it's not finished. | Lavender Haze, brain icon |

### How the brand model shows up in our GTM design `[Repo]`

Our buyers are CTOs, VPs of Engineering and Chief AI Officers. Our positioning (owned by `positioning/one-liner.md` and `context.md`) is about shipping AI into production. Read the values as design behaviour:

| Value | Design behaviour in collateral |
|-------|-------------------------------|
| Humanity First | Use the buyer's words, not our category language. Real people (Jay, the team, client sites) over stock photos. |
| Craftsmanship Matters | Alignment, spacing and type sizes follow the tokens exactly. A misaligned slide is a claim that we ship sloppy code. |
| Curious & Bold | One strong idea per page or slide. Big type, confident whitespace, no clip-art. |
| Simple Brilliance | If a page needs a second read, cut it. Diagrams over bullet lists. Respect each artifact's word budget (`brand/artifacts/`). |

---

## 2. Logo `[VIG]`

See `reference/vig-02-logo-primary.png`, `vig-03-logo-horizontal.png`, `vig-04-logo-donts.png`.

### 2.1 Logo family

| Version | What it is | Use it for |
|---------|-----------|-----------|
| **Primary logomark, dark** ("Primary Black Logotype") | Pine Teal lowercase `t` on a white rounded-square tile | Light backgrounds. App icons, favicons, social avatars, compact spaces |
| **Primary logomark, light** ("Primary White Logotype") | White `t` on a Pine Teal rounded-square tile | Dark backgrounds |
| **Horizontal logotype** | Mark tile + `tech.at.core` wordmark to its right | Wide layouts, limited vertical space. The preferred version when space allows |
| **Horizontal logotype with tagline** | Horizontal logotype + `TECH THAT FEELS HUMAN` under the wordmark, tracked caps | Covers, closing slides, letterheads, business cards |

The VIG shows the horizontal versions only reversed (white tile with Pine Teal `t`, white wordmark, on a Pine Teal field). `[Repo]` On light backgrounds use the Pine Teal tile with white `t` and a Pine Teal wordmark. **Confirm with the designer and get master SVGs** before this goes to print (see the gap list in `README.md`).

The `t` letterform is also used as a giant cropped "ghost" graphic on covers and backgrounds (see `vig-00-cover.png`, `vig-01-core-values.png`). Covered in section 6.

### 2.2 Clearspace

| Version | Minimum clearspace on all sides |
|---------|--------------------------------|
| Primary logomark | **1/3 of the logo's width** |
| Horizontal logotype | **1/2 of the logomark height (X)** |

No text, graphics or other visual elements enter the clearspace.

### 2.3 Minimum size

| Medium | Minimum width |
|--------|---------------|
| Print | **10 mm (0.4 in)** |
| Digital | **45 px** |

Never reproduce below these. On a business card or QR block the mark is often the smallest thing on the page, so check it.

### 2.4 Don'ts

1. Do not change the alignment of the logo (no re-arranging mark and wordmark).
2. Do not place the logo against a green background. The VIG example is the Pine Teal tile on a Pine Teal field, where the tile edge disappears. `[Repo]` Read as: never put the Pine Teal tile on Pine Teal or Fresh Mint fields. On Pine Teal, use the light version.
3. Only use the specified colours. No black, grey or off-brand tiles.
4. Do not skew, rotate or stretch.
5. Do not add outlines, glows, shadows or any other effect.
6. Respect clearspace so the logo has breathing room (no other logo or element crowding it, including partner logos).

---

## 3. Colour `[VIG]`

See `reference/vig-05-color-primary.png`, `vig-06-color-secondary.png`. Full token values, tints, CMYK and contrast tables are in `design-tokens.md`.

### 3.1 Primary

| Name | Hex | Meaning (VIG) |
|------|-----|---------------|
| **Pine Teal** | `#0E3F3A` | Clarity, balance, natural confidence. Calm strength, precision, reliability, sustainable growth. |
| **Fresh Mint Green** | `#4EE796` | New beginnings, continuous growth, human-centred innovation. Trust, optimism, approachability. |

### 3.2 Secondary

| Name | Hex | Meaning (VIG) |
|------|-----|---------------|
| **Soft Sky** | `#8DC7CE` | Clarity |
| **Golden Apricot** | `#EAB97E` | Warmth |
| **Sage Mist** | `#ABDBA7` | Growth |
| **Lavender Haze** | `#BEB2DD` | Creativity |
| **Earth Walnut** | `#604827` | Depth, grounds the palette |

VIG intent: the secondary palette adds warmth, balance and versatility and is used across UI elements, illustrations and supporting content.

### 3.3 Neutrals the VIG uses but does not name `[Measured]`

Sampled from the VIG pages. These are the backgrounds and text colours the VIG itself is built on.

| Working name | Hex | Where the VIG uses it |
|--------------|-----|-----------------------|
| Canvas | `#F4F0ED` | Default light page background (brand model, typography, patterns) |
| Cream | `#F4EBDF` | Warmer light background (logo pages) |
| Mint Tint | `#E7F6E6` | Light background on colour pages |
| Ink | `#1E1C1A` | Headline text on light pages |
| Slate | `#5D5D5D` | Body text on light pages |
| White | `#FFFFFF` | Logo tiles, icon panels, cards |
| Ghost Teal | `#1E4E44` | The giant ghost `t` on the Pine Teal cover |

### 3.4 How the VIG combines colour `[Measured]`

| Surface | Background | Headline | Body | Accent |
|---------|-----------|----------|------|--------|
| Cover / section divider | Pine Teal | Fresh Mint, display size | White | Fresh Mint section number |
| Table of contents | Fresh Mint (full bleed) | Pine Teal | Pine Teal / Slate | none |
| Content page | Canvas or Cream | Pine Teal (or Ink) | Slate | Earth Walnut eyebrow label, secondary-colour pattern at low opacity |
| Highlight pill | Pine Teal pill | Fresh Mint text | n/a | n/a |

---

## 4. Typography `[VIG]`

See `reference/vig-07-type-geist.png`, `vig-08-type-manrope.png`.

| Typeface | Role (VIG) | Weights shown in VIG |
|----------|-----------|----------------------|
| **Geist** | Primary typeface. Clean geometry, balanced proportions, technology-first. Product interfaces, presentations, marketing. | X-Light, Light, Regular, Medium |
| **Manrope** | Secondary typeface. Readability and warmth for **longer content**. | X-Light, Light, Regular, Medium |

Both are free, open-licence (SIL OFL), so they can be installed for Microsoft 365 (Word, PowerPoint), uploaded to Canva and self-hosted on the web without licensing. Font files and licences: `brand/typography/files/`.

**Gap, resolved for this repo `[Repo]`:** the VIG specimen pages only show X-Light to Medium, but the VIG's own headings and display type are clearly set heavier (Bold to Black). We follow what the VIG does, not just what its specimen lists:

| Use | Typeface | Weight |
|-----|----------|--------|
| Display (covers, section titles, big numbers) | Geist | 800-900 (ExtraBold/Black), uppercase allowed |
| Headings | Geist | 600-700 |
| Eyebrow labels, tags, buttons | Geist | 600, uppercase, tracked |
| Body copy, long-form, captions | Manrope | 400 (500 for emphasis, 700 for inline bold) |
| Numbers in stat tiles and tables | Geist | 500-700 |
| Light/X-Light | Geist or Manrope | Large sizes only (36 px / 24 pt and up). Never for small print. |

Full type scales per medium are in `design-tokens.md`.

---

## 5. Iconography `[VIG]`

See `reference/vig-09-icons.png`.

- **Style:** clean outline (line) icons, balanced proportions, minimal. No filled, duotone, 3D or gradient icons.
- **Grid:** 16 x 16 px base grid with a keyline (circle + square) construction.
- **Stroke:** one consistent stroke weight across the set, with rounded caps and joins (as drawn in the VIG).
- **Colour:** Ink/black on white or light; white on Pine Teal. One colour per icon.
- **Examples in VIG:** home, search, location pin, leaf, mail, phone, music note, cursor arrow.

`[Repo]` The VIG does not name an icon library. The closest open set to the VIG style is **Lucide** (outline, 24 px grid, round caps, consistent stroke, open licence). Use Lucide at a stroke of 1.5 px on 24 px (scale proportionally) until a custom set exists. Do not mix icon libraries in one artifact.

---

## 6. Graphic patterns `[VIG]`

The pattern is inspired by the flow of a human fingerprint (individuality, connection, trust) combined with smooth geometric forms (technology meets human-centric design). Built from **parallel rounded stripes** in the secondary colours plus Fresh Mint, running as bends, S-curves and stadium (pill) loops.

| Pattern | Use | Opacity | Reference |
|---------|-----|---------|-----------|
| **Core Flow Hero** | High-impact moments: covers, title slides, key visual sections | 100% | `reference/vig-10-pattern-hero.png` |
| **Core Flow Ambient** | Subtle background for slides, documents, website backgrounds | **5-10%** | `reference/vig-11-pattern-ambient.png` |
| **Core Flow Focus** | Highlighting specific content, products or key messages. Cropped and scaled variations. Includes a four-lobed ring shape and a diamond-and-sparkle cluster. | 100% | `reference/vig-12-pattern-focus.png` |

**Construction notes `[Measured]`:**
- 3-4 parallel stripes per bundle, equal width, gap about 0.5x the stripe width.
- Stripe colours drawn from: Soft Sky, Golden Apricot, Fresh Mint, Lavender Haze, Sage Mist. Pine Teal and Earth Walnut are not stripe colours.
- Patterns bleed off the edge of the frame. They are cropped, never fully contained.
- Background patterns on Canvas, Cream or Mint Tint in the VIG. `[Repo]` Also allowed on Pine Teal at intensity 3 and above (see 6.3).

### 6.1 Artwork files

Interim vector files, extracted unchanged from the VIG pattern pages (2026-11-15) until the designer delivers masters (E-04): `brand/patterns/interim/core-flow-hero.svg`, `core-flow-ambient.svg`, `core-flow-focus.svg`. Details and the motif index: `brand/patterns/README.md`.

### 6.2 Motif catalogue `[Repo]`

Named crops of the official artwork, so everyone (and every generator) uses the same pieces.

| ID | Motif | Source | Reads as | Typical use |
|----|-------|--------|----------|-------------|
| **M1** | Bend: four ribbons (Lavender, Mint, Apricot, Sky) turning a corner | Hero, top-left | Movement, a path forward | Business card front, cover corners, banner edges |
| **M2** | S-curve: four ribbons stepping across | Hero, centre | Progress from one state to the next (pilot to production) | Booklet and one-pager covers, section dividers |
| **M3** | Stadium loops: three nested pills (Sky, Lavender, Sage) | Hero, right | The fingerprint: the person behind the technology | Framing a QR code, a portrait or a single message |
| **M4** | Oval rings: three nested vertical ovals | Focus | Focus, a single idea | Beside a key number or product shot |
| **M5** | Four-lobed ring | Focus | Connection, partnership | Partnership and niha moments |
| **M6** | Sparkle cluster: diamonds and stars | Focus | A new thing, a launch | niha "coming soon", announcements; sparingly |

### 6.3 Usage rules

1. **Official artwork only.** Crop and scale the files in 6.1. Never redraw a ribbon, never retrace in Slides or Canva. `[VIG]` (cropped and scaled variations)
2. **Uniform scale only.** No stretching, skewing or changing stripe widths. `[Repo]`
3. **Rotation in 90-degree steps and mirroring are allowed** (the VIG itself shows ribbons travelling in all four directions). No other angles. `[Repo]`
4. **Keep the bundle whole.** Never separate ribbons from their bundle, recolour them, or change their order. `[Repo]`
5. **Ribbon ends never show.** An open ribbon end must leave the page through the bleed or end behind an opaque element. `[Repo]`
6. **Text never sits on ribbons.** Keep at least 3 mm (print) or 24 px (screen) between text and the nearest ribbon. `[Repo]`
7. **Logo clearspace stays free of ribbons.** `[VIG]` clearspace rule applied to patterns.
8. **QR codes may sit inside M3 or M4,** on an opaque white tile with its own quiet zone, so the loops frame the code like a fingerprint. Test the scan on the printed proof. Opaque cards (white, `radius.card`) may also overlap a motif; text then sits on the card, never on ribbons. `[Repo]`
9. **On Pine Teal** (intensity 3+): full-colour ribbons at 100%; the dark gaps between ribbons become part of the design. Not at intensity 1-2. `[Repo]`
10. **Minimum ribbon width:** 0.8 mm in print, 4 px on screen. Below that, use a larger crop or no pattern. `[Repo]`
11. **One motif per surface,** and never combined with the ghost `t` on the same surface (C-15). A two-sided piece may use a different motif on each side, ideally telling one story (M1 front, M3 back: the path leads to the person). `[Repo]`

**Other recurring graphic devices `[Measured]`:**
- **Ghost `t`:** the logomark letterform scaled huge, cropped off the right or left edge. On Pine Teal it is Ghost Teal `#1E4E44`. On Canvas it is a pale Soft Sky tint (about `#DFE8E7`).
- **Connector annotations:** thin lines (1-2 px) with a round dot terminal linking a label to a graphic (core values page). Pine Teal or Earth Walnut.
- **Concentric arc rings:** large faint arcs in the background of logo and type pages (an ambient variation).

---

## 7. Illustration and character `[VIG]`

Moved to `imagery.md` section 4 (with the usage rule: intensity 4 only).

## 8. Photography

Moved to `imagery.md` sections 2-3 (photography, headshots, consent, screenshots, redaction).

## 9. Brand expression: every piece should feel like us `[Repo]`

Correct is not enough. Every piece we make should give the reader a moment of recognition and warmth, because that is what builds connection and trust before a single sentence is read. The VIG gives us the means: the Core Flow pattern (a fingerprint: the human behind the technology), the ghost `t`, display type, Fresh Mint on Pine Teal.

### 9.1 The rules

1. **One graphic brand moment per surface.** Every page, slide side or card side at intensity 2 and above carries exactly one graphic signature: a Core Flow motif (6.2) or the ghost `t` (or, on pages without either, a display headline or full-bleed colour field). Display type and colour fields may support a motif, as on covers. Not zero (plain and forgettable), not two motifs (noisy).
2. **Meaning before decoration.** Choose the motif for what it says (6.2 "Reads as"): M1 for a path forward, M2 for progress, M3 to put a person or a code at the centre.
3. **Tell one story across sides.** Two-sided pieces connect: the front opens, the back resolves (business card: the path on the front leads to the fingerprint and the person on the back).
4. **Calm where people read, bold where they look.** Text areas stay quiet on flat colour; the brand moment lives at the edges and corners, bleeding off the page.
5. **Make print tactile.** Heavy stock, matte or velvet (soft-touch) finish; spot UV or foil on the logomark or on Core Flow ribbons for premium runs, never on text.
6. **Real people, real proof.** Human warmth comes from the pattern, real photography and the buyer's own words, never from stock or clip-art (`imagery.md`).
7. **Restraint is the luxury.** One accent colour field, generous whitespace, nothing that needs explaining.
8. **Design multi-page pieces as spreads,** with a dark rhythm (dark pages as punctuation, never stacked) and a recurring gesture that links the family (the M1 bend on card front and booklet cover; M3 loops framing the QR on card back and booklet back).
9. **Colour restraint (hard rule).** The secondary palette (Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut as a fill) lives **only in Core Flow patterns and illustrations**. Everything else (cards, steps, chips, icons, tables, diagrams on text pages) uses Pine Teal, White, Canvas, Ink and Slate, the Pine Teal tints, `mint-20`, and **at most one accent: Fresh Mint**, used where it carries meaning (for example, the AI step in a process, a "Start here" tag, numerals on a dark page). Many colours look decorative and unprofessional; restraint looks confident (Jay, 2026-11-15).
   - Example: steps are Pine Teal; only the AI step is Fresh Mint. Icons sit on white or `mint-20` discs in Pine Teal line. Layer diagrams are one solid Pine Teal card plus white cards.
10. **Plain words, no jargon.** Buyer-facing copy avoids insider terms and unexplained acronyms: "measured quality", not "evals"; "data protection", not "DPA and DPIA". Never use "not slides" (Jay, 2026-11-15). Never print instructions meant for our team on a buyer's copy (for example "write their name here"); use a neutral field label ("Name · Company") and keep instructions in the run sheet.
11. **Text and motifs never touch.** If a folio, caption or label would land on a motif, move the motif or drop the element (blind folio).

12. **Precision to the pixel is a must.** Eagle-eyed curation of every element: exact alignment, exact repeats, safe zones, clean line breaks, nothing touching. The full standard and method are in `design-rules.md` section 7; no piece ships until it passes.

### 9.2 How intensity changes the brand moment

| Intensity | Brand moment |
|-----------|--------------|
| 1 Sober | None. The logo and clean typography are enough |
| 2 Professional | On covers and closing pages only: a Core Flow crop on Canvas, or the ghost `t` on Pine Teal |
| 3 Expressive | On every surface: Core Flow on Canvas or Pine Teal, display type, Mint fields |
| 4 Playful | Everything in 3, plus the VIG character illustration and googly-eye blobs (`imagery.md` section 4) |

The character illustration and googly-eye blobs stay at intensity 4 (culture, hiring, community). On sales material the warmth comes from the fingerprint pattern and real people instead.

