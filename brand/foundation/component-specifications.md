---
title: Component specifications (collateral building blocks)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, components, slides, print, collateral]
---

# Component Specifications

The reusable building blocks of every slide, page and post. Each has an ID so templates and reviews can reference it (`uses C-04`). IDs are unchanged from the 2026-11 system; their visual treatment follows the 2026-12 VIG.

Sizes are given for slides (px on 1920 x 1080), print (pt / mm, A4 unless noted) and social (px on 1080 wide). Token names refer to `design-tokens.md`. Where a component is shown in the VIG, the VIG frame is named; everything else is `[Repo]`.

---

## C-01 Logo lockup

| | |
|-|-|
| **Variants** | Logomark (full colour / white), horizontal logotype, horizontal logotype with tagline (`brand/elements/logo/`) |
| **Placement** | Cover, closing, social: top-left. Content slides: none (footer carries the brand). Print: header band or top-left; business card front centred-left. |
| **Size** | Slide cover: horizontal logotype 260-320 px wide. Social: at least 180 px wide. Print: logomark 10 mm minimum; horizontal 30 mm minimum (N-02). |
| **Clearspace** | Logomark: 1/3 of its width. Horizontal: 1/2 of mark height. |
| **Rules** | Files from `brand/logos/` only. Never retype `tech.at.core`. Never recolour. White version on Forest Green, Pine Green, Charcoal and photography. |

## C-02 Eyebrow label `[Measured]` (VIG content pages)

| | Slide | Print | Social |
|-|-------|-------|--------|
| Font | Geist 600, UPPER, +4% | Geist 600, UPPER, +6% | Geist 600, UPPER, +6% |
| Size | 16 px | 8 pt | 24 px |
| Colour on light | Charcoal | Charcoal | Charcoal |
| Colour on Pine Green / Charcoal | Soft Mint (or Mint Green) | Soft Mint | Soft Mint |
| Spacing below | 64 px to the title top | 4 mm | 24 px |

Content: 1-3 words (`LOGO`, `HOW WE WORK`, `MANUFACTURING`). Never a sentence.

## C-03 Title block

Eyebrow (C-02) + title + optional one-line standfirst.

- Title: `slide.h2` (54 px Geist Bold) on content slides, `slide.h1` (72 px ExtraBold) on statement and feature slides; `print.h1` in print. Charcoal on light, white on dark.
- Max 2 lines. If it wraps to 3, rewrite it.
- Standfirst: `slide.body` Charcoal, max 1 line, 40 px below the title.
- Titles state the point, not the topic.

## C-04 Stat tile

```
 ┌───────────────────┐
 │ {n}%              │  ← Geist 700, 96 px slide / 32 pt print, Forest Green (large text)
 │ {what improved,   │  ← Manrope 400, 20 px, Charcoal, max 2 lines
 │  in plain words}  │
 │ {CLIENT · YEAR}   │  ← eyebrow style, Graphite Grey (source tag)
 └───────────────────┘
```

- Background: Soft Mint card on white pages, white card on Soft Mint or Warm Off-White pages; no card on Pine Green (number in Mint Green, label white).
- Radius `radius.card`, padding 32 px (slide) / 4 mm (print). 2-4 tiles per row, equal width.
- **Every number traces to a file in `proof/`.** No source, no tile.

## C-05 Card

- Soft Mint on white pages; white on Soft Mint / Warm Off-White pages; Pine Green on Charcoal pages. No border when the fill contrasts; otherwise 1 px `border.default`.
- Radius `radius.card`. Padding 40 px (slide) / 5 mm (print).
- Optional top element: icon (C-08) at 40 px, or a graphic element (Number Holder) for numbered cards.
- No shadows.

## C-06 Pill / tag `[Measured]` (VIG social posts)

| Variant | Fill | Text | Use |
|---------|------|------|-----|
| Tag (on dark) | Mint Green | Charcoal | Topic tags ("Tech Talks") |
| Button (primary) | Forest Green | Pure White, 20 px+ medium (large text) | "Register Now" |
| Button (on Forest Green) | Soft Mint | Forest Green, 20 px+ medium (large text) | "Apply Now" |
| Tag (on light) `[Repo]` | Soft Mint | Pine Green | Sector tags in documents |

- Manrope 500, `radius.pill`. Slide: 24 px text, 12 x 28 px padding. Social: 28-32 px text. Print: 8 pt text, 1.5 x 4 mm padding (large-text rule applies: white on Forest Green only at 14 pt bold or larger in print, so use Pine Green fill for small print buttons).
- Max 2 per slide or post. The Pill Frame graphic element (line version) is decorative, not a button.

