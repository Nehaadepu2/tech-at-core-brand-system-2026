---
title: Design review checklist (by application)
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# Design Review Checklist

For reviewers (people or AI) after the compliance checklist passes. Pick the section for the application. Each line names its rule source.

## Presentations (`brand/elements/applications/presentations.md`)
- [ ] Opens with S-01, closes with S-12; dividers alternate light and dark (layout-patterns 2.3)
- [ ] Slide title 54 px H2 at the measured position; eyebrow 16 px; footer on every content slide
- [ ] Max two dark slides in a row; one Hero slide besides the cover
- [ ] Two-tone cover title uses the right accent for its background (brand-design-system 10.1 rule 4)

## Social and LinkedIn (`social-media.md`, `linkedin-creatives.md`)
- [ ] 4:5 (1080 x 1350) unless the format says otherwise; logo top-left at 180 px+
- [ ] One headline, one CTA, one pattern in a corner; max 30 words
- [ ] Labels and URLs 28 px+ (bold if on Forest Green); alt text written

## Documents and letters (`proposals.md`, `business-documents.md`, `letterheads.md`)
- [ ] Word styles per layout-patterns 4; tables per C-10
- [ ] Intensity 1 documents: no patterns, images or dark pages; prints in greyscale
- [ ] Letterhead: Forest Green header band, footer data from `brand/data/`; no ghost watermark (N-28)

## Print (`print-materials.md`, `business-cards.md`)
- [ ] Bleed 3 mm, safe zone 5 / 12 mm; CMYK via printer profile; hard proof (N-01)
- [ ] Vector logos and patterns; pattern lines at least 0.25 pt
- [ ] Business card follows the VIG front and back; no placeholder phone number

## Web and UI (`website.md`, `landing-pages.md`, `ui-screens.md`)
- [ ] `tokens.css` and `fonts.css` used; no raw hex
- [ ] Breakpoints per `brand/elements/layout/responsive-behaviour.md`; touch targets 44 px
- [ ] Focus states visible; errors use icon + text (no red)

## Merchandise (`merchandise-goodies.md`, `t-shirts.md`, `diary.md`)
- [ ] Logomark only (goodies, T-shirts); Pine Green or Soft Mint products; correct logo colourway
- [ ] Supplier colour approval recorded (N-25)

## Imagery (`brand/elements/imagery/`)
- [ ] All four VIG principles; no text on photos beyond allowed captions
- [ ] Source, licence and consent recorded
