#!/usr/bin/env python3
"""Render a deck content file (JSON) to HTML and PDF using slide templates S-xx.

Usage:
  python3 brand/templates/html/deck/render_deck.py <content.json> <out-dir> [--no-pdf]

Writes <out-dir>/<name>.html (next to deck.css via a relative link) and, unless
--no-pdf, prints it to <out-dir>/<name>.pdf with headless Google Chrome.
Templates follow brand/foundation/layout-patterns.md section 2; tokens come
from tokens.css (generated, decision D-M10). No third-party dependencies.
"""
import html
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

ICONS = {  # simple outline icons, 24 px grid, stroke = size/16 (brand/elements/iconography/iconography.md)
    "build": '<svg viewBox="0 0 24 24"><polyline points="8 7 3 12 8 17"/><polyline points="16 7 21 12 16 17"/><line x1="14" y1="4" x2="10" y2="20"/></svg>',
    "ai": '<svg viewBox="0 0 24 24"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><polyline points="8.5 12 11 14.5 15.5 10"/></svg>',
}
REPO = HERE.parents[3]


def inline_svg(rel: str, cls: str) -> str:
    """Inline an official SVG asset (logo, pattern) so CSS can position and recolour it.
    Assets are never redrawn (brand/foundation/design-rules.md)."""
    svg = (REPO / rel).read_text(encoding="utf-8")
    import re
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r' (width|height)="[^"]*"', "", svg, count=2)
    return svg.replace("<svg ", f'<svg class="{cls}" preserveAspectRatio="xMidYMid slice" ', 1) if "pattern" in cls else svg.replace("<svg ", f'<svg class="{cls}" ', 1)


LOGO_WHITE = "brand/logos/interim/tac-logo-horizontal-white.svg"
LOGO_TAGLINE_WHITE = "brand/logos/interim/tac-logo-horizontal-tagline-white.svg"
HERO = "brand/patterns/interim/core-flow-hero.svg"

e = html.escape


def two_tone(text: str) -> str:
    """Escape, then render *word* as the Forest Green accent of a two-tone display title."""
    import re
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(text))


def footer(meta, n, dark=False):
    text = e(meta["footer"])
    if text.endswith(tuple("0123456789")):
        head, year = text.rsplit(" ", 1)
        text = f"{head} <b>{year}</b>"
    return f'<div class="footer"><span>{text}</span><span>{n}</span></div>'


def pilot(meta):
    return f'<div class="pilot">{e(meta.get("watermark", ""))}</div>' if meta.get("watermark") else ""


def s01(s, meta, n):
    return f'''<section class="slide neutral s01">
  {inline_svg(HERO, "pattern hero-dark")}
  {inline_svg(LOGO_WHITE, "logo")}
  {pilot(meta)}
  <h1>{two_tone(s["title"])}</h1>
  <div class="sub">{e(s.get("subtitle", ""))}</div>
  {footer(meta, n, True)}
</section>'''


def s05(s, meta, n):
    return f'''<section class="slide s05">
  <div class="eyebrow">{e(s["eyebrow"])}</div>{pilot(meta)}
  <div class="statement">{e(s["statement"])}</div>
  {footer(meta, n)}
</section>'''


def dg7(d):
    stages = d["stages"]
    gates = "".join(f'<div class="node gov">{e(g)}</div>' for g in d["gates"])
    return f'''<div class="node ext">{e(stages[0])}</div><div class="arrow"></div>
<div class="node ext">{e(stages[1])}</div><div class="arrow"></div>
<div class="gates"><div class="gates-label">Gates that stall</div>{gates}</div><div class="arrow"></div>
<div class="node scope">{e(stages[2])}</div>'''


def s04(s, meta, n):
    visual = dg7(s["diagram"]) if s.get("diagram", {}).get("type") == "DG-7" else '<div class="ph">Visual</div>'
    return f'''<section class="slide s04">
  <div class="eyebrow">{e(s["eyebrow"])}</div>{pilot(meta)}
  <div class="title" style="width:820px">{e(s["title"])}</div>
  <div class="left body">{e(s["body"])}</div>
  <div class="card">{visual}</div>
  {footer(meta, n)}
</section>'''


