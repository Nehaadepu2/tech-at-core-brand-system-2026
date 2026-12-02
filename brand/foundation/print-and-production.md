---
title: Print and production
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, print, export, cmyk, preflight, production]
---

# Print and Production

How a design becomes a file someone can print, email or post. Print cannot be hotfixed, so this file is strict.

---

## 1. Export matrix

| Artifact | Print file | Screen file | File name |
|----------|-----------|-------------|-----------|
| Letterhead | PDF/X-4, CMYK, 300 dpi, 3 mm bleed (printed stationery); Word template for typed letters | PDF, < 2 MB | `tac-letterhead-{geo}-print.pdf`; template `doc-letterhead.dotx` |
| ID card | PDF/X-4, CMYK, 300 dpi (600 dpi raster), 3 mm bleed | n/a | `tac-id-{firstname-lastname}.pdf` |
| Merchandise | Vector logo files (SVG/PDF) plus a placement sheet per item; supplier's colour matching (N-25) | n/a | `tac-merch-{item}-{YYYY-MM}.pdf` |
| Mini booklet | PDF/X-4, CMYK, 300 dpi, 3 mm bleed, crop marks, spreads off (single pages) | RGB PDF, < 10 MB | `tac-mini-booklet-{YYYY-MM}-print.pdf` / `-screen.pdf` |
| One-pager | PDF/X-4, CMYK, 300 dpi, 3 mm bleed | RGB PDF, < 5 MB | `tac-{account-slug}-{YYYY-MM-DD}.pdf` (screen), `-print.pdf` (print) |
| Business card | PDF/X-4, CMYK, 300 dpi (600 dpi for any raster), 3 mm bleed | n/a | `tac-card-{firstname-lastname}-{geo}.pdf` |
| Deck | n/a | PDF, < 10 MB, fonts embedded | `tac-{deck-name}-{YYYY-MM-DD}.pdf` (account decks: `tac-{account-slug}-{deck-name}-{YYYY-MM-DD}.pdf`) |
| Proposal, SOW, discovery recap | Only if printed: as one-pager | PDF, < 5 MB, tagged where the tool allows | `tac-{account-slug}-{document}-{YYYY-MM-DD}.pdf`; drafts add `-draft-v0x` |
| Case study (2-page) | PDF/X-4, CMYK, 300 dpi, 3 mm bleed (events only) | RGB PDF, < 5 MB | `tac-case-study-{client-slug}-{YYYY-MM}.pdf` (`-print.pdf` for print) |
| LinkedIn image | n/a | PNG (text-heavy) or JPG 85% (photo), sRGB | `{YYYY-MM-DD}-{slug}.png`; event posts `{YYYY-MM-DD}-{event-slug}-pre.png` / `-recap.png` |
| Event landing page | n/a | Under 1 MB first load; Open Graph image 1200 x 627 PNG | `og-{event-slug}.png` |
| Carousel | n/a | PDF, < 10 MB, sRGB | `{YYYY-MM-DD}-{slug}-carousel.pdf` |

Rules:

- **Two files for every print piece.** A CMYK PDF looks muddy on a laptop; an RGB PDF prints off-colour. Never email the print file.
- File names are kebab-case, no spaces (GTM repo `conventions.md`). The VIG source is `brand/tac-vig-2026-12.pdf`; the 2026-11 file was renamed on archiving.

## 2. Colour for print

- Convert using the printer's profile (ask them; typically **ISO Coated v2 / FOGRA39** in the EU, **GRACoL 2013** in the US, **FOGRA52 / PSO Uncoated v3** for uncoated stock).
- The VIG gives **no CMYK or Pantone values** (N-01). `design-tokens.md` lists none on purpose. The printer converts from hex with their profile; approve a hard proof.
- **Mint Green `#4EE796` is out of gamut.** It will print duller. Options, in order of preference: accept the shift after a hard proof; use a Pantone spot on business cards and merchandise (ask the designer for the match); keep Mint Green to small accents in print.
- **Forest Green `#00943C`** is a vivid green that also shifts in CMYK; proof it next to Pine Green on the actual paper.
- **Pine Green on uncoated stock** soaks in and darkens. Approve it on a proof of the actual paper.
- Rich black is not needed: our darks are Pine Green and Charcoal. Small Charcoal text prints as a single K value agreed with the printer (not four-colour).
- Total ink limit 300% (coated), 260% (uncoated).

