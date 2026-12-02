---
title: Layout patterns (formats, grids, page templates)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, layout, grid, slides, print, social, letterhead, templates]
---

# Layout Patterns

Every format this repo produces, its grid, and the page templates that sit on it. Built from the VIG's own page anatomy (the VIG is a 1920 x 1080 frame system, so its pages are the reference slide templates).

Values come from `design-tokens.md`. Components (eyebrow, stat tile, footer, etc.) are in `component-specifications.md`. Per-medium rules: `brand/elements/applications/`. Grid and spacing principles: `brand/elements/layout/`.

---

## 1. Format registry

The artifact catalogue in `brand/artifacts/README.md` owns every artifact type, ID, format and word budget. This file owns grids and page templates only.

---

## 2. Slides (16:9, 1920 x 1080)

### 2.1 Frame `[Measured]`

```
 ┌──────────────────────────────────────────────────────────────┐
 │ 64                                                       64  │
 │  EYEBROW (16 px, caps)                                       │  ← top 64 px
 │                                                              │
 │  Slide Title (H2 54 px, Geist Bold)                          │  ← top ~145 px
 │                                                              │
 │  Body column, max 840 px      │   Visual / pattern / data    │  ← +40 px
 │  (Manrope 24/36)              │   (right half from x 960)    │
 │                               │                              │
 │                                                              │
 │  t.a.c Growth. 2026                                      12  │  ← footer top 988 px
 └──────────────────────────────────────────────────────────────┘
```

- 12 columns, 64 px outer margin, 32 px gutter `[Repo]` (margins `[Measured]`).
- Text sits in the left half (max 840 px). Visuals take the right half, often bleeding off the right edge. The VIG never centres body text on content pages.
- Footer: left `t.a.c {deck name}. {year}` (Manrope 20 px, year SemiBold); right: page number (24 px). Charcoal on light, white or Soft Mint on dark.
- Logo: horizontal logotype top-left on covers, closings and social; not on every content slide (the footer carries the brand).

### 2.2 Slide templates

Each template names its VIG source frame in `reference/`. Implemented in `brand/templates/html/deck/` and `brand/templates/pptx/`.

| ID | Template | Background | Anatomy | VIG source |
|----|----------|------------|---------|-----------|
| **S-01** | Cover | Charcoal (VIG cover) or Pine Green | Horizontal logotype top-left (white). `slide.mega` title, up to 3 lines, uppercase, two-tone: white / Soft Mint words + the key word in Forest Green on Charcoal, or in Mint Green on Pine Green (`brand-design-system.md` 10.1 rule 4). Core Flow Hero in Soft Mint at 30% on the right, clear of the title. One-line subtitle (Manrope 16-20 px) under it. Footer. **Intensity 2 variant (S-01b):** title in `slide.h1` 72 px, sentence case, max 2 lines, single colour. | `vig-00-cover.jpg` |
| **S-02** | Agenda / contents | Pure White or Soft Mint, Core Flow Ambient behind the left half | Two-tone display "AGENDA" (or "TABLE OF CONTENTS") left; numbered list right: Forest Green Geist number, Charcoal Geist Medium title, Graphite Grey page/time right-aligned, Graphite Grey 40% rules between rows. | `vig-01-table-of-contents.png` |
| **S-03** | Section divider (light) | Soft Mint + Core Flow Ambient | `slide.mega` two-tone section name (Charcoal + Forest Green). One or two lines of Manrope 20 px Charcoal under it. `slide.section-number` in Forest Green, bottom-right. | `vig-02`, `vig-09`, `vig-16`, `vig-23` |
| **S-03d** | Section divider (dark) | Pine Green | Same anatomy: name in Soft Mint, section number in Soft Mint. | `vig-05`, `vig-12`, `vig-18`, `vig-25` |
| **S-04** | Text + visual | Pure White | Eyebrow, H2, body in the left half. Visual (diagram, logo, product screen, photo) in the right half on a Soft Mint panel or bleeding off the right edge. | `vig-06`, `vig-07`, `vig-17` |
| **S-05** | Statement | Pure White or Soft Mint | Eyebrow, then one sentence in `slide.h1` (72 px), max 3 lines; optional one key word in Forest Green. Nothing else. | `vig-03` (tagline) |
| **S-06** | Stat row | Pure White | Eyebrow, H2, then 3-4 stat tiles (C-04) across the full width. Every number traces to `proof/`. | (derived) |
| **S-07** | Three pillars | Pure White | Eyebrow, H2, three (or four) equal Soft Mint cards: outline icon (48 px, Charcoal) or Number Holder element, H4-size title (24-28 px Geist Bold), body 20/30 Charcoal. | (derived) |
| **S-08** | Case study | Pure White | Left: eyebrow (client sector), H2 (outcome), Challenge / What we built / Result as 24 px subheads + 20 px body. Right: one image or diagram plus one stat tile. | (derived) |
| **S-09** | Process / timeline | Pure White | Eyebrow, H2, 3-5 steps along a 2 px Charcoal line; steps numbered in the Number Holder graphic element or 48 px Forest Green circles with white numerals (22 px bold = large text). | (derived) |
| **S-10** | Colour feature | Split: left Pine Green panel (about 40%) with Core Flow lines at 30%, right Pure White | Short statement or label left (white, `slide.h1`); supporting text right (eyebrow, H2, body). | `vig-03-tagline-purpose.png` |
| **S-11** | Pattern hero | Pure White | Core Flow Hero bleeding off the right and bottom edges (one per deck besides the cover); "Pattern" caption, H2, short body bottom-left. | `vig-19-pattern-core-flow-hero.png` |
| **S-12** | Closing | Forest Green with Core Flow Hero lines at low opacity | Centred display tagline in Soft Mint, single colour ("TECH THAT FEELS HUMAN."), small line under it; or horizontal logotype (white), contact name, email and QR tile (white, 20 mm / 160 px min). | `vig-33-closing.png` |
| **S-14** | Four points (values layout) | Charcoal or Pine Green | Eyebrow (Mint Green), H1 title; four numbered points in the corners around a central Mark Full element or fingerprint: number (Mint Green, 24 px), title (44 px, white), body (20/30, Soft Mint; the VIG sets this text in grey on near-black at 2.75:1, which fails contrast, so do not copy that). | `vig-04-core-values.png` |
| **S-13** | Imagery | Charcoal | Eyebrow, H2 and a numbered list left; one large and two small images right with small numbered captions. | `vig-24-imagery.jpg` |

