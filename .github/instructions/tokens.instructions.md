---
applyTo: "brand/tokens/**,brand/templates/html/tokens.css,brand/foundation/design-tokens.md"
---
# Token rules

- `brand/tokens/*.json` and `brand/templates/html/tokens.css` are generated. Do not edit them.
- Edit `brand/foundation/design-tokens.md` (tables and the section 10 blocks together), then run `python3 brand/templates/html/build_tokens.py` and `--check`.
- Every token carries a `status` (`approved`, `measured`, `repo`, `needs-confirmation`); keep it accurate.
- Never add colours outside the 8-colour VIG palette, and never add tints.
