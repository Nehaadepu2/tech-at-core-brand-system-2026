#!/usr/bin/env python3
"""Render a LinkedIn carousel content file (JSON) to HTML and PDF (A-L03).

Usage:
  python3 brand/templates/html/linkedin/render_carousel.py <content.json> <out-dir> [--no-pdf]

Page size 1080 x 1350 px. Rules: brand/artifacts/linkedin.md (A-L03): 6-10 pages,
max 30 words and min 32 px text per page, page counter, one call to action.
Uses tokens.css (generated, D-M10) and fonts.css. No third-party dependencies.
"""
import html
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "deck"))
from render_deck import find_chrome  # noqa: E402

e = html.escape

CSS = """
@import url("../tokens.css");
@import url("../fonts.css");
@page { size: 1080px 1350px; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: var(--tac-font-body); -webkit-print-color-adjust: exact; print-color-adjust: exact; background: #777; }
.page { position: relative; width: 1080px; height: 1350px; overflow: hidden; background: var(--tac-pure-white); color: var(--tac-charcoal);
  break-after: page; page-break-after: always; }
.page.dark { background: var(--tac-charcoal); color: var(--tac-pure-white); }
.eyebrow, .counter, .pilot { position: absolute; top: 72px; font-family: var(--tac-font-display); font-weight: 600; font-size: 24px;
  letter-spacing: 0.06em; text-transform: uppercase; color: var(--tac-charcoal); }
.dark .eyebrow, .dark .counter, .dark .pilot { color: var(--tac-soft-mint); }
.eyebrow { left: 72px; } .counter { right: 72px; } .pilot { right: 72px; top: auto; bottom: 72px; }
.ph { border: 2px dashed currentColor; display: flex; align-items: center; justify-content: center; text-align: center;
  font-family: var(--tac-font-display); font-weight: 600; font-size: 24px; letter-spacing: 0.06em; text-transform: uppercase; }
.logo { position: absolute; left: 72px; top: 72px; width: 240px; height: 37px; }  /* VIG social posts: logo top-left */
.cover .pattern { position: absolute; right: -240px; top: 960px; width: 760px; height: 760px; color: var(--tac-soft-mint); opacity: 0.3; }
.cover .pattern path { fill: currentColor; }
.cover h1 { position: absolute; left: 72px; top: 260px; width: 920px; font-family: var(--tac-font-display); font-weight: 800; font-size: 110px;
  line-height: 0.98; text-transform: uppercase; color: var(--tac-pure-white); }
.cover h1 em { font-style: normal; color: var(--tac-forest-green); }
.cover .sub { position: absolute; left: 72px; top: 860px; width: 860px; font-size: 44px; line-height: 1.3; color: var(--tac-pure-white); }
.statement .text { position: absolute; left: 72px; top: 420px; width: 920px; font-family: var(--tac-font-display); font-weight: 700;
  font-size: 96px; line-height: 1.08; }
.point .stack { position: absolute; left: 72px; top: 360px; width: 920px; }
.point .title { position: static; width: 920px; font-family: var(--tac-font-display); font-weight: 700;
  font-size: 120px; line-height: 1.0; }
.point .text { position: static; margin-top: 48px; width: 880px; font-size: 52px; line-height: 1.35; color: var(--tac-charcoal); }
.dark.point .text { color: var(--tac-pure-white); }
.proof .card { position: absolute; left: 72px; right: 72px; top: 300px; background: var(--tac-soft-mint); border-radius: var(--tac-radius-card); padding: 64px; }
.proof .v { font-family: var(--tac-font-display); font-weight: 700; font-size: 260px; line-height: 1; margin-bottom: 32px; color: var(--tac-forest-green); }
.proof .l { font-size: 52px; line-height: 1.3; color: var(--tac-charcoal); margin-bottom: 32px; }
.proof .s { font-family: var(--tac-font-display); font-weight: 600; font-size: 28px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--tac-charcoal); }
.closing .text { position: absolute; left: 72px; top: 380px; width: 920px; font-family: var(--tac-font-display); font-weight: 700; font-size: 96px;
  line-height: 1.08; color: var(--tac-pure-white); }
.closing .cta { position: absolute; left: 72px; top: 820px; padding: 28px 48px; border-radius: 999px; background: var(--tac-forest-green);
  color: var(--tac-pure-white); font-family: var(--tac-font-display); font-weight: 600; font-size: 40px; }
@media screen { .page { margin: 24px auto; } }
"""


