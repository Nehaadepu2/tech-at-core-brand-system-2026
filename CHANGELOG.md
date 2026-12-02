# Changelog

All notable changes to the tech.at.core brand system. Dates are ISO. The 2026-11 history is preserved in `brand/_archive/2026-11-previous-identity/foundation/README.md` (section 7) and `brand/design-system-plan.md` (section 20).

## 2026-12-02: 2026-12 Visual Identity Guidelines (major)

The 2026-12 VIG (`brand/tac-vig-2026-12.pdf`) supersedes the 2026-11 VIG in full (decision D-M12).

### Identity changes (old to new)

| Area | 2026-11 (deprecated) | 2026-12 (current) |
|------|----------------------|-------------------|
| Logo | Lowercase `t` in a rounded tile | `t` + split `c` mark (Pine Green + Forest Green); horizontal logotype; tagline lockup |
| Logo minimums | 10 mm / 45 px | Logomark 10 mm / 45 px; horizontal 120 px digital (print minimum N-02) |
| Horizontal clearspace | 1/2 mark height | unchanged (1/2 X) |
| Primary colours | Pine Teal `#0E3F3A`, Fresh Mint Green `#4EE796` | Forest Green `#00943C`, Pine Green `#064B32` |
| Secondary colours | Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut | Mint Green `#4EE796` (same hex as old Fresh Mint, now secondary), Soft Mint, Pure White, Warm Off-White, Charcoal, Graphite Grey |
| Neutrals | Canvas, Cream, Mint Tint, Ink, Slate, Ghost Teal (measured) | Part of the official palette now (Charcoal, Graphite Grey, Warm Off-White, Soft Mint, Pure White) |
| Tints | Pine Teal tint ladder | None approved; opacity only where specified |
| Typefaces | Geist + Manrope | unchanged |
| Type hierarchy | Repo scale, Geist 600-900 incl. Black | VIG hierarchy: Display 120 to Body Small 14; Geist Bold 700 / ExtraBold 800 |
| Pattern | Multi-colour ribbon Core Flow (Hero, Ambient 5-10%, Focus), motifs M1-M6 | Monoline fingerprint Core Flow: Hero (100%, one per layout), Ambient (10-15%), Core Split, Core Arches, Core Corner |
| Graphic elements | Ghost `t`, connector annotations | 12 VIG graphic elements (marks, frames, lines, accents), one or two per layout |
| Icons | Outline, 16 px grid | unchanged principle; examples redrawn in the new VIG |
| Illustration | Character illustration, googly-eye blobs (intensity 4) | None; deprecated |
| Imagery | Not in VIG (repo rules) | VIG imagery: natural light, human scale, built meets nature, deep tones |
| Applications | None in VIG | Business cards, social media, letterhead, goodies, T-shirts, diary |

### Repository changes

- **Added** `brand/elements/`: 85 element documents in a fixed 16-section format (foundation 7, logo 13, colour 10, typography 6, patterns 6, graphic elements 13, iconography 1, imagery 6, illustration 1, layout 4, applications 18), index and template.
- **Added** `brand/tokens/*.json` (10 files) generated from `design-tokens.md` (decision D-M14); `build_tokens.py` now checks tables, CSS and JSON together.
- **Rewritten** `brand/foundation/` (README, INDEX, brand-design-system, design-tokens, design-rules, layout-patterns, component-specifications, imagery); **updated** diagrams (new colour semantics, N-31) and print-and-production.
- **Updated** `brand/adaptation.md` (element matrix), `brand/artifacts/*.md` (visual rules), `brand/design-system-plan.md` (banner, E-11/E-12, D-M12 to D-M14, Phase 8), `brand/boilerplates.md` and `data/company.json` (VIG mock-up values recorded as unconfirmed).
- **Added assets (interim, extracted unchanged from the VIG):** 9 logo SVGs + PDF/PNG/ICO exports; 5 pattern SVGs; 12 graphic-element SVGs; 8 VIG example icons; palette swatches (ASE, GPL, PNG); 34 VIG reference frames; 3 VIG imagery examples and 6 application renders (reference only).
- **Added fonts:** Geist ExtraLight, Light, ExtraBold and Manrope ExtraLight, Light, ExtraBold static files instanced from the bundled variable fonts.
- **Updated templates:** `deck.css`, `render_deck.py`, `build_deck_pptx.py`, `render_carousel.py` on the new tokens with official logos and patterns inlined; `fonts.css` weights; `check_layout.py` ribbon check disabled for monoline patterns.
- **Added AI layer:** `AGENTS.md`, `CLAUDE.md`, `AI_BRAND_INSTRUCTIONS.md`, `.github/copilot-instructions.md`, `.github/instructions/`, `.github/prompts/`, `ai/` (workflow, prompt guidelines, restrictions, compliance and review checklists, 8 task files).
- **Added governance:** `NEEDS_CONFIRMATION.md` (N-01 to N-34), `BRAND_RULES_COVERAGE.md`, `ASSET_INVENTORY.md`, `scripts/validate_repo.py`, `scripts/vig_extract.py`.
- **Archived** (`brand/_archive/2026-11-previous-identity/`): 2026-11 VIG PDF (was `BRAND GUIDELINES UPDATED.pdf`), frozen foundation copies, `t`-tile logos, ribbon patterns, 13 reference frames, print kit generator, pilot outputs.
- **Superseded decisions:** D-M3 (Geist 600-900), D-M7 (illustration at intensity 4). D-05 (AI imagery) reframed.

### Known gaps

See `NEEDS_CONFIRMATION.md`. Largest: no designer masters (logo, patterns, elements), no CMYK/Pantone, no icon set, no grid/responsive spec, imagery licence and AI policy open, print kit generator to rebuild (T8.2).

## 2026-11-15: 2026-11 VIG foundation (superseded)

Foundation, artifact specs, adaptation model, data files, templates and pilots created from the 2026-11 VIG. Details in the archive.
