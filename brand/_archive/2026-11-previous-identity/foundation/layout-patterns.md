---
title: Layout patterns (formats, grids, page templates)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, layout, grid, slides, print, social, templates]
---

# Layout Patterns

Every format this repo produces, its grid, and the page templates that sit on it. Built from the VIG's own page anatomy (the VIG is a 1920 x 1080 slide system, so its pages are the reference slide templates).

Values come from `design-tokens.md`. Components (eyebrow, stat tile, footer, etc.) are specified in `component-specifications.md`.

---

## 1. Format registry

Moved to the artifact catalogue in `brand/artifacts/README.md` (every artifact type, ID, format, word budget, spec location). This file owns grids and page templates only.

---

## 2. Slides (16:9, 1920 x 1080)

### 2.1 Frame `[Measured]`

```
 ┌──────────────────────────────────────────────────────────────┐
 │ 64                                                       64  │
 │  EYEBROW LABEL                                     (logo opt)│  ← top 64 px
 │                                                              │
 │  Slide Title (h1)                                            │  ← +48 px
 │                                                              │
 │  Body column, max 880 px      │   Visual / pattern / data    │  ← +32 px
 │                               │                              │
 │                               │                              │
 │                                                              │
 │  t.a.c Growth. 2026                                      12  │  ← baseline 1000 px
 └──────────────────────────────────────────────────────────────┘
```

- 12 columns, 64 px outer margin, 32 px gutter (column width about 117 px).
- Text sits in the left 6-7 columns. Visuals take the right 5-6. The VIG never centres body text.
- Footer: left, `t.a.c {deck name}. {year}` (year in semibold). Right: page number. Both `slide.footer`.
- Optional: horizontal logotype top-right on the cover and closing slides only. Not on every slide; the footer already carries the brand.

### 2.2 Slide templates

Each template names its VIG source frame. Implemented as code templates for both candidate deck tools: PowerPoint (`brand/templates/pptx/`) and HTML (`brand/templates/html/deck/`). Which one is the tool of record is decided by the D-02 pilot (`brand/templates/pilot/`).

| ID | Template | Background | Anatomy | VIG source |
|----|----------|------------|---------|-----------|
| **S-01** | Cover | Pine Teal | Small `tech.at.core` wordmark (white) top-left. `slide.display` title in Fresh Mint, up to 3 lines, uppercase. Ghost `t` in Ghost Teal cropped off the right edge. Footer in white. **Intensity 2 variant (S-01b):** same, but title in display size, sentence case, max 2 lines. | `vig-00-cover.png` |
| **S-02** | Agenda / contents | Fresh Mint, full bleed | `slide.display` "AGENDA" in Pine Teal. 3 x 2 grid of items: number in Geist 48 Pine Teal, title `slide.h3`, one-line description `slide.body-sm` Slate. Intensity 3 only. **Intensity 2 variant (S-02b):** Canvas background, "Agenda" in `slide.h1` Pine Teal, same grid. | VIG table of contents |
| **S-03** | Section divider | Pine Teal | `slide.display` section name in Fresh Mint top-left. One or two lines of `slide.body-sm` white under it. `slide.mega` section number in Fresh Mint, bottom-right, bleeding off the bottom edge. | "BRAND MODEL 01", "LOGO 02" |
| **S-04** | Text + visual | Canvas | Eyebrow, h1, body in left 6 cols. Visual (diagram, photo, product screen) in right 6 cols on a white card or bleeding off the right edge. Optional ambient pattern or concentric arcs at 5-10%. | Brand model, Primary logotype |
| **S-05** | Statement | Canvas or Cream | Eyebrow, then one sentence in `slide.h1` scaled up to 72 px, max 2 lines. Nothing else. | (derived) |
| **S-06** | Stat row | Canvas | Eyebrow, h1, then 3-4 stat tiles across the full width. Each number must trace to `proof/`. | (derived) |
| **S-07** | Three pillars | Canvas | Eyebrow, h1, three equal white cards with icon, h3, body-sm. | (derived from core values) |
| **S-08** | Case study | Canvas | Left: eyebrow (client sector), h1 (outcome, not client name), Challenge / What we built / Result in h3 + body-sm. Right: one real image or diagram plus one stat tile. | (derived) |
| **S-09** | Process / timeline | Canvas | Eyebrow, h1, 3-5 numbered steps on a horizontal connector line (Pine Teal 2 px, dot terminals). | Core values connectors |
| **S-10** | Colour feature | Mint Tint | For a single concept with a big visual. Text left, large brand-colour shape right, cropped. | Colour pages |
| **S-11** | Pattern hero | Canvas | Core Flow Hero pattern bleeding off 2-3 edges, short h1 or quote in the clear area. Use at most once per deck. | `vig-10-pattern-hero.png` |
| **S-12** | Closing | Pine Teal | Horizontal logotype with tagline (light version), centred-left. Contact line: name, email, booking QR in a white tile. | Horizontal logotype |

### 2.3 Deck rhythm `[Repo]`