`[Repo]` Template IDs S-01 to S-12 keep their 2026-11 numbers and jobs so existing deck specs still resolve; the visual anatomy is new. S-03d, S-13 and S-14 are new.

### 2.3 Deck rhythm `[Repo]`

- Open with S-01, close with S-12. Use S-03 dividers only in decks over 12 slides; alternate light (S-03) and dark (S-03d) dividers as the VIG does.
- No more than two dark (Pine Green or Charcoal) slides in a row. White slides are the default; dark slides are punctuation.
- One Core Flow Hero per slide; at most one S-11 per deck.
- One idea per slide. If a slide needs more than about 40 words of body, split it or move the detail to speaker notes.

---

## 3. Print

All print files: CMYK (via the printer's profile), 300 dpi, 3 mm bleed, fonts embedded (`print-and-production.md`).

### 3.1 Business card (85 x 55 mm `[Repo]`; size not in the VIG, N-22)

- 3 mm bleed, 5 mm safe. 6 columns, 3 mm gutter.
- **Front (Pine Green)** `[VIG]` anatomy: white horizontal logotype with tagline, centred-left, at least 30 mm wide (N-02); Core Arches or a Core Corner crop in Soft Mint at 30% bleeding off the lower-right corner, at least 3 mm clear of the logo clearspace.
- **Back (Pure White)** `[VIG]` anatomy: name in Geist Bold capitals (first name / last name on two lines, `print.h1` 10 pt), role in Geist 6.5-7 pt, labelled contact lines (Website / Email / Phone) in Manrope 7 pt Charcoal, company address block aligned right (Manrope 6.5-7 pt), full-colour logomark top-right (at least 10 mm wide), Forest Green and Mint Green strip along the bottom edge (bleeding).
- Contact data from `brand/data/people.json` and `company.json`, never typed.

### 3.2 Letterhead (A4 210 x 297 mm `[Repo]`; size not in the VIG, N-23)

```
 ┌──────────────────────────────┐
 │ FOREST GREEN HEADER  ~36 mm   │  white horizontal logotype left (12 mm margin)
 │ [logo]           arches 30% │  Core Arches / Hero crop in Mint Green 30%, right
 ├──────────────────────────────┤
 │ date                          │  Manrope 10 pt Charcoal
 │ Dear {Name},                  │  Geist Bold 14 pt Charcoal
 │ body                          │  Manrope 10/15 pt Charcoal, left-aligned
 │ ...                           │
 │ Warm regards,                 │
 │ {Signature}                   │
 │ {Title}                       │  Geist Bold 10 pt Forest Green
 │ ───────────────────────────── │  Graphite Grey rule
 │ website      email      city  │  Manrope 8 pt Charcoal, three columns
 └──────────────────────────────┘
```

- Margins 20 mm left and right, 12 mm from header band to date line, footer 12 mm from the bottom edge `[Repo]`.
- Header band height `[Measured]` about 12% of page height (about 36 mm on A4).
- Optional faint ghost letterform watermark behind the body (seen in the VIG, N-28): do not use until confirmed.
- Continuation pages: no header band; small full-colour logomark top-left (10 mm), same footer.

### 3.3 A6 mini booklet (105 x 148 mm) `[Repo]`

- Inner margin (spine side) 8 mm; outer, top, bottom 6 mm (at least 5 mm safe). 4 columns, 4 mm gutter.
- Design in spreads: [2|3] [4|5] [6|7] [8|9] [10|11]; cover (1) and back (12) stand alone.
- Dark rhythm: Pine Green on the cover, one inner chapter opener and the back; Soft Mint for the product chapter; Pure White elsewhere. Never two dark pages facing each other in more than one spread.
- One brand moment per page: Core Flow Hero (cover only), Core Corner (chapter openers), Core Arches (back, framing a QR on a white tile), graphic elements (Number Holder for steps, Bullet for lists). The 2026-11 reference edition (motif table) is archived and must be rebuilt.
- Folio: outer-bottom corner, 5.6 mm above the trim, page number (Geist Bold 7.5 pt) + section name (eyebrow style); Charcoal on light, Soft Mint on dark. Blind folio where a pattern occupies that corner.

### 3.4 A4 / Letter one-pager `[Repo]`

- Margins 12 mm (safe), 3 mm bleed. 12 columns, 6 mm gutter.
- Side 1: Pine Green or Forest Green header band 55-65 mm (eyebrow `t.a.c x {Company}` in Soft Mint, header in white `print.display`), Pure White body: "What we heard" (left 7 cols), "Closest thing we have built" as a Soft Mint card (right 5 cols) with one stat tile.
- Side 2: 6-week table full width (Charcoal header text, Soft Mint zebra), "How we engage" and "Enterprise-safe" in two columns, Pine Green footer band 30 mm with contact and QR (white tile).
- Must survive a greyscale copier: Forest Green and Pine Green read as mid and dark grey; text never sits on Mint Green.

### 3.5 ID card (CR80, 85.6 x 54 mm portrait) `[Repo]` (not in the VIG, N-30)

- Top 40%: Pine Green with white horizontal logotype and Core Corner at 30%.
- Bottom 60%: Pure White with photo (square, `radius.frame`), name (Geist Bold 11 pt), role (Manrope 8 pt), employee ID (Geist Mono 8 pt), Forest Green strip at the bottom edge.
- Back: return address, full-colour logomark, barcode/QR area.

### 3.6 A4 landscape tri-fold brochure (A-R06) `[Repo]`

Panel map, margins and fold rules carry over from the 2026-11 spec (panel margins 9 mm from folds and trims, 11 mm top, 10 mm bottom; no pattern crosses a fold). Visual treatment: cover and inside-left Pine Green, product panel Soft Mint, others Pure White; one pattern per panel (Hero on the cover, Arches on the back framing the QR).

---

## 4. Documents (proposals, SOWs, case studies)

- A4 portrait for EU and India accounts, Letter for US. Margins 20 mm, 12 columns.
- **Cover page:** Pine Green full page, horizontal logotype (white) top-left, title in Soft Mint `print.display` (two-tone allowed: key word in Mint Green at display size only), client name and date in white, Core Flow Hero crop bleeding off the bottom-right in Soft Mint at 30%.
- **Inner pages:** Pure White. Eyebrow + H1 per section. Body Manrope 10/14 pt Charcoal.
- **Running footer:** `t.a.c x {Client} | {Document} | {date}` left, page `n / N` right, `print.caption` Graphite Grey.
- **Tables:** header row Pine Green with white Geist Bold text, rows with Soft Mint zebra, no vertical rules, Graphite Grey 40% horizontal rules.
- **Word styles (Microsoft 365):** Title = Geist ExtraBold 28 pt Charcoal; Heading 1 = Geist Bold 18 pt Charcoal; Heading 2 = Geist Bold 13 pt Pine Green; Normal = Manrope 10.5 pt Charcoal, line spacing 1.4; Caption = Manrope 8 pt Graphite Grey.

---

## 5. Social

### 5.1 Feed post (1080 x 1350, 4:5) `[Measured]` ratio from the VIG

- 6 columns, 72 px margin, 24 px gutter `[Repo]`.
- Horizontal logotype (white or full colour) top-left, at least 180 px wide.
- Optional tag (pill, C-06) above the headline.
- Headline in Geist Bold 88-110 px, max 4 lines, left-aligned; optional last word in Soft Mint (on Charcoal) or a second weight; subline in Soft Mint or white, 32-40 px.
- Supporting pattern (Core Arches for events, hiring and culture) bleeding off one corner, never under text.
- Bottom row: URL left, CTA pill or handle right (28 px minimum), optional rule above (Soft Mint 40%, 2 px).
- Backgrounds: Forest Green (brand, hiring), Charcoal (events, talks), Pine Green, Pure White or Soft Mint. Alternate across a posting week.

### 5.2 Carousel (1080 x 1350 per page, exported as PDF)

- Page 1 = S-01 cover adapted to portrait. Last page = S-12 closing with a single call to action.
- Page counter top-right (`3 / 8`) in eyebrow style.
- Max 30 words per page.

### 5.3 LinkedIn banner (1584 x 396) and other sizes

Detailed per-platform sizes and safe zones: `brand/elements/applications/linkedin-creatives.md` and `social-media.md` (sizes beyond the 4:5 post are `[Repo]`, N-24).

### 5.4 Email signature

`brand/artifacts/email.md` (A-E01) and `brand/elements/applications/email-signatures.md`.
