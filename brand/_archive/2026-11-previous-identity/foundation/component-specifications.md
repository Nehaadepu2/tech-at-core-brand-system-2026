---
title: Component specifications (collateral building blocks)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, components, slides, print, collateral]
---

# Component Specifications

The reusable building blocks of every slide, page and post. Each has an ID so templates and reviews can reference it (`uses C-04`).

Sizes are given for slides (px on 1920 x 1080), print (pt / mm, A4 unless noted) and social (px on 1080 wide). Token names refer to `design-tokens.md`.

---

## C-01 Logo lockup

| | |
|-|-|
| **Variants** | Logomark dark / light, horizontal, horizontal with tagline (`brand-design-system.md` section 2) |
| **Placement** | Cover and closing: top-left or centred-left. Content slides: none (footer carries the brand). Print: front cover, back cover, footer band. Social: bottom-left. |
| **Size** | Slide cover: mark 72-96 px. Print: mark 10 mm minimum, 14-18 mm typical on A4. Social: horizontal at least 140 px wide. |
| **Clearspace** | Mark: 1/3 of its width. Horizontal: 1/2 of mark height. |
| **Rules** | Master files only. Never retype `tech.at.core` in a font to fake the wordmark. Never recolour. Light version on Pine Teal. |

## C-02 Eyebrow label

Small uppercase label above a title that says which section you are in.

| | Slide | Print | Social |
|-|-------|-------|--------|
| Font | Geist 600, UPPER, +4% tracking | Geist 600, UPPER, +6% | Geist 600, UPPER, +6% |
| Size | 14 px | 8 pt | 24 px |
| Colour on light | Earth Walnut | Earth Walnut | Earth Walnut |
| Colour on Pine Teal | Fresh Mint | Fresh Mint | Fresh Mint |
| Spacing below | 48 px to title | 4 mm | 24 px |

Content: 1-3 words. `PROOF`, `HOW WE WORK`, `BOSCH · MANUFACTURING`. Never a sentence.

## C-03 Title block

Eyebrow (C-02) + title + optional one-line standfirst.

- Title: `slide.h1` / `print.h1`, Pine Teal on light, white on Pine Teal. Title case for slide titles, sentence case for print headings `[Repo]` (sentence case reads less like a brochure).
- Max 2 lines. If it wraps to 3, rewrite it.
- Standfirst: `slide.body` Slate, max 1 line, 32 px below title.
- Titles state the point, not the topic: "Pilots stall at the data layer", not "Challenges".

## C-04 Stat tile

One number, one label, one source.

```
 ┌───────────────────┐
 │ {n}%              │  ← Geist 700, slide.stat (96 px) / print.stat
 │ {what improved,   │  ← Manrope 400, body-sm, Slate, max 2 lines
 │  in plain words}  │
 │ {CLIENT · YEAR}   │  ← eyebrow style, Earth Walnut (source tag)
 └───────────────────┘
```