## 3. Type for print

- Embed all fonts (Geist, Manrope). Chrome (HTML) and Canva PDF exports embed them; in PowerPoint and Word, turn on font embedding when saving. Check in the PDF properties.
- Body never below 8.5 pt. Nothing below 6.5 pt. No Light weights below 14 pt.
- No white text below 7 pt on Pine Green or Charcoal (it fills in).
- No white text below 14 pt bold on Forest Green (large-text contrast only, 3.96:1).
- No Mint Green text below 9 pt on Pine Green in print (the out-of-gamut shift reduces contrast).

## 4. Images

- 300 dpi at final size (600 dpi for business cards). Photos from a phone are fine if they are large enough at the printed size.
- Logos, icons, patterns and graphic elements as vectors (SVG / PDF), never screenshots. The interim files in `brand/logos/interim/`, `brand/patterns/interim/` and `brand/graphic-elements/interim/` are vectors extracted from the VIG; replace with masters when they arrive (N-04, N-17, N-18).
- QR codes as vectors. Test with two different phones from 30 cm on the printed proof.

## 5. Tools `[Repo]`

| Tool | Use it for | Notes |
|------|-----------|-------|
| **PowerPoint** (Microsoft 365) | Decks that are presented and edited (candidate tool of record, D-02 pilot) | Widescreen 13.333 x 7.5 in; 1 px of the 1920 canvas = 0.5 pt. Install the static fonts from `brand/typography/files/static/`. Generator: `brand/templates/pptx/build_deck_pptx.py`. |
| **Word** (Microsoft 365) | Proposals, SOWs, recaps, legal and security documents (decision D-M11) | Styles per `layout-patterns.md` 4. Install the static fonts. Arial fallback acceptable in editable files sent to legal. |
| **HTML + headless Chrome** | Everything AI-generated: one-pagers, case studies, LinkedIn images and carousels, landing pages, deck PDFs (candidate for decks, D-02 pilot) | Templates in `brand/templates/html/` use `tokens.css` (generated, D-M10) and self-hosted fonts. RGB only; convert to CMYK in a print tool or let the printer do it after a proof. |
| **Canva** (optional, D-02) | Quick social by non-designers; print ordering | Only with a locked brand kit (fonts, colours, logos). Never the tool of record for something an HTML template covers. Export "PDF Print" with crop marks and bleed. |
| **Figma** | Master templates, logo and pattern masters | The VIG itself was produced in Figma; ask the designer for the Figma file and component library (N-04). |

## 6. Preflight checklist (every print job)

Copy into the job's file and tick it.

- [ ] Precision check run (`brand/templates/html/print/check_layout.py`) and a 300% zoom review done (`design-rules.md` section 7)
- [ ] Content: every claim traces to `proof/` (GTM repo); `positioning/one-liner.md` is `status: live`
- [ ] Logo is from `brand/logos/`, at or above minimum size (logomark 10 mm; horizontal 30 mm until N-02), correct colourway for the background, clearspace respected
- [ ] Only palette colours; no Mint Green or white text on light; no small text on Forest Green
- [ ] Fonts are Geist and Manrope, embedded; no fallback fonts in the PDF
- [ ] Body text at least 8.5 pt; nothing under 6.5 pt
- [ ] CMYK, 300 dpi, 3 mm bleed, crop marks, text inside the safe zone
- [ ] QR is per-event / per-account, vector, tested on two phones
- [ ] File named per section 1; separate RGB screen file exported
- [ ] Greyscale test print still reads (one-pagers get photocopied)
- [ ] Hard proof approved for the first run of any new piece or new paper
- [ ] Spelling of every person and company name checked against the source file
