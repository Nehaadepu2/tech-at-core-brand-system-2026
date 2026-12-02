---
title: Specifications needing confirmation
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, open-questions, vig, designer]
---

# Specifications Needing Confirmation

Everything the 2026-12 VIG does not specify, specifies ambiguously, or contradicts. Each item has an ID (`N-xx`) used across the repo, the interim rule everyone follows until it is answered, and who can answer.

**How to close an item:** write the answer and date in the "Answer" column, change the affected value and its provenance tag in `brand/foundation/design-tokens.md` and the element documents, regenerate tokens (`python3 brand/templates/html/build_tokens.py`), update `BRAND_RULES_COVERAGE.md`, and log it in `CHANGELOG.md`.

**For AI agents:** if your task touches an open item, use the interim rule, say so in your summary ("used interim rule for N-02"), and never present the interim value as approved.

| ID | Topic | Question | Interim rule | Ask | Answer |
|----|-------|----------|--------------|-----|--------|
| N-01 | Colour | CMYK and Pantone values for all 8 colours are not in the VIG. | No CMYK in tokens; printer converts from hex with their profile; hard proof; Pantone advised for Mint Green on cards and merchandise. | Designer, printer | |
| N-02 | Logo | Horizontal logotype print minimum is printed as 10 mm (same as the logomark), which conflicts with its 120 px digital minimum. | Horizontal 30 mm; with tagline 40 mm. | Designer | |
| N-03 | Logo | Logomark clearspace is "1/3 of the logo's width": mark alone or app-icon tile? | Width of the mark alone. | Designer | |
| N-04 | Logo | No master files; only two colourways shown; no full-colour tagline lockup; no one-colour (Pine Green, Charcoal, black), embroidery or CMYK versions. | Interim vectors extracted from the VIG (`brand/logos/interim/`); do not create other colourways. | Designer | |
| N-05 | Colour | The VIG file renders off-palette colours (`#080809` near-black, `#1E1C1A` icons, `#F6FFF8` / `#FAFFFB` page tints). | Use Charcoal for all near-blacks; Soft Mint or Pure White for tints. | Designer | |
| N-06 | Colour | The cover uses a dark radial gradient (black to dark green). Brand device or presentation only? | Presentation only; no gradients. | Designer | |
| N-07 | Colour | Typography hierarchy table rules use `#0E3F3A` at 14% (the superseded Pine Teal). | Treat as a leftover; use `border.default`. | Designer | |
| N-08 | Logo | A `#D2D2D2` hairline surrounds the white logo tile on the logo page. Part of the app-icon design? | Presentation only; tile has no outline. | Designer | |
| N-09 | Accessibility | VIG social posts set small white text (URLs, details, button labels) on Forest Green (3.96:1, AA large only). | On Forest Green, text at least 24 px regular or 18.66 px bold; otherwise use Pine Green or Charcoal backgrounds. | Designer, Jay | |
| N-10 | Typography | Which weight is "X-Light" (Thin 100 or ExtraLight 200)? | ExtraLight 200. | Designer | |
| N-11 | Typography | Captions, buttons, labels, eyebrows, footers and SemiBold usage are not in the hierarchy. | `[Repo]` / `[Measured]` values in `design-tokens.md` 4.4. | Designer | |
| N-12 | Typography | Heading line height 1.0 for multi-line headings in running layouts. | Up to 1.1 when lines collide. | Designer | |
| N-13 | Typography | Letter spacing is not specified. | Display about -2% (measured), everything else 0; eyebrows +4%. | Designer | |
| N-14 | Iconography | Exact icon stroke weight and corner radius. | Stroke = 1/16 of icon size (measured); corner radius about 2/16 of grid. | Designer | |
| N-15 | Layout | No grid, breakpoints or web layout rules. | `[Repo]` grids in `brand/elements/layout/`. | Designer | |
| N-16 | Iconography | No icon library or full icon set. | Lucide (D-M4), scaled to the VIG stroke. | Designer | |
| N-17 | Patterns | No master files for Core Flow Hero, Ambient, Core Split, Core Arches, Core Corner. | Interim vectors extracted from the VIG (`brand/patterns/interim/`). | Designer | |
| N-18 | Graphic elements | No master files; colour rules for the 12 elements (drawn black in the VIG); VIG typos ("elelments", "frmaes"). | Interim vectors; one approved colour per element. | Designer | |
| N-19 | Patterns | Pattern line colour on Charcoal (grey in the VIG event post) and exact opacities on Forest Green and Pine Green. | Soft Mint at 30% on Charcoal and Pine Green; Mint Green at 30% on Forest Green. | Designer | |
| N-20 | Patterns | Rotation, mirroring and scale limits are not stated. | Hero and Ambient upright; supporting patterns 90-degree steps and mirroring; uniform scale only; min line 1 px / 0.25 pt. | Designer | |
| N-21 | Imagery | Source and licence of the VIG imagery examples (they look rendered); AI-generated imagery policy (D-05). | VIG images reference only; no AI images on external material. | Designer, Jay | |
| N-22 | Business card | Card size, stock, finish, print method; QR on card or not. | 85 x 55 mm (EU/IN), 3.5 x 2 in (US); soft-touch matte; no QR unless requested. | Designer, Jay | |
| N-23 | Letterhead | Paper size, margins, continuation pages. | A4, margins per `layout-patterns.md` 3.2; continuation pages with logomark only. | Designer | |
| N-24 | Social media | Formats beyond the 4:5 post (stories, banners, profile images, video). | `[Repo]` sizes in `brand/elements/applications/social-media.md`. | Designer, content lead | |
| N-25 | Merchandise | Production methods, logo sizes, garment and product colour matching, finishes (foil, deboss), other product colours. | Pine Green and Soft Mint products only; supplier lab dips; logomark only. | Designer, supplier | |
| N-26 | Logo | The mark in the horizontal lockup has a shorter `t` than the standalone logomark. Intentional? | Use each file as supplied; never swap marks. | Designer | |
| N-27 | Brand model | Canonical tagline casing and punctuation ("Tech that feels human." vs "Tech That Feels Human." vs `TECH THAT FEELS HUMAN`). | "Tech that feels human." in copy; caps only in the lockup artwork and merchandise. | Jay | |
| N-28 | Letterhead | A faint ghost letterform watermark appears behind the letter body. Approved device? Which letterform? | Do not use. | Designer | |
| N-29 | Brand foundation | Positioning, personality, voice and tone are not defined in the VIG. | Derived documents in `brand/elements/foundation/` marked partial; positioning from the GTM repo. | Jay | |
| N-30 | Applications | Website, UI, decks, documents, email signatures, ID cards, event materials and functional UI colours (error, warning) are not in the VIG. | `[Repo]` rules in `brand/elements/applications/`; no red or amber; errors shown with icon + text. | Designer, Jay | |
| N-31 | Diagrams | Diagram colour semantics for the new palette. | `[Repo]` proposal in `brand/foundation/diagrams.md` section 3. | Jay | |
| N-32 | Brand name | VIG mock-ups show `TechAtCore Pvt. Ltd.`, `hello@techatcore.com`, a Hyderabad address. Confirm legal entity and contact details. | Not printed until confirmed (`brand/data/company.json` `seen_in_vig_mockups`). | Jay | |
| N-33 | Typography | The core-values page sets statement text in grey on near-black (about 2.75:1). | Use Soft Mint on Charcoal or Pine Green (passes). | Designer | |
| N-34 | Logo | Naming: heading "Primary Logotype" vs body "Primary Logomark"; label "Primary Black Logotype" shows a full-colour mark. | Repo terms: "logomark", "horizontal logotype", colourways "full colour" and "white". | Designer | |

## Designer request list (send as one brief)

1. Master logo files for every variant and colourway, including one-colour, embroidery and full-colour tagline versions (N-04, N-26, N-34).
2. CMYK and Pantone values (N-01).
3. Pattern and graphic-element masters with colour and rotation rules (N-17 to N-20).
4. Icon set or library decision and stroke spec (N-14, N-16).
5. Type roles for captions, buttons, labels; letter spacing; X-Light mapping (N-10 to N-13).
6. Grid and responsive rules (N-15).
7. Business card, letterhead, social and merchandise production specs (N-22 to N-25, N-28).
8. Imagery source, licence and AI policy (N-21).
9. Confirm the off-palette and presentation-only values (N-02, N-03, N-05 to N-09, N-33).
10. Illustration style, if one is planned (`brand/illustrations/README.md`).
