#!/usr/bin/env python3
"""Generate tokens.css and brand/tokens/*.json from brand/foundation/design-tokens.md (decision D-M10).

design-tokens.md is the single source of truth for design values. This script:

  build   (default) extracts the CSS block and every ```json <name> block from
          section 10 of design-tokens.md and writes
            brand/templates/html/tokens.css
            brand/tokens/<name>.json
  --check fails (exit 1) if
          - a generated file differs from what build would write
          - a JSON block is not valid JSON
          - any palette colour disagrees between the colour table (section 1.1),
            the CSS block and colors.json
          - any VIG type-scale value disagrees between the hierarchy table
            (section 4.3) and typography.json

Run from anywhere:  python3 brand/templates/html/build_tokens.py [--check]
No third-party dependencies.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
TOKENS_MD = REPO / "brand" / "foundation" / "design-tokens.md"
TOKENS_CSS = HERE / "tokens.css"
TOKENS_DIR = REPO / "brand" / "tokens"

CSS_HEADER = (
    "/* GENERATED FILE. Do not edit.\n"
    " * Source: brand/foundation/design-tokens.md section 10 (decision D-M10).\n"
    " * Regenerate: python3 brand/templates/html/build_tokens.py\n"
    " */\n"
)


def section10(md: str) -> str:
    parts = md.split("## 10. Machine-readable block", 1)
    if len(parts) != 2:
        sys.exit("design-tokens.md: section '## 10. Machine-readable block' not found")
    return parts[1]


def extract_css(md: str) -> str:
    m = re.search(r"```css\n(.*?)```", section10(md), re.S)
    if not m:
        sys.exit("design-tokens.md: no ```css block in section 10")
    return m.group(1)


def extract_json_blocks(md: str) -> dict:
    blocks = {}
    for name, body in re.findall(r"```json ([a-z0-9-]+)\n(.*?)```", section10(md), re.S):
        blocks[name] = body
    return blocks


def table_palette(md: str) -> dict:
    """token name -> hex, from the section 1.1 palette table."""
    found = {}
    for name, hexval in re.findall(r"\|\s*`color\.([a-z0-9-]+)`\s*\|[^|]*\|\s*`(#[0-9A-Fa-f]{6})`", md):
        found[name] = hexval.upper()
    return found


def table_type_scale(md: str) -> dict:
    """token -> (size, line height, weight) from the section 4.3 table."""
    sec = md.split("### 4.3", 1)[1].split("### 4.4", 1)[0]
    out = {}
    for tok, size, lh, weight in re.findall(r"\|\s*`type\.([a-z0-9-]+)`\s*\|[^|]*\|[^|]*\|\s*(\d+)\s*/\s*(\d+)\s*\|\s*(\d+)\s*\|", sec):
        out[tok] = (f"{size}px", f"{lh}px", int(weight))
    return out


def css_palette(css: str) -> dict:
    return {n: h.upper() for n, h in re.findall(r"--tac-([a-z0-9-]+):\s*(#[0-9A-Fa-f]{6})", css)}


def render_json(body: str, name: str, errors: list) -> str:
    try:
        data = json.loads(body)
    except json.JSONDecodeError as e:
        errors.append(f"json block '{name}' is not valid JSON: {e}")
        return ""
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def consistency_errors(md: str, css: str, outputs: dict) -> list:
    errors = []
    table = table_palette(md)
    block = css_palette(css)
    for name, hexval in table.items():
        if block.get(name) != hexval:
            errors.append(f"color.{name}: table {hexval}, CSS block {block.get(name)}")
    if "colors" in outputs and outputs["colors"]:
        colors = json.loads(outputs["colors"])["color"]
        for name, hexval in table.items():
            jv = colors.get(name, {}).get("$value", "").upper()
            if jv != hexval:
                errors.append(f"color.{name}: table {hexval}, colors.json {jv or 'missing'}")
        for name in colors:
            if name not in table:
                errors.append(f"colors.json has '{name}' which is not in the palette table")
    if "typography" in outputs and outputs["typography"]:
        scale = json.loads(outputs["typography"])["scale"]
        for tok, (size, lh, weight) in table_type_scale(md).items():
            v = scale.get(tok, {}).get("$value", {})
            if (v.get("fontSize"), v.get("lineHeight"), v.get("fontWeight")) != (size, lh, weight):
                errors.append(f"type.{tok}: table {size}/{lh}/{weight}, typography.json {v}")
    return errors


def build_outputs(md: str):
    errors = []
    css = CSS_HEADER + extract_css(md)
    outputs = {name: render_json(body, name, errors) for name, body in extract_json_blocks(md).items()}
    errors += consistency_errors(md, css, outputs)
    return css, outputs, errors


def main() -> int:
    md = TOKENS_MD.read_text(encoding="utf-8")
    css, outputs, errors = build_outputs(md)
    if "--check" in sys.argv:
        if not TOKENS_CSS.exists() or TOKENS_CSS.read_text(encoding="utf-8") != css:
            errors.append("tokens.css is missing or out of date; run build")
        for name, text in outputs.items():
            p = TOKENS_DIR / f"{name}.json"
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                errors.append(f"brand/tokens/{name}.json is missing or out of date; run build")
        for e in errors:
            print("FAIL:", e)
        print("OK: tokens in sync" if not errors else f"{len(errors)} problem(s)")
        return 1 if errors else 0
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    TOKENS_CSS.write_text(css, encoding="utf-8")
    TOKENS_DIR.mkdir(parents=True, exist_ok=True)
    for name, text in outputs.items():
        (TOKENS_DIR / f"{name}.json").write_text(text, encoding="utf-8")
    print(f"wrote {TOKENS_CSS.relative_to(REPO)} ({len(css_palette(css))} palette colours)")
    print(f"wrote {len(outputs)} JSON files to {TOKENS_DIR.relative_to(REPO)}: {', '.join(sorted(outputs))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