REPO = HERE.parents[3]


def inline_svg(rel: str, cls: str) -> str:
    """Inline an official SVG asset (never redrawn) so CSS can size and recolour it."""
    import re
    svg = re.sub(r"<!--.*?-->", "", (REPO / rel).read_text(encoding="utf-8"), flags=re.S)
    svg = re.sub(r' (width|height)="[^"]*"', "", svg, count=2)
    par = "xMidYMid slice" if "pattern" in cls else "xMinYMid meet"
    return svg.replace("<svg ", f'<svg class="{cls}" preserveAspectRatio="{par}" ', 1)


def two_tone(text: str) -> str:
    import re
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(text))


LOGO = "brand/logos/interim/tac-logo-horizontal-white.svg"


def page(p, i, n, meta):
    dark = p["template"] in ("cover", "closing") or p.get("dark")
    cls = f'page {p["template"]}{" dark" if dark else ""}'
    counter = f'<div class="counter">{i} / {n}</div>'
    pilot = f'<div class="pilot">{e(meta["watermark"])}</div>' if meta.get("watermark") else ""
    eyebrow = f'<div class="eyebrow">{e(p["eyebrow"])}</div>' if p.get("eyebrow") else ""
    t = p["template"]
    if t == "cover":
        inner = f'{inline_svg("brand/patterns/interim/core-arches.svg", "pattern")}<h1>{two_tone(p["title"])}</h1><div class="sub">{e(p.get("sub", ""))}</div>{inline_svg(LOGO, "logo")}'
    elif t == "statement":
        inner = f'<div class="text">{e(p["text"])}</div>'
    elif t == "point":
        inner = f'<div class="stack"><div class="title">{e(p["title"])}</div><div class="text">{e(p["text"])}</div></div>'
    elif t == "proof":
        inner = f'<div class="card"><div class="v">{e(p["value"])}</div><div class="l">{e(p["label"])}</div><div class="s">{e(p["source"])}</div></div>'
    elif t == "closing":
        inner = f'<div class="text">{e(p["text"])}</div><div class="cta">{e(p["cta"])}</div>{inline_svg(LOGO, "logo")}'
    else:
        sys.exit(f"unknown carousel template {t}")
    return f'<section class="{cls}">{eyebrow}{counter}{inner}{pilot}</section>'


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    content = json.loads(src.read_text(encoding="utf-8"))
    meta, pages = content["meta"], content["pages"]
    if not 6 <= len(pages) <= 10:
        print(f"WARN: {len(pages)} pages; A-L03 allows 6-10")
    css_path = out_dir / "carousel.css"
    rel = os.path.relpath(HERE.parent, out_dir)
    css_path.write_text(CSS.replace("../tokens.css", f"{rel}/tokens.css").replace("../fonts.css", f"{rel}/fonts.css"), encoding="utf-8")
    body = "\n".join(page(p, i, len(pages), meta) for i, p in enumerate(pages, start=1))
    html_path = out_dir / f"{src.stem}.html"
    html_path.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(meta["title"])}</title>'
                         f'<link rel="stylesheet" href="carousel.css"></head><body>{body}</body></html>', encoding="utf-8")
    print("wrote", html_path)
    if "--no-pdf" in sys.argv:
        return
    chrome = find_chrome()
    if not chrome:
        sys.exit("Chrome/Chromium not found")
    pdf_path = out_dir / f"{src.stem}.pdf"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", pdf_path)


if __name__ == "__main__":
    main()