- Open with S-01, close with S-12. Use S-03 dividers only in decks over 12 slides.
- No more than two Pine Teal slides in a row. Light slides are the default; dark slides are punctuation.
- One idea per slide. If a slide needs more than about 40 words of body, split it or move the detail to speaker notes.

---

## 3. Print

All print files: CMYK, 300 dpi, 3 mm bleed, fonts embedded (full spec in `print-and-production.md`).

### 3.1 A6 mini booklet (105 x 148 mm)

```
  ┌─ 3 mm bleed ─────────────┐
  │ ┌─ trim 105 x 148 ─────┐ │
  │ │ ┌─ safe 5 mm ──────┐ │ │
  │ │ │ EYEBROW          │ │ │
  │ │ │ Headline         │ │ │
  │ │ │                  │ │ │
  │ │ │ body per A-R01   │ │ │
  │ │ │ body 9/12.5 pt   │ │ │
  │ │ │                  │ │ │
  │ │ │ visual / stat    │ │ │
  │ │ │              p.4 │ │ │
  │ │ └──────────────────┘ │ │
  │ └──────────────────────┘ │
  └──────────────────────────┘
```

- Inner margin (spine side): 8 mm, so text is not swallowed by the fold. Outer, top, bottom: 6 mm (at least 5 mm safe).
- 4 columns, 4 mm gutter.
- **Design in spreads, not pages:** [2|3] [4|5] [6|7] [8|9] [10|11] are seen together; cover (1) and back (12) stand alone.
- **Dark rhythm:** Pine Teal on pages 1, 4, 7 and 12 (never two dark pages facing each other in more than one spread); Mint Tint for the product chapter (niha, pages 10-11); Canvas elsewhere.
- **One brand moment per page** (`brand-design-system.md` 9), chosen for meaning. Reference edition (BTS 2026, 12 pages):

| Page | Template | Background | Brand moment |
|------|----------|-----------|--------------|
| 1 Cover | Logo with tagline, display title (29 pt, Mint caps), event line under the title | Pine Teal | **M1 bend** from the bottom-right corner (same gesture as the business card front) |
| 2 Problem | "Made for" panel (white card, writing line, "Name · Company" field label in eyebrow style, Slate) at the top; statement and body below | Canvas | **Typographic:** display statement 23 pt with `mint-20` highlight on the key phrase |
| 3 Gate path | "Pilot" stop, four numbered gates on a Pine Teal line (Mint numerals, Pine Teal line icons on `mint-20` tiles, title + one line each), solid "Production" stop, Pine Teal callout | Canvas | **The gate path** (monochrome, one accent) |
| 4 Pillars | Three items with dividers | Pine Teal | **Numerals** 01 / 02 / 03, Geist 900 26 pt, Fresh Mint |
| 5 Layers | Lede + hub diagram: solid Pine Teal "Start here" card linked to four numbered white cards | Canvas | **The hub diagram** (monochrome) |
| 6 Workflow | Compact steps | Canvas | **AI step accent:** Pine Teal steps, only the AI step in Fresh Mint |
| 7 Principles | Mint check rows | Pine Teal | **Mint checks on Ghost Teal discs** |
| 8 Plan | Steps with `mint-20` "You get" outcome chips | Canvas | **M1 bend** rising from the bottom outer corner (blind folio) |
| 9 Proof | Statement + next-step card | Canvas | **M3 loops** from the bottom outer corner, the opaque next-step card over them (blind folio) |
| 10 Product | Icon rows (Pine Teal line icons on white discs) | Mint Tint | **M6 sparkles** at the top, spine side ("coming soon") |
| 11 Product flow | Steps, chips, QR | Mint Tint | **M5 ring** cropped at the bottom outer corner (blind folio) |
| 12 Back | Every attendee (name, role in Mint, email, phone; the niha lead marked "leads niha"), scan label naming the QR's person, mark + parent line on the folio line | Pine Teal | **M3 loops framing the QR** (same gesture as the card back) |

- **Folio:** outer-bottom corner, 5.6 mm above the trim (inside the cutting-safe zone), page number (Geist 700 7.5 pt) + section name (eyebrow style); Earth Walnut on light, Fresh Mint on dark. **Blind folio** (no folio) on pages whose bottom outer corner carries a motif.
- Leave a clear 50 x 15 mm area on the inside front cover for the handwritten name (the playbook asks for this). Canvas or white, no pattern.

### 3.2 A4 / Letter one-pager

- Margins 12 mm all sides (safe), 3 mm bleed. 12 columns, 6 mm gutter.
- **Side 1, their problem:** Pine Teal header band, full width, 55-65 mm tall: eyebrow `t.a.c x {Company}` in Fresh Mint, header in white `print.display`. Below on Canvas: "What we heard" (3 bullets, left 7 cols), "Why this stalls" (left 7 cols), "Closest thing we have built" as a white card in the right 5 cols with one stat tile.
- **Side 2, what we would do:** 6-week table full width (3 rows, 3 columns, `pine-teal-05` zebra), "How we engage" and "Enterprise-safe" in two columns, then a Pine Teal footer band 30 mm tall with Jay's name, email, phone and the booking QR in a white tile.
- Must survive a black-and-white office copier: test by printing in greyscale. Pine Teal reads as near-black, Fresh Mint as light grey, which is acceptable because Mint never carries text on light.