def s07(s, meta, n):
    cards = "".join(
        f'''<div class="pcard"><div class="icon-circle">{ICONS.get(c["icon"], "")}</div>
<div class="h3">{e(c["title"])}</div><div class="body-sm">{e(c["body"])}</div></div>'''
        for i, c in enumerate(s["cards"]))
    return f'''<section class="slide s07">
  <div class="eyebrow">{e(s["eyebrow"])}</div>{pilot(meta)}
  <div class="title">{e(s["title"])}</div>
  <div class="cards">{cards}</div>
  {footer(meta, n)}
</section>'''


def s08(s, meta, n):
    secs = "".join(f'<div><div class="h3">{e(x["title"])}</div><div class="body-sm">{e(x["body"])}</div></div>' for x in s["sections"])
    st = s["stat"]
    return f'''<section class="slide s08">
  <div class="eyebrow">{e(s["eyebrow"])}</div>{pilot(meta)}
  <div class="title" style="width:960px">{e(s["title"])}</div>
  <div class="left">{secs}</div>
  <div class="media ph">Real image or DG-2 diagram from the case study</div>
  <div class="stat"><div class="v">{e(st["value"])}</div><div class="body-sm">{e(st["label"])}</div><div class="src">{e(st["source"])}</div></div>
  {footer(meta, n)}
</section>'''


def s09(s, meta, n):
    steps = "".join(
        f'''<div class="step"><div class="num">{i + 1}</div><div class="lbl">{e(x["label"])}</div>
<div class="h3">{e(x["title"])}</div><div class="body-sm">{e(x["body"])}</div></div>'''
        for i, x in enumerate(s["steps"]))
    return f'''<section class="slide s09">
  <div class="eyebrow">{e(s["eyebrow"])}</div>{pilot(meta)}
  <div class="title">{e(s["title"])}</div>
  <div class="line"></div>
  <div class="steps">{steps}</div>
  {footer(meta, n)}
</section>'''


def s12(s, meta, n):
    return f'''<section class="slide brand s12">
  {pilot(meta)}
  {inline_svg(HERO, "pattern hero-brand")}
  {inline_svg(LOGO_TAGLINE_WHITE, "logo")}
  <div class="contact"><div class="name">{e(s["contact_name"])}</div><div class="line2">{e(s["contact_line"])}</div></div>
  <div class="qr ph">QR</div>
  <div class="qrlabel">{e(s["qr_label"])}</div>
  {footer(meta, n, True)}
</section>'''


TEMPLATES = {"S-01": s01, "S-04": s04, "S-05": s05, "S-07": s07, "S-08": s08, "S-09": s09, "S-12": s12}


def render(content: dict, css_href: str) -> str:
    meta = content["meta"]
    slides = []
    for i, s in enumerate(content["slides"], start=1):
        fn = TEMPLATES.get(s["template"])
        if not fn:
            sys.exit(f"template {s['template']} not implemented in render_deck.py")
        slides.append(fn(s, meta, i))
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{e(meta.get("account", "Deck"))} - {e(meta.get("artifact", ""))}</title>
<link rel="stylesheet" href="{css_href}">
</head><body>
{chr(10).join(slides)}
</body></html>
'''


def find_chrome():
    for c in CHROME_CANDIDATES:
        if c and os.path.exists(c):
            return c
    return None


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    content = json.loads(src.read_text(encoding="utf-8"))
    name = src.stem
    html_path = out_dir / f"{name}.html"
    css_href = os.path.relpath(HERE / "deck.css", out_dir)
    html_path.write_text(render(content, css_href), encoding="utf-8")
    print("wrote", html_path)
    if "--no-pdf" in sys.argv:
        return
    chrome = find_chrome()
    if not chrome:
        sys.exit("Chrome/Chromium not found; open the HTML and print to PDF manually")
    pdf_path = out_dir / f"{name}.pdf"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=10000", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", pdf_path)


if __name__ == "__main__":
    main()
