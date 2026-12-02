---
title: Design restrictions (complete never-list)
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# Design Restrictions

Hard restrictions for humans and AI agents. Each has the reason and what to do instead. Source rules: `brand/foundation/design-rules.md` section 2 and the element documents.

| # | Restriction | Why | Instead | Source |
|---|-------------|-----|---------|--------|
| R-01 | No colours outside the 8-colour palette; no tints | VIG: "Always use the approved color values" | `brand/tokens/colors.json` | `[VIG]` |
| R-02 | No off-palette values sampled from the VIG file (`#080809`, `#1E1C1A`, `#F6FFF8`, `#FAFFFB`, `#0E3F3A`, `#D2D2D2`) | Rendering artefacts and presentation values, not tokens | Charcoal, Soft Mint, Pure White | `design-tokens.md` 1.2 |
| R-03 | No superseded identity (2026-11 or pre-2026) | Replaced by the 2026-12 VIG | 2026-12 foundation | D-M12 |
| R-04 | Nothing from `brand/_archive/` | Deprecated | Active folders | `brand/_archive/README.md` |
| R-05 | No logo changes: re-alignment, outlines, glows, skew, rotation, stretching, recolouring, retyping | VIG logo don'ts | Logo files, correct colourway | `[VIG]` p.5 |
| R-06 | No full-colour logo on Forest Green, Pine Green, Mint Green, Charcoal or busy photos | Greens disappear | White logo | `logo-on-dark-backgrounds.md` |
| R-07 | No logo below minimum size or inside clearspace violations | VIG minimums | 45 px / 10 mm mark; 120 px horizontal | `[VIG]` pp.3-4 |
| R-08 | No Mint Green text on light; no white or Soft Mint text on light | Contrast 1.05-1.59 | Charcoal / Pine Green | `design-tokens.md` 3 |
| R-09 | No body or small text in Forest Green or white on Forest Green | 3.96:1 is large-text only | Charcoal, Pine Green; larger/bolder text | `design-tokens.md` 3 |
| R-10 | No fonts other than Geist, Manrope (Geist Mono for code) | VIG typefaces | `brand/typography/files/` | `[VIG]` |
| R-11 | No Geist Black 900, no faux bold or italic | Not in the 2026-12 hierarchy | Bold 700 / ExtraBold 800 | `[VIG]` p.10 |
| R-12 | No gradients, drop shadows, glows, bevels, 3D | Flat identity | Flat colour fields | `[Repo]` |
| R-13 | No redrawn, generated or traced patterns or graphic elements | Official artwork only | Files in `brand/patterns/`, `brand/graphic-elements/` | `[Repo]` |
| R-14 | No more than one Core Flow Hero per layout | VIG | One Hero, or a supporting pattern | `[VIG]` p.12 |
| R-15 | No Ambient above 15% or behind body text where it reduces contrast | VIG | 10-15%, clear text areas | `[VIG]` p.13 |
| R-16 | No more than two graphic elements per layout | VIG | One or two | `[VIG]` p.15 |
| R-17 | No text on pattern lines; no pattern in logo clearspace | Legibility | Move pattern or text | `[Repo]` |
| R-18 | No multi-colour pattern lines | Monoline identity | One colourway per surface | `[Measured]` |
| R-19 | No filled, duotone, 3D or mixed-library icons | VIG: clean outlines | Outline icons, one set | `[VIG]` p.11 |
| R-20 | No illustrations, mascots, characters, clip-art | No illustration style exists | Patterns, graphic elements, diagrams | `[VIG]` |
| R-21 | No bright, saturated, blue-tinted or stock-cliché imagery | VIG: deep tones, never bright or saturated | Four VIG principles | `[VIG]` p.16 |
| R-22 | No AI-generated images on external material | D-05 open | Internal concepts labelled `AI concept` | `[Repo]` |
| R-23 | No centred or justified body text | Readability | Left-aligned | `[Measured]` |
| R-24 | No invented facts: numbers, client names, quotes, contact details | Credibility | `proof/`, `brand/data/` | `[Repo]` |
| R-25 | No prices on print pieces or one-pagers; no technology logo walls | GTM rules | Text lists, conversations | `[Repo]` |
| R-26 | No editing of generated token files | Single source | Edit `design-tokens.md` and regenerate | D-M10 |
| R-27 | No em dash characters in any output | Organisation instruction | Hyphen, comma, colon | Org rule |
| R-28 | No red, amber or other colours for errors and warnings | Not in palette (N-30) | Icon + text, Charcoal | `[Repo]` |
