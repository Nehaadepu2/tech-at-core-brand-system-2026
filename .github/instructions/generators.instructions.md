---
applyTo: "brand/templates/**/*.py,scripts/**/*.py"
---
# Generator and script rules

- Read colours from `tokens.css` or `brand/tokens/*.json`; never hardcode hex values.
- Read people and company facts from `brand/data/*.json`; refuse to produce print output when a referenced value is empty (DRAFT guard).
- Inline official SVG assets from `brand/logos/` and `brand/patterns/`; never generate lookalike artwork.
- Keep dependencies minimal; document new ones in `brand/templates/README.md`.