## C-07 Connector annotation

- 2 px line (0.5 pt print), Charcoal or Pine Green, right-angled elbows only.
- Round dot terminal, 10 px (2 mm). Max 4 per slide.

## C-08 Icon

- Outline icons only (`brand/elements/iconography/iconography.md`), 16 px grid, stroke about 1/16 of size.
- Sizes: 16, 20, 24, 32, 48 px on screen; 24-48 px on slides; 4-8 mm in print.
- Colour: Charcoal on light, white on Forest Green / Pine Green / Charcoal. One colour per icon.
- Optional container: 64 px Soft Mint circle (on white) or 64 px Pine Green circle with white icon. Icons support a label; they never replace one.

## C-09 Process steps

- 3-5 numbered steps along a horizontal (slide, landscape print) or vertical (A6, social) line.
- Number: Geist Bold 22 px white in a 48 px Forest Green circle, or the Number Holder graphic element with a Charcoal numeral.
- Line: 2 px Charcoal (or Graphite Grey) between markers.
- Each step: 24 px subhead + max 15 words body.
- **AI-step accent:** only steps where AI does the work get a Mint Green marker with a Charcoal numeral. No legend when the step text says it.
- **Outcome chip:** a Soft Mint pill under a step ("You get ...") in Pine Green text.

## C-10 Table `[Measured]` (VIG hierarchy and contents tables)

- Header row: text in Geist Bold, Charcoal, with a 2 px Charcoal rule under it (VIG style), or a Pine Green fill with white text in documents.
- Body rows: Manrope 400, Charcoal; Graphite Grey 40% hairline rules between rows; optional Soft Mint zebra. No vertical rules.
- Numbers right-aligned, Geist 500, tabular figures. Max 6 rows on a slide.

## C-11 Quote

- Opening mark: Geist 800, 160 px, Forest Green (on light) or Mint Green (on dark).
- Quote text: Geist 500, 40 px slide / 14 pt print, Charcoal or white.
- Attribution: eyebrow style. Only with written permission on file in `proof/`.

## C-12 QR block

- QR in a white square tile, quiet zone at least 4 modules, Charcoal or Pine Green modules.
- Minimum 20 mm (print), 160 px (screen). Short readable URL under it, Geist 600.
- One QR per side. Always a tracked or personal URL, never the homepage.
- May sit inside a Core Arches or Mark Full frame at intensity 3; lines never enter the tile.

## C-13 Footer `[Measured]` (every VIG page)

- Slide: `t.a.c {deck name}. {year}` left (Manrope 20 px, year SemiBold), page number right (24 px). Charcoal on light, white or Soft Mint on dark.
- Print: folio at the outer-bottom corner (page number Geist Bold 7.5 pt + section name in eyebrow style; Charcoal on light, Soft Mint on dark). Blind folio where a pattern occupies that corner.
- Confidential decks: append `· Confidential` after the deck name.

## C-14 Pattern block

- **Core Flow Hero:** covers, title slides, key visual sections. 100% opacity. One per layout. Bleeds off 1-3 edges.
- **Core Flow Ambient:** 10-15% opacity behind content; never behind body text if it reduces contrast.
- **Core Split / Core Arches / Core Corner:** per `brand/elements/patterns/`.
- Official artwork only (`brand/patterns/interim/` until masters arrive, N-17).

## C-15 Graphic element

- One or two per layout (`[VIG]`), from `brand/graphic-elements/interim/`.
- One approved colour per element (Charcoal, Forest Green or Pine Green on light; Soft Mint, Mint Green or white on dark).
- Per-element rules: `brand/elements/graphic-elements/`.

The 2026-11 "Ghost `t`" component is deprecated. A ghost letterform appears once in the VIG (letterhead watermark); not approved until N-28 is answered.

## C-16 Photo frame

- Bleeds off one edge, or sits in a `radius.frame` rounded rectangle.
- Small numbered captions on photos are allowed (the VIG imagery page uses a dark pill with "01 Natural Light"); no other text over a photo.
- Imagery per `brand/elements/imagery/`.

## C-17 Partner and client logo row

- Client logos only with permission noted in `proof/`.
- All logos in one colour: Charcoal on light, white on dark. Equal optical height. Spacing at least the t.a.c horizontal clearspace.
- Partner badges (Anthropic, AWS) follow the partner's own rules.
