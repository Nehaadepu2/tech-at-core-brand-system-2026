---
applyTo: "**/*.html,**/*.css,**/*.svg,**/*.jsx,**/*.tsx,**/*.vue"
---
# HTML, CSS and SVG rules

- Import `brand/templates/html/tokens.css` and `fonts.css`; use `var(--tac-*)` only, never raw hex in components.
- Fonts: Geist (display/headings, 700/800), Manrope (body, 400; buttons 500). No other families.
- Logos and patterns: inline or reference the files in `brand/logos/` and `brand/patterns/`; never draw them with CSS or paths you wrote; recolour patterns only to approved colourways (`brand/elements/patterns/pattern-system.md` section 7).
- Contrast: check every text/background pair against `brand/tokens/contrast.json`; no small text on Forest Green; no Mint Green text on light.
- No gradients, box-shadows, text-shadows, filters on brand assets.
- Icons: outline, `stroke-width` = size/16, round caps and joins.
- Layout: grids and breakpoints from `brand/elements/layout/`; minimum body 16 px on web, 14 px for captions.