### 3.3 Business card (85 x 55 mm or 3.5 x 2 in)

- 3 mm bleed, 5 mm safe. 6 columns, 3 mm gutter.
Story: **the path leads to the person.** The front's ribbons (M1) sweep off the corner; the back's fingerprint loops (M3) frame the QR that connects to the person.

- **Front (Pine Teal):** horizontal logotype, light version, top-left, mark at least 10 mm wide. Name `print.h1` white, role in eyebrow style Fresh Mint, email and phone in white Manrope 7 pt at the bottom (people in India and many other markets expect contact details on the card). **M1 bend**, rotated 180 degrees, about 50 mm wide, sweeping in from the bottom-right and leaving through the right and bottom bleed; at least 3 mm clear of the contact text.
- **Back (Canvas):** the card line from `positioning/one-liner.md` (short form, set on three lines) top-left in Geist 600 9 pt Pine Teal; **M3 stadium loops** centred on the right trim edge at about 0.21 mm per pattern unit, bleeding top, bottom and right; the QR (20 mm white tile, Pine Teal modules) sits inside the innermost loop; "Scan to connect" bottom-left in eyebrow style. Nothing else.
- Finish: see `brand/artifacts/print.md` (A-R03).

### 3.4 A4 landscape tri-fold brochure (A-R06)

```
 OUTSIDE  ┌── flap 97 ──┬── back 100 ──┬── cover 100 ──┐
          │ problem +   │ six weeks +  │ logo, display │
          │ four gates  │ contact      │ line, event   │
          │             │   (M3 + QR)  │      M1 bend ↘│
          └─────────────┴──────────────┴───────────────┘
 INSIDE   ┌── left 100 ─┬── centre 100 ┬── right 97 ───┐
          │ who we are  │ how we build │ niha (M6)     │
          │ 01 02 03    │ layer hub    │ four layers   │
          │ (Pine Teal) │ 7 steps      │ gate + QR     │
          └─────────────┴──────────────┴───────────────┘
```

- Roll fold: the flap (97 mm) folds in first, the cover folds over it. Inside-left is seen first, next to the flap, so the two read as a pair (who we are + the problem).
- Panel margins 9 mm from folds and trims, 11 mm top, 10 mm bottom. 3 mm bleed on the sheet edges only.
- Backgrounds: cover and inside-left Pine Teal, inside-right Mint Tint (product), Canvas elsewhere.
- **No motif crosses a fold.** Motifs leave through a trim edge: cover M1 through the right and bottom trim, back M3 (turned upright) through the bottom trim, with the QR inside the innermost loop.

---

## 4. Documents (proposals, SOWs, case studies)

- A4 portrait for EU accounts, Letter for US. Margins 20 mm, 12 columns.
- Cover page: Pine Teal top half with title in Fresh Mint `print.display`, client name and date in white; Canvas bottom half with a Core Flow Hero crop bleeding off the bottom.
- Inner pages: white background (prints cleaner than Canvas on office printers). Eyebrow + h1 per section. Body Manrope 10/14 in Ink.
- Running footer: `t.a.c x {Client} | {Document} | {date}` left, page `n / N` right, `print.caption` Slate.
- Tables: header row Pine Teal with white Geist 600 text, rows `pine-teal-05` zebra, no vertical rules.
- Word styles (Microsoft 365): set Title = Geist 700 28 pt Pine Teal, Heading 1 = Geist 700 18 pt Pine Teal, Heading 2 = Geist 600 13 pt Pine Teal, Normal = Manrope 10.5 pt Ink, line spacing 1.4.

---

## 5. Social

### 5.1 LinkedIn post image (1080 x 1350)

- 6 columns, 72 px margin, 24 px gutter.
- Eyebrow top-left, one statement in `screen.display` scaled to 88-110 px, max 5 lines. Small horizontal logotype bottom-left, at least 140 px wide.
- Minimum text size 32 px. Test by viewing at 33% zoom.
- Alternate Pine Teal and Canvas backgrounds across a posting week so the feed has rhythm.

### 5.2 LinkedIn carousel (1080 x 1350 per page, exported as PDF)

- Page 1 = S-01 cover adapted to portrait. Last page = S-12 closing with a single call to action.
- Page counter top-right (`3 / 8`) in eyebrow style.
- Max 30 words per page.

### 5.3 LinkedIn banner (1584 x 396)

- Profile photo covers the bottom-left about 400 x 260 px on desktop, more on mobile. Keep that area to pattern only.
- Text in the right 60%, vertically centred. One line of `screen.h1` scaled to 48-56 px.

### 5.4 Email signature

Moved to `brand/artifacts/email.md` (A-E01).