- Background: white card on Canvas, or no card on Pine Teal (number in Fresh Mint, label white).
- Radius `radius.card`, padding 32 px (slide) / 4 mm (print).
- 2-4 tiles per row, equal width. Never 5.
- **Every number traces to a file in `proof/`.** No source, no tile (non-negotiable #1, `context.md`).

## C-05 Card

The container for pillars, case study summaries and grouped content.

- White on Canvas, or `pine-teal-dark` on Pine Teal. No borders when the fill contrasts; 1 px `pine-teal-20` border when it does not.
- Radius `radius.card`. Padding 40 px (slide) / 5 mm (print).
- Optional top element: icon (C-08) at 40 px, or a 6 px tall secondary-colour bar across the top edge to colour-code a group.
- No shadows.

## C-06 Pill / tag

From the VIG "Tagline" pill.

- Pine Teal fill, Fresh Mint text, Geist 600, `radius.pill`.
- Slide: 28 px text, 16 x 28 px padding. Print: 9 pt text, 2 x 4 mm padding.
- Inverse (on Pine Teal): Fresh Mint fill, Pine Teal text.
- Use for: labels on a visual, "NEW", sector tags. Max 2 per slide.

## C-07 Connector annotation

From the VIG core values page.

- 2 px line (0.5 pt print), Pine Teal or Earth Walnut, right-angled elbows only.
- Round dot terminal, 10 px (2 mm), at both ends or the label end.
- Use to label parts of a diagram or product screenshot. Max 4 per slide.

## C-08 Icon

- Line icons only (`brand-design-system.md` section 5). Lucide until a custom set exists.
- Sizes: 24, 32, 40, 48 px on slides. 5-8 mm in print. Stroke scales with size, stays visually equal across one artifact.
- Colour: Ink or Pine Teal on light, white on Pine Teal. Optional: icon sits inside a 64 px circle of one secondary colour (as in the VIG core-values puzzle).
- Icons support a label; they never replace one.

## C-09 Process steps

- 3-5 numbered steps along a horizontal (slide, landscape print) or vertical (A6, social) line.
- Number: Geist 700 in a 48 px circle, Pine Teal fill, white numeral. Active/featured step: Fresh Mint fill, Pine Teal numeral.
- Line: 2 px Pine Teal between circles.
- Each step: h3 title + max 15 words body.
- **AI-step accent:** all number circles Pine Teal with white numerals; only steps where AI does the work get Fresh Mint with Pine Teal numerals. No legend when the step text says it.
- **Outcome chip:** a `mint-20` chip under a step ("You get ...") states the deliverable.

## C-10 Table

- Header row: Pine Teal fill, white Geist 600, `slide.body-sm` / 9 pt.
- Body rows: Manrope 400, Ink, zebra `pine-teal-05`. No vertical rules. Horizontal rule 1 px `pine-teal-20` optional.
- Numbers right-aligned, Geist 500, tabular figures.
- Max 6 rows on a slide. More rows go to an appendix or a document.

## C-11 Quote

- Opening mark: Geist 900, 160 px, Fresh Mint (on Pine Teal) or Soft Sky (on light).
- Quote text: Geist 500, 40 px slide / 14 pt print, Pine Teal or white.
- Attribution: eyebrow style, name + role + company. Only with written permission on file (log it in the case study file in `proof/`).

## C-12 QR block

- QR in a white square tile, quiet zone at least 4 modules, Pine Teal modules (contrast tested with two phones before print).
- Minimum 20 mm (print), 160 px (screen).
- Short readable URL under it (`t.a.c/{event-slug}`), Geist 600, Pine Teal.
- One QR per side of any print piece. Always a per-event or per-account tracked URL, or the person's LinkedIn or booking link; never the homepage (`playbooks/event-attendance.md`).
- At intensity 3 the tile may sit inside an M3 or M4 loop motif (the fingerprint frame); the loops must not enter the tile.

## C-13 Footer

- Slide: `t.a.c {deck name}. {year}` left (year semibold), page number right. `slide.footer`. Slate on light, white on Pine Teal.
- Print: folio at the outer-bottom corner (page number Geist 700 7.5 pt + section name in eyebrow style; Earth Walnut on light, Fresh Mint on dark). Blind folio on pages where a motif occupies that corner. Documents add the running footer from `layout-patterns.md` section 4.
- Confidential decks: append `· Confidential` after the deck name.

## C-14 Pattern block

- Core Flow Hero: covers, one hero slide per deck, booklet cover, document cover. Crops off 2-3 edges.
- Core Flow Ambient: 5-10% opacity behind content, never behind body text that is smaller than 24 px / 10 pt.
- Core Flow Focus: one shape (ring, stadium loop, sparkle cluster) beside a key message or product shot.
- Use only the official artwork (`brand/patterns/interim/` until masters arrive) and the named motifs M1-M6 (`brand-design-system.md` 6.2); rules in 6.3. In HTML templates use the `motif()` / `motif_box()` helpers in `brand/templates/html/print/render_print.py`.

## C-15 Ghost `t`

- The logomark letterform at 800-1200 px tall, cropped off the right edge (cover) or left edge (content background).
- On Pine Teal: Ghost Teal `#1E4E44`. On Canvas: `pine-teal-10` `#E7ECEB` or pale Soft Sky.
- One per slide, never combined with a Core Flow pattern on the same slide.

## C-16 Photo frame

- Bleeds off one edge, or sits in a `radius.frame` rounded rectangle.
- Never text over a photo. Pair with a Pine Teal panel.
- Real photos only (`imagery.md` section 2). Client sites only with permission recorded in `proof/`.

## C-17 Partner and client logo row

- Client logos (BMG, Bosch, Zeiss, TLB, Lean Apps) only with permission noted in `proof/`.
- All logos in one colour: Pine Teal on light, white on Pine Teal. Never mixed brand colours in a row.
- Equal optical height, not equal width. Spacing at least the t.a.c horizontal clearspace.
- Partner badges (Anthropic, AWS) follow the partner's own rules; they override ours for their mark.
