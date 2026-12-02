#!/usr/bin/env python3
"""Render the event print kit (A-R01 mini booklet, A-R03 business card, A-R06 tri-fold brochure, A-R07 event one-pager) to print-ready PDFs.

Usage:
  python3 brand/templates/html/print/render_print.py <print-kit.json> <out-dir>

Data model (no data in the print kit itself):
  brand/data/people.json    people, keyed by slug (first name first)
  brand/data/company.json   company facts and products (niha)
  <event>/event.json        event facts, attendees (slugs), primary contact
  <event>/print-kit.json    copy and layout only, with references:
    {event.*}    event.json, plus event.place ("venue, city")
    {company.*}  company.json
    {niha.*}     company.products.niha, plus niha.lead.* (person) and niha.qr
    {contact.*}  the event's primary contact (booklet, one-pager, brochure)
    {contact2.*} the event's secondary contact, if set (brochure back)
    {person.*}   the attendee on each business card (one card per attendee)
  Computed for every person: name, slug, qr (booking_url, else linkedin),
  qr_label (the link without https://www.). niha.qr and booking links get
  utm_source=<piece>, utm_medium=print, utm_campaign=<event.campaign>.

Safety guard: if any {placeholder} remains, or the QR URL is empty, outputs are
watermarked DRAFT and named *-draft.pdf. Only a fully filled file produces
*-print.pdf (with 3 mm bleed) and *-screen.pdf (trimmed, for email).

Needs: Python 3, Google Chrome. QR codes need `pip install segno`.
Specs: brand/artifacts/print.md, layout-patterns.md section 3, design-tokens.md 4.4.
Colour is RGB; the printer converts to CMYK (ask for one hard proof).
"""
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML_DIR = HERE.parent
REPO = HERE.parents[3]
LOGOS = REPO / "brand" / "logos" / "interim"
PATTERNS = REPO / "brand" / "patterns" / "interim"
sys.path.insert(0, str(HTML_DIR / "deck"))
from render_deck import find_chrome  # noqa: E402

e = html.escape
BLEED = 3  # mm
PH = re.compile(r"\{[a-z0-9_.]+\}")


def fill(s, values):
    """Replace {key} from values; repeats so values may reference other values."""
    def sub(m):
        v = values.get(m.group(0)[1:-1], "")
        return v if v else m.group(0)
    for _ in range(5):
        new = PH.sub(sub, s)
        if new == s:
            break
        s = new
    return s


def t(s):
    """escape and keep line breaks"""
    return e(s).replace("\n", "<br>")


def svg_inline(name):
    s = (LOGOS / name).read_text(encoding="utf-8")
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    return re.sub(r'\swidth="[^"]+"\sheight="[^"]+"', ' width="100%" height="100%"', s, count=1)


def motif_viewbox(viewbox, rotate=0, mirror=False):
    """View box after rotating (0/90/180/270, clockwise) and optionally mirroring left-right."""
    x, y, w, h = viewbox
    if rotate == 90:
        x, y, w, h = -(y + h), x, h, w
    elif rotate == 180:
        x, y = -(x + w), -(y + h)
    elif rotate == 270:
        x, y, w, h = y, -(x + w), h, w
    elif rotate:
        sys.exit("motif rotation must be 0, 90, 180 or 270 (brand-design-system.md 6.3)")
    if mirror:
        x = -(x + w)
    return x, y, w, h


def motif(file, shapes, viewbox, rotate=0, mirror=False):
    """Core Flow motif: selected shapes (by index) from an interim pattern SVG, cropped to viewbox.
    Official artwork only: crop, uniform scale, 90-degree rotation, mirroring (brand-design-system.md 6.3)."""
    src = (PATTERNS / file).read_text(encoding="utf-8")
    paths = re.findall(r"<path [^>]*/>", src)
    body = "".join(paths[i] for i in shapes)
    tf = (f"scale(-1,1) " if mirror else "") + (f"rotate({rotate})" if rotate else "")
    x, y, w, h = motif_viewbox(viewbox, rotate, mirror)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="100%" height="100%" '
            f'preserveAspectRatio="xMidYMid meet"><g transform="{tf.strip()}">{body}</g></svg>')


# Motif catalogue (indices into brand/patterns/interim/*.svg); see brand-design-system.md 6.2
MOTIFS = {
    "M1-bend": ("core-flow-hero.svg", [6, 7, 8, 9], (-434, -33, 837, 603)),
    "M2-s-curve": ("core-flow-hero.svg", [10, 11, 12, 13], (460, 211, 500, 695)),
    "M3-stadium": ("core-flow-hero.svg", [3, 4, 5], (1039, 99, 527, 394)),
    "M4-oval": ("core-flow-focus.svg", [0, 1, 2], (396, 152, 258, 345)),
    "M5-ring": ("core-flow-focus.svg", [15, 16, 17, 14], (690, 233, 266, 266)),
    "M6-sparkles": ("core-flow-focus.svg", [18, 19, 20, 21, 22], (1000, 255, 250, 250)),
}


def motif_box(name, left, top, width, rotate=0, mirror=False, extra_style=""):
    """Absolutely positioned motif; width in mm (after rotation), height follows the motif's aspect ratio."""
    file, shapes, vb = MOTIFS[name]
    _, _, w, h = motif_viewbox(vb, rotate, mirror)
    height = width * h / w
    return (f'<div style="position:absolute;left:{left:.2f}mm;top:{top:.2f}mm;width:{width:.2f}mm;height:{height:.2f}mm;'
            f'{extra_style}">{motif(file, shapes, vb, rotate, mirror)}</div>')


def motif_size(name, width, rotate=0):
    _, _, w, h = motif_viewbox(MOTIFS[name][2], rotate)
    return width, width * h / w


def ghost_t(colour):
    src = (LOGOS / "tac-logo-mark-dark.svg").read_text(encoding="utf-8")
    paths = re.findall(r'<path fill="#0E3F3A" d="([^"]+)"/>', src)
    body = "".join(f'<path fill="{colour}" d="{d}"/>' for d in paths)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="100 38 122 244" width="100%" height="100%">{body}</svg>'


def qr_svg(url):
    if not url or PH.search(url):
        return None
    try:
        import segno
    except ImportError:
        sys.exit("QR needs segno: pip install segno")
    q = segno.make(url, error="m")
    return q.svg_inline(dark="#0E3F3A", light="#FFFFFF", border=2, scale=1, omitsize=True)


ICONS = {
    "build": '<polyline points="8 7 3 12 8 17"/><polyline points="16 7 21 12 16 17"/><line x1="14" y1="4" x2="10" y2="20"/>',
    "ai": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><polyline points="8.5 12 11 14.5 15.5 10"/>',
    "grid": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "terminal": '<rect x="3" y="4.5" width="18" height="15" rx="2"/><polyline points="7 10 10 12.5 7 15"/><line x1="12.5" y1="15" x2="16.5" y2="15"/>',
    "lock": '<rect x="5" y="11" width="14" height="9.5" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "check": '<polyline points="5 12.5 10 17 19 7.5"/>',
    "data": '<ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v13c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-13"/><path d="M5 12c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5"/>',
    "gauge": '<path d="M4 17a8 8 0 1 1 16 0"/><line x1="12" y1="17" x2="15.5" y2="10.5"/><circle cx="12" cy="17" r="1.2"/>',
    "person": '<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.6 3.6-5.6 7-5.6s6.2 2 7 5.6"/>',
}


def icon(name, fill):
    return (f'<div class="ic" style="background:var(--tac-{fill})"><svg viewBox="0 0 24 24" fill="none" stroke="#0E3F3A" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg></div>')


CSS = """
@import url("{rel}/tokens.css");
@import url("{rel}/fonts.css");
@page {{ size: {pw}mm {ph}mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: var(--tac-font-body); color: var(--tac-ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.pg {{ position: relative; width: {pw}mm; height: {ph}mm; overflow: hidden; background: var(--tac-canvas); break-after: page; }}
.pg.dark {{ background: var(--tac-pine-teal); color: var(--tac-white); }}
.pg.tint {{ background: var(--tac-mint-tint); }}
.in {{ position: absolute; top: {b_top}mm; bottom: {b_bot}mm; }}
.eb {{ font-family: var(--tac-font-display); font-weight: 600; font-size: 7pt; letter-spacing: 0.06em; text-transform: uppercase; color: var(--tac-earth-walnut); }}
.dark .eb {{ color: var(--tac-fresh-mint); }}
.h1 {{ font-family: var(--tac-font-display); font-weight: 700; font-size: 16pt; line-height: 1.15; color: var(--tac-pine-teal); margin: 2mm 0 4mm; }}
.dark .h1 {{ color: var(--tac-fresh-mint); }}
.p {{ font-size: 9pt; line-height: 12.5pt; color: var(--tac-ink); }}
.dark .p {{ color: var(--tac-white); }}
.cap {{ font-size: 7.5pt; line-height: 10pt; color: var(--tac-slate); }}
.pn {{ position: absolute; bottom: {pn_bot}mm; font-size: 7.5pt; color: var(--tac-slate); }}
.draft {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; pointer-events: none; z-index: 99; }}
.draft span {{ transform: rotate(-30deg); font-family: var(--tac-font-display); font-weight: 900; font-size: 26pt; color: rgba(220,0,0,0.55);
  border: 1.5mm solid rgba(220,0,0,0.55); padding: 2mm 4mm; white-space: nowrap; }}
.ph {{ border: 0.4mm dashed currentColor; display: flex; align-items: center; justify-content: center; text-align: center;
  font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; text-transform: uppercase; letter-spacing: 0.06em; }}
/* booklet parts */
.ghost {{ position: absolute; width: 120mm; height: 240mm; right: -62mm; top: 18mm; }}
.cover-logo {{ position: absolute; height: 10.6mm; width: 56mm; }}
.cover-title {{ position: absolute; font-family: var(--tac-font-display); font-weight: 900; font-size: 27pt; line-height: 0.98; text-transform: uppercase;
  color: var(--tac-fresh-mint); }}
.cover-sub {{ position: absolute; font-family: var(--tac-font-display); font-weight: 600; font-size: 13pt; color: var(--tac-white); }}
.cover-foot {{ position: absolute; font-size: 7.5pt; color: var(--tac-white); }}
.namebox {{ height: 15mm; width: 50mm; border-bottom: 0.3mm solid var(--tac-pine-teal-20); margin: 1.5mm 0 7mm; }}
.node {{ border-radius: 2.5mm; padding: 2mm 3mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 9pt; text-align: center; }}
.node.ext {{ background: var(--tac-white); color: var(--tac-slate); border: 0.35mm solid var(--tac-pine-teal-20); width: 34mm; margin: 0 auto; }}
.node.scope {{ background: var(--tac-pine-teal); color: var(--tac-white); width: 34mm; margin: 0 auto; }}
.gates {{ background: var(--tac-pine-teal-05); border-radius: 2.5mm; padding: 2.5mm; display: grid; grid-template-columns: 1fr 1fr; gap: 1.8mm; }}
.gates .node {{ background: var(--tac-lavender-haze); color: var(--tac-pine-teal); font-size: 8pt; padding: 1.8mm 1mm; }}
.gl {{ grid-column: 1 / -1; text-align: center; }}
.arw {{ width: 0.35mm; height: 4.5mm; background: var(--tac-pine-teal); margin: 1mm auto 2.2mm; position: relative; }}
.arw::after {{ content: ""; position: absolute; left: -0.9mm; bottom: -1.6mm; border-left: 1.05mm solid transparent; border-right: 1.05mm solid transparent;
  border-top: 1.6mm solid var(--tac-pine-teal); }}
.row {{ display: flex; gap: 3mm; margin-bottom: 4.5mm; }}
.ic {{ flex: none; width: 9mm; height: 9mm; border-radius: 50%; display: flex; align-items: center; justify-content: center; }}
.ic svg {{ width: 4.6mm; height: 4.6mm; }}
.h3 {{ font-family: var(--tac-font-display); font-weight: 600; font-size: 10pt; line-height: 1.2; color: var(--tac-pine-teal); margin-bottom: 0.8mm; }}
.step {{ display: flex; gap: 3mm; position: relative; padding-bottom: 5mm; }}
.step .num {{ flex: none; width: 7mm; height: 7mm; border-radius: 50%; background: var(--tac-pine-teal); color: var(--tac-white); display: flex;
  align-items: center; justify-content: center; font-family: var(--tac-font-display); font-weight: 700; font-size: 8.5pt; z-index: 1; }}
.steps .step:not(:last-child)::before {{ content: ""; position: absolute; left: 3.33mm; top: 7mm; bottom: 0; width: 0.35mm; background: var(--tac-pine-teal); }}
.qr svg, .c-qr svg {{ width: 100%; height: 100%; display: block; }}
.qr {{ width: 24mm; height: 24mm; background: var(--tac-white); border-radius: 2mm; padding: 1.2mm; color: var(--tac-pine-teal); }}
.steps.compact .step {{ padding-bottom: 2.6mm; gap: 2.5mm; }}
.steps.compact .num {{ width: 5.6mm; height: 5.6mm; font-size: 7.5pt; }}
.steps.compact .step:not(:last-child)::before {{ left: 2.63mm; top: 5.6mm; }}
.steps.compact .h3 {{ font-size: 9pt; margin-bottom: 0.3mm; }}
.layer {{ border-radius: 2.5mm; padding: 2.2mm 3mm; margin-bottom: 1.8mm; display: flex; justify-content: space-between; gap: 2mm; align-items: baseline; }}
.layer b {{ font-family: var(--tac-font-display); font-weight: 600; font-size: 9pt; }}
.layer span {{ font-size: 7.5pt; line-height: 9pt; text-align: right; }}
.l-scope {{ background: var(--tac-pine-teal); color: var(--tac-white); }}
.l-gov {{ background: var(--tac-lavender-haze); color: var(--tac-pine-teal); }}
.l-data {{ background: var(--tac-soft-sky); color: var(--tac-pine-teal); }}
.l-ext {{ background: var(--tac-white); color: var(--tac-slate); border: 0.35mm solid var(--tac-pine-teal-20); }}
.l-ext b {{ color: var(--tac-pine-teal); }}
.chip {{ display: inline-block; border: 0.35mm solid var(--tac-pine-teal); color: var(--tac-pine-teal); border-radius: 99px; padding: 0.8mm 2.4mm;
  font-family: var(--tac-font-display); font-weight: 600; font-size: 7.5pt; margin: 0 1.2mm 1.2mm 0; }}
.tick {{ flex: none; width: 5.6mm; height: 5.6mm; border-radius: 50%; background: var(--tac-mint-20); display: flex; align-items: center; justify-content: center; }}
.tick svg {{ width: 3.4mm; height: 3.4mm; }}
/* precision: no lonely last words (brand-design-system.md 9.1.12) */
.p, .o-p, .cap, .body-sm, .get, .hubcard span {{ text-wrap: pretty; }}
.h1, .h3, .display-s, .cover-title, .o-title, .statement, .lede, .callout, .fn {{ text-wrap: balance; }}
/* booklet v3 */
.folio {{ position: absolute; bottom: {pn_bot}mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt;
  letter-spacing: 0.06em; text-transform: uppercase; display: flex; gap: 2mm; align-items: baseline; }}
.folio b {{ font-weight: 700; font-size: 7.5pt; letter-spacing: 0; }}
.display-s {{ font-family: var(--tac-font-display); font-weight: 700; font-size: 21pt; line-height: 1.12; color: var(--tac-pine-teal); margin: 3mm 0 5mm; }}
.hl {{ background: var(--tac-mint-20); box-decoration-break: clone; -webkit-box-decoration-break: clone; border-radius: 1mm;
  box-shadow: 0.8mm 0 0 var(--tac-mint-20), -0.8mm 0 0 var(--tac-mint-20); }}
.dark .hl {{ background: var(--tac-ghost-teal); }}
.pillar {{ display: flex; gap: 4mm; padding: 3.6mm 0; border-top: 0.3mm solid var(--tac-ghost-teal); }}
.pillar:first-child {{ border-top: none; padding-top: 0; }}
.num-xl {{ flex: none; width: 15mm; font-family: var(--tac-font-display); font-weight: 900; font-size: 26pt; line-height: 0.9; color: var(--tac-fresh-mint); }}
.lede {{ font-family: var(--tac-font-display); font-weight: 600; font-size: 10.5pt; line-height: 1.3; color: var(--tac-pine-teal); margin: -2mm 0 4.5mm; }}
.stack .layer {{ margin-bottom: 1.6mm; padding: 2.6mm 3.2mm; }}
.stack .layer:first-child {{ border-radius: 2.5mm 2.5mm 2.5mm 2.5mm; }}
.legend {{ display: flex; flex-wrap: wrap; gap: 2.4mm; margin: -1.5mm 0 4mm; }}
.key {{ display: inline-flex; align-items: center; gap: 1mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt;
  letter-spacing: 0.06em; text-transform: uppercase; color: var(--tac-slate); }}
.key i {{ width: 2.6mm; height: 2.6mm; border-radius: 50%; display: inline-block; }}
.wf .step .num {{ font-weight: 700; }}
.get {{ display: inline-block; margin-top: 1mm; background: var(--tac-mint-20); color: var(--tac-pine-teal); border-radius: 1.4mm;
  padding: 0.8mm 2mm; font-size: 8.5pt; line-height: 11pt; }}
.get b {{ font-family: var(--tac-font-display); font-weight: 700; }}
.statement {{ font-family: var(--tac-font-display); font-weight: 600; font-size: 13.5pt; line-height: 1.25; color: var(--tac-pine-teal); margin: 1mm 0 4mm; }}
.nextcard {{ position: absolute; background: var(--tac-white); border-radius: 3mm; padding: 4mm; z-index: 2; }}
.tick.dk {{ background: var(--tac-ghost-teal); }}
.people {{ margin-top: 5mm; display: grid; gap: 4.2mm; }}
.person b {{ display: block; font-family: var(--tac-font-display); font-weight: 600; font-size: 10.5pt; color: var(--tac-white); }}
.person span {{ display: block; font-size: 8.5pt; line-height: 11.5pt; color: var(--tac-white); }}
.person .prole {{ color: var(--tac-fresh-mint); margin-bottom: 0.6mm; }}
/* restraint components */
.namepanel {{ background: var(--tac-white); border-radius: 3mm; padding: 4mm 4mm 3mm; }}
.nameline {{ height: 11mm; border-bottom: 0.35mm solid var(--tac-pine-teal-20); }}
.fieldlabel {{ margin-top: 1.4mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; letter-spacing: 0.06em;
  text-transform: uppercase; color: var(--tac-slate); }}
.path {{ position: relative; margin-top: 4mm; padding-left: 0; }}
.path::before {{ content: ""; position: absolute; left: 3.6mm; top: 4mm; bottom: 4mm; width: 0.5mm; background: var(--tac-pine-teal); }}
.stop {{ position: relative; display: inline-block; border: 0.4mm solid var(--tac-pine-teal); background: var(--tac-canvas); color: var(--tac-pine-teal);
  border-radius: 99px; padding: 1.2mm 3.6mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 8.5pt; z-index: 1; }}
.stop.end {{ background: var(--tac-pine-teal); color: var(--tac-white); }}
.gates2 {{ padding: 3mm 0 3mm; }}
.gate {{ position: relative; display: grid; grid-template-columns: 7.7mm 9mm 1fr; gap: 2.4mm; align-items: start; margin-bottom: 3.6mm; }}
.gnum {{ width: 7.7mm; height: 7.7mm; border-radius: 50%; background: var(--tac-pine-teal); color: var(--tac-fresh-mint); display: flex; align-items: center;
  justify-content: center; font-family: var(--tac-font-display); font-weight: 700; font-size: 9pt; z-index: 1; }}
.gicon {{ width: 9mm; height: 9mm; border-radius: 2.4mm; background: var(--tac-mint-20); display: flex; align-items: center; justify-content: center; }}
.gicon svg {{ width: 5mm; height: 5mm; }}
.callout {{ margin-top: 4mm; background: var(--tac-pine-teal); color: var(--tac-white); border-radius: 2.5mm; padding: 3mm 4mm;
  font-family: var(--tac-font-display); font-weight: 600; font-size: 9.5pt; }}
.hub {{ background: var(--tac-pine-teal); color: var(--tac-white); border-radius: 2.5mm; }}
.hub b {{ font-family: var(--tac-font-display); font-weight: 600; display: block; margin: 1.2mm 0 0.5mm; }}
.hub span {{ display: block; color: var(--tac-white); line-height: 1.3; }}
.hub .hubtag {{ display: inline-block; }}
.hubtag {{ display: inline-block; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; letter-spacing: 0.06em; text-transform: uppercase;
  color: var(--tac-pine-teal); background: var(--tac-fresh-mint); border-radius: 99px; padding: 0.4mm 1.6mm; margin-bottom: 1mm; }}
.hubcard {{ background: var(--tac-white); border: 0.3mm solid var(--tac-pine-teal-20); border-radius: 2.5mm; }}
.hubcard b {{ display: block; font-family: var(--tac-font-display); font-weight: 600; color: var(--tac-pine-teal); margin: 0.6mm 0 0.6mm; }}
.hubcard span {{ display: block; color: var(--tac-slate); line-height: 1.3; }}
.hubnum {{ font-family: var(--tac-font-display); font-weight: 700; font-size: 7pt; color: var(--tac-earth-walnut); letter-spacing: 0.04em; }}
.f-mono {{ background: var(--tac-white); color: var(--tac-pine-teal); border: 0.3mm solid var(--tac-pine-teal-20); }}
.f-final {{ background: var(--tac-pine-teal); color: var(--tac-white); border: 0.3mm solid var(--tac-pine-teal); }}
.f-final i {{ color: var(--tac-fresh-mint); opacity: 1 !important; }}
/* one-pager (A4) */
.o-band {{ position: absolute; left: 0; right: 0; top: 0; background: var(--tac-pine-teal); overflow: hidden; }}
.o-title {{ font-family: var(--tac-font-display); font-weight: 700; font-size: 24pt; line-height: 1.12; color: var(--tac-white); }}
.o-title.mint {{ color: var(--tac-fresh-mint); text-transform: uppercase; font-weight: 900; font-size: 28pt; line-height: 1.0; }}
.o-h2 {{ font-family: var(--tac-font-display); font-weight: 700; font-size: 13pt; color: var(--tac-pine-teal); margin: 0 0 3mm; }}
.o-p {{ font-size: 10pt; line-height: 14pt; color: var(--tac-ink); }}
.o-card {{ background: var(--tac-white); border-radius: 4mm; padding: 5mm; }}
.o-foot {{ position: absolute; left: 0; right: 0; bottom: 0; background: var(--tac-pine-teal); color: var(--tac-white); }}
.o-flow {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 3mm; }}
.o-flow .fn {{ border-radius: 3mm; padding: 3mm; font-family: var(--tac-font-display); font-weight: 600; font-size: 9pt; line-height: 1.25; min-height: 22mm; position: relative; }}
.o-flow .fn i {{ display: block; font-style: normal; font-weight: 700; font-size: 8pt; margin-bottom: 1.5mm; opacity: 0.8; }}
.f-human {{ background: var(--tac-golden-apricot); color: var(--tac-pine-teal); }}
.f-gov {{ background: var(--tac-lavender-haze); color: var(--tac-pine-teal); }}
.f-out {{ background: var(--tac-sage-mist); color: var(--tac-pine-teal); }}
/* card */
.c-logo {{ position: absolute; height: 10.1mm; width: 54mm; }}
.c-name {{ position: absolute; font-family: var(--tac-font-display); font-weight: 700; font-size: 10pt; color: var(--tac-white); }}
.c-role {{ position: absolute; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; letter-spacing: 0.06em; text-transform: uppercase; color: var(--tac-fresh-mint); }}
.c-contact {{ position: absolute; font-size: 7pt; line-height: 9.5pt; color: var(--tac-white); }}
.c-line {{ position: absolute; font-family: var(--tac-font-display); font-weight: 600; font-size: 7.5pt; line-height: 9.5pt; color: var(--tac-pine-teal); }}
.c-tag {{ position: absolute; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; letter-spacing: 0.06em;
  text-transform: uppercase; color: var(--tac-earth-walnut); }}
.c-url {{ position: absolute; font-family: var(--tac-font-display); font-weight: 600; font-size: 6.5pt; color: var(--tac-pine-teal); }}
.c-qr {{ position: absolute; width: 22mm; height: 22mm; background: var(--tac-white); border-radius: 1.5mm; padding: 1mm; color: var(--tac-pine-teal); }}
"""


def css(rel, pw, ph, bleed):
    return CSS.format(rel=rel, pw=pw, ph=ph, b_top=bleed + 6, b_bot=bleed + 6, pn_bot=bleed + 5.6)


# ---------- booklet (A6, 105 x 148 trim) ----------
# Designed as spreads [2|3] [4|5] [6|7] [8|9] [10|11]; one brand moment per page
# (brand-design-system.md 9). Dark rhythm: 1, 4, 7, 12. Layout: layout-patterns.md 3.1.

WHO = {  # step colours follow diagrams.md semantics
    "human": ("golden-apricot", "pine-teal", "Person"),
    "ai": ("fresh-mint", "pine-teal", "AI"),
    "check": ("lavender-haze", "pine-teal", "Check"),
    "outcome": ("sage-mist", "pine-teal", "Outcome"),
}


def step_colours(who):
    """Colour restraint: every step is Pine Teal; only the AI step carries the accent (Fresh Mint)."""
    return ("fresh-mint", "pine-teal") if who == "ai" else ("pine-teal", "white")


def layer_hub(layers, width, v, big=False):
    """Monochrome hub: the first layer is the entry point (solid Pine Teal), linked to the rest in a 2-column grid of white cards."""
    hub, rest = layers[0], layers[1:]
    gap = 4
    col = (width - gap) / 2
    c1, c2 = col / 2, col + gap + col / 2
    fs_name, fs_text, pad = (10.5, 8.5, 3.6) if big else (9.5, 8, 3)
    cards = "".join(f'<div class="hubcard" style="padding:{pad}mm"><div class="hubnum">{i + 1:02d}</div><b style="font-size:{fs_name}pt">{t(fill(x["name"], v))}</b>'
                    f'<span style="font-size:{fs_text}pt">{t(fill(x["text"], v))}</span></div>' for i, x in enumerate(rest))
    return (f'<div class="hub" style="padding:{pad + 0.3}mm {pad + 0.3}mm"><span class="hubtag">Start here</span><b style="font-size:{fs_name + 0.5}pt">{t(fill(hub["name"], v))}</b>'
            f'<span style="font-size:{fs_text}pt">{t(fill(hub["text"], v))}</span></div>'
            f'<div style="position:relative;height:6mm">'
            f'<div style="position:absolute;left:{width/2:.2f}mm;top:0;width:0.35mm;height:3mm;background:var(--tac-pine-teal)"></div>'
            f'<div style="position:absolute;left:{c1:.2f}mm;top:3mm;width:{c2-c1:.2f}mm;height:0.35mm;background:var(--tac-pine-teal)"></div>'
            f'<div style="position:absolute;left:{c1:.2f}mm;top:3mm;width:0.35mm;height:3mm;background:var(--tac-pine-teal)"></div>'
            f'<div style="position:absolute;left:{c2:.2f}mm;top:3mm;width:0.35mm;height:3mm;background:var(--tac-pine-teal)"></div></div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{gap}mm">{cards}</div>')


def booklet_pages(c, v, qr, bleed):
    B = bleed
    W, H = 105 + 2 * B, 148 + 2 * B
    pages = []

    def margins(n):
        """odd pages (recto): spine left; even (verso): spine right. Returns css left/right for the text box."""
        inner, outer = B + 8, B + 6
        return (inner, outer) if n % 2 else (outer, inner)

    def box(n, top=6, bottom=10):
        l, r = margins(n)
        return f"left:{l}mm;right:{r}mm;top:{B+top}mm;bottom:{B+bottom}mm"

    def folio(n, label, dark=False):
        l, r = margins(n)
        side = f"right:{r}mm;text-align:right" if n % 2 else f"left:{l}mm"
        col = "var(--tac-fresh-mint)" if dark else "var(--tac-earth-walnut)"
        num = "var(--tac-white)" if dark else "var(--tac-pine-teal)"
        return (f'<div class="folio" style="{side};color:{col}"><b style="color:{num}">{n:02d}</b>'
                f'<span>{e(label)}</span></div>')

    for n, p in enumerate(c["pages"], start=1):
        kind = p["kind"]
        x = {k: fill(val, v) if isinstance(val, str) else val for k, val in p.items()}
        lab = x.get("eyebrow", "")
        if kind == "cover":
            mw, mh = motif_size("M1-bend", 80, 180)
            pages.append(f"""<section class="pg dark">
{motif_box("M1-bend", W - mw + 14, H - mh + 6, mw, rotate=180)}
<div class="cover-logo" style="left:{B+8}mm;top:{B+8}mm">{svg_inline("tac-logo-horizontal-tagline-on-teal.svg")}</div>
<div class="cover-title" style="left:{B+8}mm;top:{B+34}mm;width:88mm;font-size:29pt">{t(x["title"])}</div>
<div style="position:absolute;left:{B+8}mm;top:{B+80}mm;width:60mm">
  <div style="font-family:var(--tac-font-display);font-weight:600;font-size:8pt;color:var(--tac-white)">{t(x["foot1"])}</div>
  <div class="cap" style="color:var(--tac-white);margin-top:0.6mm">{t(x["foot2"])}</div></div></section>""")
        elif kind == "problem":
            title = t(x["title"])
            hl = x.get("highlight", "")
            if hl and e(hl) in title:
                title = title.replace(e(hl), f'<span class="hl">{e(hl)}</span>', 1)
            pages.append(f"""<section class="pg"><div class="in" style="{box(n)}">
<div class="namepanel"><div class="eb">{t(x["name_label"])}</div><div class="nameline"></div>
<div class="fieldlabel">{t(x.get("name_hint", ""))}</div></div>
<div class="eb" style="margin-top:18mm">{t(x["eyebrow"])}</div>
<div class="display-s" style="font-size:23pt;line-height:1.1;margin:3mm 0 7mm">{title}</div>
<div class="p" style="font-size:10pt;line-height:14.5pt">{t(x["body"])}</div>
</div>{folio(n, lab)}</section>""")
        elif kind == "gates":
            rows = "".join(
                f'<div class="gate"><div class="gnum">{i + 1}</div><div class="gicon"><svg viewBox="0 0 24 24" fill="none" stroke="#0E3F3A" stroke-width="1.6" '
                f'stroke-linecap="round" stroke-linejoin="round">{ICONS[g["icon"]]}</svg></div><div><div class="h3" style="font-size:10.5pt">{t(fill(g["title"], v))}</div>'
                f'<div class="p">{t(fill(g["body"], v))}</div></div></div>' for i, g in enumerate(x["gates"]))
            pages.append(f"""<section class="pg"><div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div>
<div class="path">
  <div class="stop">{t(x["start"])}</div>
  <div class="gates2">{rows}</div>
  <div class="stop end">{t(x["end"])}</div>
</div>
<div class="callout">{t(x["caption"])}</div>
</div>{folio(n, lab)}</section>""")
        elif kind == "pillars":
            items = "".join(
                f'<div class="pillar"><div class="num-xl">{i + 1:02d}</div><div><div class="h3" style="color:var(--tac-white)">{t(fill(it["title"], v))}</div>'
                f'<div class="p" style="color:var(--tac-white)">{t(fill(it["body"], v))}</div></div></div>' for i, it in enumerate(x["items"]))
            pages.append(f"""<section class="pg dark"><div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div>
<div style="margin-top:4mm">{items}</div>
</div>{folio(n, lab, True)}</section>""")
        elif kind == "layers":
            pages.append(f"""<section class="pg"><div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div>
<div class="lede">{t(x["sub"])}</div>
{layer_hub(x["layers"], 105 - 14, v)}
<div class="cap" style="margin-top:4mm">{t(x["caption"])}</div>
</div>{folio(n, lab)}</section>""")
        elif kind == "workflow":
            steps = ""
            for i, it in enumerate(x["steps"]):
                bg, fg = step_colours(it.get("who", "human"))
                steps += (f'<div class="step"><div class="num" style="background:var(--tac-{bg});color:var(--tac-{fg})">{i + 1}</div>'
                          f'<div><div class="h3">{t(fill(it["title"], v))}</div><div class="p">{t(fill(it["body"], v))}</div></div></div>')
            legend = "".join(f'<span class="key"><i style="background:var(--tac-{WHO[k][0]})"></i>{WHO[k][2]}</span>' for k in ("human", "ai", "check", "outcome"))
            pages.append(f"""<section class="pg"><div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div>
<div class="steps compact wf" style="margin-top:2mm">{steps}</div>
<div class="cap">{t(x.get("caption", ""))}</div>
</div>{folio(n, lab)}</section>""")
        elif kind == "principles":
            tick = (f'<div class="tick dk"><svg viewBox="0 0 24 24" fill="none" stroke="#4EE796" stroke-width="2.6" '
                    f'stroke-linecap="round" stroke-linejoin="round">{ICONS["check"]}</svg></div>')
            rows = "".join(f'<div class="row" style="margin-bottom:2.8mm;gap:2.8mm">{tick}<div><div class="h3" style="font-size:9.5pt;color:var(--tac-white)">{t(fill(it["title"], v))}</div>'
                           f'<div class="p" style="color:var(--tac-white)">{t(fill(it["body"], v))}</div></div></div>' for it in x["items"])
            pages.append(f"""<section class="pg dark"><div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1" style="font-size:15pt">{t(x["title"])}</div>{rows}
</div>{folio(n, lab, True)}</section>""")
        elif kind == "steps":
            steps = "".join(
                f'<div class="step"><div class="num">{i + 1}</div><div><div class="eb">{t(fill(it["label"], v))}</div>'
                f'<div class="h3">{t(fill(it["title"], v))}</div><div class="get"><b>You get</b> {t(fill(it["get"], v))}</div></div></div>'
                for i, it in enumerate(x["steps"]))
            mw, mh = motif_size("M1-bend", 46, 270)
            ml = -6 if n % 2 == 0 else W - mw + 6   # bottom outer corner
            rot, mir = (270, False) if n % 2 == 0 else (180, False)
            pages.append(f"""<section class="pg">
{motif_box("M1-bend", ml, H - mh + 7, mw, rotate=rot, mirror=mir)}
<div class="in" style="{box(n, bottom=60)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div><div class="steps">{steps}</div>
<div class="cap">{t(x.get("caption", ""))}</div>
</div></section>""")  # blind folio: motif in the bottom outer corner
        elif kind == "proof":
            s_ = 0.16
            lw, lh = 527 * s_, 394 * s_
            outer_x = W - B if n % 2 else B
            loops = motif_box("M3-stadium", outer_x - lw / 2, H - B - 30 - lh / 2, lw)
            l, r = margins(n)
            pages.append(f"""<section class="pg">{loops}<div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div>
<div class="statement">{t(x["body"])}</div>
<div class="p">{t(x.get("body2", ""))}</div></div>
<div class="nextcard" style="left:{l}mm;bottom:{B+18}mm;width:62mm">
<div class="eb">{t(x["next_label"])}</div><div class="h3" style="margin-top:1.5mm;font-size:10.5pt">{t(x["next"])}</div></div>
</section>""")  # blind folio
        elif kind == "niha_layers":
            rows = "".join(f'<div class="row" style="margin-bottom:3.2mm">{icon(it["icon"], "white")}<div><div class="h3">{t(fill(it["title"], v))}</div>'
                           f'<div class="p">{t(fill(it["body"], v))}</div></div></div>' for i, it in enumerate(x["items"]))
            l, r = margins(n)
            sp = motif_box("M6-sparkles", W - r - 24, B + 5, 24) if n % 2 == 0 else motif_box("M6-sparkles", W - r - 24, B + 5, 24)
            pages.append(f"""<section class="pg tint">{sp}<div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1" style="width:58mm">{t(x["title"])}</div>
<div class="p" style="margin-bottom:5mm">{t(x["body"])}</div>{rows}
</div>{folio(n, lab)}</section>""")
        elif kind == "niha_gate":
            pq = qr_svg(fill(x.get("qr_url", ""), v))
            qb = f'<div class="qr" style="width:21mm;height:21mm">{pq}</div>' if pq else '<div class="qr ph" style="width:21mm;height:21mm">QR</div>'
            steps = "".join(f'<div class="step"><div class="num">{i + 1}</div><div><div class="p" style="font-family:var(--tac-font-display);font-weight:600;color:var(--tac-pine-teal)">{t(fill(it, v))}</div></div></div>'
                            for i, it in enumerate(x["steps"]))
            chips = "".join(f'<span class="chip">{e(cc)}</span>' for cc in x["chips"])
            rw, rh = motif_size("M5-ring", 44)
            outer = W - rw + 14 if n % 2 else -14
            l, r = margins(n)
            pages.append(f"""<section class="pg tint">{motif_box("M5-ring", outer, H - rh + 12, rw)}
<div class="in" style="{box(n)}">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1">{t(x["title"])}</div><div class="steps compact">{steps}</div>
<div style="margin:1mm 0 3mm">{chips}</div>
<div class="p" style="font-size:8.5pt;line-height:11pt">{t(x.get("lead", ""))}</div></div>
<div style="position:absolute;left:{l}mm;bottom:{B+16}mm;display:flex;gap:3.5mm;align-items:flex-end">{qb}
<div class="p" style="font-size:8.5pt;line-height:11pt"><b style="font-family:var(--tac-font-display);font-weight:600">{t(x["qr_title"])}</b><br>{t(x["qr_label"])}</div></div>
</section>""")  # blind folio
        elif kind == "back":
            s_ = 0.19
            lw, lh = 527 * s_, 394 * s_
            cy = H - B - 36
            loops = motif_box("M3-stadium", W - B - lw / 2, cy - lh / 2, lw)
            qs = 21
            q = f'<div class="qr" style="position:absolute;left:{W-B-6-qs}mm;top:{cy-qs/2}mm;width:{qs}mm;height:{qs}mm">{qr}</div>' if qr else \
                f'<div class="qr ph" style="position:absolute;left:{W-B-6-qs}mm;top:{cy-qs/2}mm;width:{qs}mm;height:{qs}mm">QR</div>'
            people = ""
            for i in range(int(v.get("team.count", "0"))):
                role = v.get(f"team.{i}.role", "")
                if v.get(f"team.{i}.slug") == v.get("niha.lead.slug"):
                    role += " · leads niha"
                people += (f'<div class="person"><b>{e(v.get(f"team.{i}.name", ""))}</b><span class="prole">{e(role)}</span>'
                           f'<span>{e(v.get(f"team.{i}.email", ""))}</span><span>{e(v.get(f"team.{i}.phone", ""))}</span></div>')
            pages.append(f"""<section class="pg dark">{loops}{q}
<div class="in" style="left:{B+6}mm;right:{B+8}mm;top:{B+6}mm;bottom:{B+5.39}mm">
<div class="eb">{t(x["eyebrow"])}</div><div class="h1" style="font-size:18pt">{t(x["title"])}</div>
<div class="people">{people}</div>
<div class="eb" style="position:absolute;left:0;bottom:16mm;width:34mm;line-height:1.5">{t(x["qr_label"])}</div>
<div style="position:absolute;left:0;bottom:0;width:8mm;height:8mm">{svg_inline("tac-logo-mark-light.svg")}</div>
<div class="cap" style="position:absolute;left:11mm;bottom:0;color:var(--tac-white);width:40mm">{t(x["foot"])}</div>
</div></section>""")
        else:
            sys.exit(f"unknown booklet page kind {kind}")
    return pages


# ---------- business card (India / US: 3.5 x 2 in = 88.9 x 50.8 trim) ----------

def card_pages(c, v, qr, bleed):
    """Business card, 3.5 x 2 in. Front: Pine Teal with the M1 bend sweeping off the bottom-right corner.
    Back: Canvas with M3 stadium loops radiating from the right edge, QR tile on top (the 'fingerprint')."""
    B = bleed
    W, H = 88.9 + 2 * B, 50.8 + 2 * B
    txt = {k: fill(val, v) for k, val in c.items() if isinstance(val, str)}
    q = qr if qr else "QR"
    qcls = "c-qr" if qr else "c-qr ph"
    # M1 bend, rotated 180 so its open ends leave through the right and bottom edges (2 mm past the bleed)
    bend_w = 50.0
    bend_h = bend_w * 603 / 837
    bend = motif_box("M1-bend", W - bend_w + 8.5, H - bend_h + 3.5, bend_w, rotate=180)
    front = f'''<section class="pg dark">{bend}
<div class="c-logo" style="left:{B+5}mm;top:{B+5}mm">{svg_inline("tac-logo-horizontal-on-teal.svg")}</div>
<div class="c-name" style="left:{B+5}mm;top:{B+22}mm">{t(txt["name"])}</div>
<div class="c-role" style="left:{B+5}mm;top:{B+27.4}mm">{t(txt["role"])}</div>
<div class="c-contact" style="left:{B+5}mm;bottom:{B+5}mm">{t(txt["contact"])}</div></section>'''
    # M3 stadium loops centred on the right trim edge; the QR tile sits inside the innermost loop
    s_ = 0.21  # mm per pattern unit: inner hole half-width (131 units) = 27.5 mm, room for a 20 mm tile
    loop_w, loop_h = 527 * s_, 394 * s_
    loops = motif_box("M3-stadium", W - B - loop_w / 2, (H - loop_h) / 2, loop_w)
    qs = 20
    qx = W - B - 5 - qs
    back = f'''<section class="pg">{loops}
<div class="c-line" style="left:{B+5}mm;top:{B+5.6}mm;width:27mm;font-size:9pt;line-height:11pt">{t(txt["line"])}</div>
<div class="c-tag" style="left:{B+5}mm;bottom:{B+5}mm;width:27mm">{t(txt.get("tagline", ""))}</div>
<div class="{qcls}" style="left:{qx}mm;top:{B+(50.8-qs)/2}mm;width:{qs}mm;height:{qs}mm">{q}</div></section>'''
    return [front, back]


# ---------- event one-pager (A4, 2 sides) ----------

def onepager_pages(c, v, qr, bleed):
    """Event one-pager, A4 two sides (A-R07). Front: M1 arching through the header corner (path forward).
    Back: M3 loops framing the waitlist QR (scan to reach the product). Same gestures as card and booklet."""
    B = bleed
    W, H = 210 + 2 * B, 297 + 2 * B
    M = B + 13
    f = lambda s_: t(fill(s_, v))
    a, b = c["side1"], c["side2"]
    tick = (f'<div class="tick"><svg viewBox="0 0 24 24" fill="none" stroke="#0E3F3A" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS["check"]}</svg></div>')
    # ---------- front ----------
    bw, bh = motif_size("M1-bend", 112, 0)
    bend = motif_box("M1-bend", W - bw + 6, -6, bw, mirror=True)
    layers = layer_hub(a["layers"], (210 - 26 - 10) * 1.08 / 2.08, v, big=False)
    steps = ""
    for i, x in enumerate(a["steps"]):
        bg, fg = step_colours(x.get("who", "human"))
        steps += (f'<div class="step" style="padding-bottom:3.4mm;gap:3.5mm"><div class="num" style="width:7.5mm;height:7.5mm;font-size:9pt;'
                  f'background:var(--tac-{bg});color:var(--tac-{fg})">{i + 1}</div><div><div class="h3" style="font-size:10.5pt;margin-bottom:0.4mm">{f(x["title"])}</div>'
                  f'<div class="o-p" style="font-size:9pt;line-height:12pt">{f(x["body"])}</div></div></div>')
    legend = "".join(f'<span class="key" style="font-size:7pt"><i style="background:var(--tac-{WHO[k][0]});width:3mm;height:3mm"></i>{WHO[k][2]}</span>'
                     for k in ("human", "ai", "check", "outcome"))
    principles = "".join(f'<div class="o-card" style="padding:3.6mm 4mm;display:flex;gap:2.6mm;align-items:center">{tick}'
                         f'<div class="h3" style="font-size:9.5pt;margin:0;line-height:1.25">{f(x)}</div></div>' for x in a["principles"])
    q1 = f'<div class="qr" style="width:20mm;height:20mm;padding:1mm">{qr}</div>' if qr else '<div class="qr ph" style="width:20mm;height:20mm">QR</div>'
    side1 = f"""<section class="pg">
<div class="o-band" style="height:{B+84}mm">{bend}
  <div style="position:absolute;left:{M}mm;top:{B+12}mm;width:56mm;height:10.6mm">{svg_inline("tac-logo-horizontal-tagline-on-teal.svg")}</div>
  <div class="eb" style="position:absolute;left:{M}mm;top:{B+35}mm;color:var(--tac-fresh-mint)">{f(a["eyebrow"])}</div>
  <div class="o-title" style="position:absolute;left:{M}mm;top:{B+41}mm;width:112mm;font-size:23pt;line-height:1.12">{f(a["title"])}</div>
</div>
<div style="position:absolute;left:{M}mm;right:{M}mm;top:{B+93}mm;display:grid;grid-template-columns:1.08fr 1fr;gap:10mm">
  <div><div class="eb">{f(a["what_title"])}</div>
    <div style="font-family:var(--tac-font-display);font-weight:500;font-size:10pt;line-height:13.8pt;color:var(--tac-pine-teal);margin:2mm 0 5mm">{f(a["what"])}</div>
    <div class="eb" style="margin-bottom:2.5mm">{f(a["layers_title"])}</div>{layers}</div>
  <div><div class="eb">{f(a["steps_title"])}</div>
    <div style="height:3.5mm"></div>
    <div class="steps">{steps}</div>
    <div class="cap" style="font-size:8pt">{f(a.get("steps_caption", ""))}</div></div>
</div>
<div style="position:absolute;left:{M}mm;right:{M}mm;bottom:{B+33}mm">
  <div class="eb" style="margin-bottom:2.5mm">{f(a["principles_title"])}</div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm">{principles}</div>
</div>
<div class="o-foot" style="height:{B+28}mm">
  <div style="position:absolute;left:{M}mm;top:3.2mm"><div class="eb" style="color:var(--tac-fresh-mint)">{f(c["contact_label"])}</div>
  <div class="o-p" style="color:var(--tac-white);margin-top:1.5mm"><b style="font-family:var(--tac-font-display);font-weight:600">{f(c["name"])}</b> · {f(c["role"])}<br>{f(c["contact"])}</div>
  <div class="o-p" style="color:var(--tac-fresh-mint);font-size:8.5pt;margin-top:0.2mm">{f(c.get("footprint", ""))}</div></div>
  <div style="position:absolute;right:{M}mm;top:2.5mm;display:flex;gap:3mm;align-items:center">
    <div class="o-p" style="color:var(--tac-white);font-size:8.5pt;line-height:11pt;text-align:right">{f(c["qr_label"])}</div>{q1}</div>
</div></section>"""
    # ---------- back ----------
    cards = "".join(f'<div class="o-card" style="display:flex;gap:3.5mm">{icon(x["icon"], "mint-tint")}'
                    f'<div><div class="h3" style="font-size:11pt">{f(x["title"])}</div><div class="o-p" style="font-size:9.5pt;line-height:13pt">{f(x["body"])}</div></div></div>'
                    for i, x in enumerate(b["layers"]))
    tones = ["f-mono", "f-mono", "f-mono", "f-mono", "f-final"]
    flow = "".join(f'<div class="fn {tones[i % 5]}"><i>{i + 1:02d}</i>{f(x)}</div>' for i, x in enumerate(b["flow"]))
    chips = "".join(f'<span class="chip" style="font-size:9pt;padding:1.2mm 3.5mm">{e(x)}</span>' for x in b["chips"])
    sov = "".join(f'<div class="row" style="margin-bottom:2.4mm;gap:3mm">{tick}<div class="o-p">{f(x)}</div></div>' for x in b["sovereignty"])
    nq = qr_svg(fill(b.get("qr_url", ""), v))
    s_ = 0.21
    lw, lh = 527 * s_, 394 * s_
    cy = H - B - 33
    loops = motif_box("M3-stadium", W - B - lw / 2, cy - lh / 2, lw)
    qs = 24
    q2 = (f'<div class="qr" style="position:absolute;left:{W-B-7-qs}mm;top:{cy-qs/2}mm;width:{qs}mm;height:{qs}mm">{nq}</div>' if nq else
          f'<div class="qr ph" style="position:absolute;left:{W-B-7-qs}mm;top:{cy-qs/2}mm;width:{qs}mm;height:{qs}mm">QR</div>')
    side2 = f"""<section class="pg">
<div class="o-band" style="height:{B+84}mm">
  <div class="eb" style="position:absolute;left:{M}mm;top:{B+14}mm;color:var(--tac-fresh-mint)">{f(b["eyebrow"])}</div>
  <div class="o-title mint" style="position:absolute;left:{M}mm;top:{B+21}mm;width:170mm;font-size:31pt">{f(b["title"])}</div>
  <div class="o-p" style="position:absolute;left:{M}mm;top:{B+52}mm;width:150mm;color:var(--tac-white);font-size:11.5pt;line-height:15.5pt">{f(b["line"])}</div>
  <div class="o-p" style="position:absolute;left:{M}mm;top:{B+70}mm;color:var(--tac-fresh-mint);font-size:9pt">{f(b.get("lead", ""))}</div>
</div>
<div style="position:absolute;left:{M}mm;right:{M}mm;top:{B+94}mm">
  <div class="eb" style="margin-bottom:2.5mm">{f(b["layers_title"])}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:8mm">{cards}</div>
  <div class="eb" style="margin-bottom:2.5mm">{f(b["flow_title"])}</div>
  <div class="o-flow" style="margin-bottom:3mm">{flow}</div>
  <div style="margin-bottom:8mm"><span class="o-p" style="font-size:9pt;margin-right:2mm">{f(b["chips_label"])}</span>{chips}</div>
  <div class="eb" style="margin-bottom:2.5mm">{f(b["sovereignty_title"])}</div>{sov}
</div>
{loops}{q2}
<div style="position:absolute;left:{M}mm;bottom:{B+14}mm;width:100mm">
  <div class="eb">{f(b["cta_label"])}</div>
  <div style="font-family:var(--tac-font-display);font-weight:700;font-size:20pt;line-height:1.1;color:var(--tac-pine-teal);margin:1.5mm 0 2mm">{f(b["cta"])}</div>
  <div class="o-p" style="font-size:9pt;color:var(--tac-slate)">{f(b["cta_sub"])}</div></div>
</section>"""
    return [side1, side2]


# ---------- tri-fold brochure (A4 landscape, roll fold, 2 sides x 3 panels) ----------
# Panels in mm from the left trim. The flap that folds in is 3 mm narrower so it tucks
# in cleanly (layout-patterns.md 3.4). Outside: [flap | back | cover]; inside: [left | centre | right],
# where inside-right is the reverse of the flap. Every panel has its own brand moment and
# no motif crosses a fold (brand-design-system.md 6.3 rule 5: ribbons leave through the bleed only).
TRIFOLD_OUT = (("flap", 0, 97), ("back", 97, 100), ("cover", 197, 100))
TRIFOLD_IN = (("left", 0, 100), ("centre", 100, 100), ("right", 200, 97))


def brochure_pages(c, v, qr, bleed):
    """Tri-fold brochure (A-R06). Story: cover opens on who we are + the problem (inside-left beside the flap),
    then the full spread shows how we build and niha; the back resolves to the six-week start and the person (M3 + QR)."""
    B = bleed
    W, H = 297 + 2 * B, 210 + 2 * B
    PAD, EDGE, TOP, BOT = 9, 12, 11, 10  # panel margins: from a fold, from a side trim (A4 page margin), top, bottom
    f = lambda s_: t(fill(s_, v))
    o, i_ = c["outside"], c["inside"]

    def px(x):  # panel x in sheet coordinates
        return B + x

    def box(x, w, top=TOP, bottom=BOT, extra=""):
        lm = EDGE if x == 0 else PAD           # panel on the left trim
        rm = EDGE if x + w >= 297 else PAD     # panel on the right trim
        return f'position:absolute;left:{px(x) + lm:.2f}mm;width:{w - lm - rm:.2f}mm;top:{B + top}mm;bottom:{B + bottom}mm;{extra}'

    def bg(x, w, colour, left_bleed=False, right_bleed=False):
        l = 0 if left_bleed else px(x)
        r = W if right_bleed else px(x + w)
        return f'<div style="position:absolute;left:{l:.2f}mm;width:{r - l:.2f}mm;top:0;height:{H}mm;background:var(--tac-{colour})"></div>'

    tick_dk = (f'<div class="tick dk"><svg viewBox="0 0 24 24" fill="none" stroke="#4EE796" stroke-width="2.6" '
               f'stroke-linecap="round" stroke-linejoin="round">{ICONS["check"]}</svg></div>')

    # ===== outside =====
    fl, bk, cv = o["flap"], o["back"], o["cover"]
    (_, fx, fw), (_, bx, bw_), (_, cx, cw) = TRIFOLD_OUT

    # flap (Canvas): the problem + four gates. Brand moment: typographic highlight.
    title = f(fl["title"])
    hl = fill(fl.get("highlight", ""), v)
    if hl and e(hl) in title:
        title = title.replace(e(hl), f'<span class="hl">{e(hl)}</span>', 1)
    gates = "".join(
        f'<div class="gate" style="grid-template-columns:7mm 1fr;gap:3mm;margin-bottom:4.2mm"><div class="gicon" style="width:7mm;height:7mm;border-radius:2mm">'
        f'<svg viewBox="0 0 24 24" fill="none" stroke="#0E3F3A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" style="width:4.2mm;height:4.2mm">'
        f'{ICONS[g["icon"]]}</svg></div><div><div class="h3" style="font-size:10pt">{f(g["title"])}</div><div class="p">{f(g["body"])}</div></div></div>'
        for g in fl["gates"])
    flap = f"""<div style="{box(fx, fw)}">
<div class="eb">{f(fl["eyebrow"])}</div>
<div class="display-s" style="font-size:22pt;line-height:1.08;margin:3mm 0 5mm">{title}</div>
<div class="p" style="font-size:9.5pt;line-height:13.5pt;margin-bottom:8mm">{f(fl["body"])}</div>
<div class="eb" style="margin-bottom:3.5mm">{f(fl["gates_title"])}</div>{gates}
<div class="callout" style="margin-top:1mm">{f(fl["caption"])}</div></div>"""

    # back (Canvas): first six weeks + contact; M3 loops (turned upright) rise from the bottom trim and frame the QR.
    steps = "".join(
        f'<div class="step" style="padding-bottom:2.8mm"><div class="num">{k + 1}</div><div><div class="eb">{f(s_["label"])}</div>'
        f'<div class="h3">{f(s_["title"])}</div><div class="get"><b>You get</b> {f(s_["get"])}</div></div></div>'
        for k, s_ in enumerate(bk["steps"]))
    s3 = 0.215  # mm per pattern unit
    lw, lh = motif_size("M3-stadium", 394 * s3, 90)
    lcx = px(bx) + bw_ / 2
    loops = motif_box("M3-stadium", lcx - lw / 2, H - B - lh / 2, lw, rotate=90)
    qs = 21
    qtop = H - B - 4 - qs
    q = (f'<div class="qr" style="position:absolute;left:{lcx - qs / 2:.2f}mm;top:{qtop:.2f}mm;width:{qs}mm;height:{qs}mm;padding:1mm">{qr}</div>' if qr else
         f'<div class="qr ph" style="position:absolute;left:{lcx - qs / 2:.2f}mm;top:{qtop:.2f}mm;width:{qs}mm;height:{qs}mm">QR</div>')
    people = "".join(
        f'<div style="margin-top:{2 if k == 0 else 3}mm"><div class="h3" style="margin:0">{f(pp["name"])}</div>'
        f'<div class="cap" style="font-size:8pt;margin-bottom:0.6mm">{f(pp["role"])}</div>'
        f'<div class="p" style="font-size:8.5pt;line-height:11pt">{f(pp["contact"])}</div></div>'
        for k, pp in enumerate(bk["contacts"]))
    back = f"""{loops}{q}<div style="{box(bx, bw_)}">
<div class="eb">{f(bk["eyebrow"])}</div><div class="h1" style="font-size:17pt">{f(bk["title"])}</div>
<div class="steps" style="margin-top:4mm">{steps}</div>
<div class="cap" style="font-size:8pt;margin-top:-1mm">{f(bk["caption"])}</div>
<div style="margin-top:5mm;border-top:0.3mm solid var(--tac-pine-teal-20);padding-top:3.5mm">
  <div class="eb">{f(bk["contact_label"])}</div>
  {people}
  <div class="cap" style="margin-top:2.6mm">{f(bk["qr_label"])}</div>
</div></div>"""

    # cover (Pine Teal): logo, display line, AI-native + platform sub, event line. M1 bend from the bottom-right corner.
    mw, mh = motif_size("M1-bend", 84, 180)
    bend = motif_box("M1-bend", W - mw + 14, H - mh + 6, mw, rotate=180)
    cover = f"""{bend}
<div class="cover-logo" style="left:{px(cx) + PAD}mm;top:{B + 13}mm">{svg_inline("tac-logo-horizontal-tagline-on-teal.svg")}</div>
<div class="cover-title" style="left:{px(cx) + PAD}mm;top:{B + 46}mm;width:{cw - PAD - EDGE}mm;font-size:31pt">{f(cv["title"])}</div>
<div class="cover-sub" style="left:{px(cx) + PAD}mm;top:{B + 88}mm;width:{cw - PAD - EDGE}mm;font-size:11.5pt;line-height:1.3">{f(cv["sub"])}</div>
<div style="position:absolute;left:{px(cx) + PAD}mm;top:{B + 120}mm;width:60mm">
  <div class="eb" style="color:var(--tac-fresh-mint)">{f(cv["event_label"])}</div>
  <div style="font-family:var(--tac-font-display);font-weight:600;font-size:9pt;color:var(--tac-white);margin-top:1.2mm">{f(cv["foot1"])}</div>
  <div class="cap" style="color:var(--tac-white);margin-top:0.6mm">{f(cv["foot2"])}</div></div>"""

    outside = (f'<section class="pg">{bg(fx, fw, "canvas", left_bleed=True)}{bg(bx, bw_, "canvas")}'
               f'{bg(cx, cw, "pine-teal", right_bleed=True)}{flap}{back}{cover}</section>')

    # ===== inside =====
    lf, ce, rt = i_["left"], i_["centre"], i_["right"]
    (_, lx, lw_), (_, ex, ew), (_, rx, rw) = TRIFOLD_IN

    # left (Pine Teal): who we are + three pillars. Brand moment: Mint numerals.
    pillars = "".join(
        f'<div class="pillar" style="padding:3.4mm 0"><div class="num-xl" style="width:13mm;font-size:22pt">{k + 1:02d}</div><div>'
        f'<div class="h3" style="color:var(--tac-white)">{f(p["title"])}</div><div class="p" style="color:var(--tac-white)">{f(p["body"])}</div></div></div>'
        for k, p in enumerate(lf["pillars"]))
    left = f"""<div class="dark" style="{box(lx, lw_)}">
<div class="eb">{f(lf["eyebrow"])}</div>
<div style="font-family:var(--tac-font-display);font-weight:700;font-size:14.5pt;line-height:1.2;color:var(--tac-fresh-mint);margin:2.5mm 0 4mm">{f(lf["title"])}</div>
<div class="p" style="color:var(--tac-white)">{f(lf["body"])}</div>
<div class="eb" style="margin:8mm 0 1mm">{f(lf["pillars_title"])}</div>{pillars}
<div style="position:absolute;left:0;right:0;bottom:0;border-top:0.3mm solid var(--tac-ghost-teal);padding-top:3.5mm">
  <div class="eb">{f(lf["proof_label"])}</div>
  <div class="p" style="color:var(--tac-white);margin-top:1.2mm">{f(lf["proof"])}</div></div></div>"""

    # centre (Canvas): how we build. Brand moment: the layer hub + actor-coloured steps.
    layers = layer_hub(ce["layers"], ew - 2 * PAD, v)  # centre panel sits between two folds
    wf = ""
    for k, s_ in enumerate(ce["steps"]):
        b_, fg = step_colours(s_.get("who", "human"))
        wf += (f'<div class="step" style="padding-bottom:1.5mm"><div class="num" style="background:var(--tac-{b_});color:var(--tac-{fg})">{k + 1}</div>'
               f'<div class="h3" style="padding-top:0.9mm">{f(s_["title"])}</div></div>')  # titles only: the one-pager carries the detail
    centre = f"""<div style="{box(ex, ew)}">
<div class="eb">{f(ce["eyebrow"])}</div>
<div class="h1" style="font-size:15pt;margin:2mm 0 3mm">{f(ce["title"])}</div>
<div class="p" style="margin-bottom:3.5mm">{f(ce["what"])}</div>
{layers}
<div class="eb" style="margin:4.5mm 0 2.2mm">{f(ce["steps_title"])}</div>
<div class="steps compact wf">{wf}</div>
<div class="cap" style="font-size:8pt;margin-top:0.5mm">{f(ce["caption"])}</div></div>"""

    # right (Mint Tint): niha. Brand moment: M6 sparkles (a new thing, coming soon) at the top outer corner.
    sp = motif_box("M6-sparkles", px(rx + rw) - EDGE - 21, B + 7, 21)
    rows = "".join(f'<div class="row" style="margin-bottom:2.6mm;gap:2.6mm">{icon(it["icon"], "white")}<div>'
                   f'<div class="h3" style="font-size:9.5pt;margin-bottom:0.3mm">{f(it["title"])}</div><div class="p" style="font-size:8.5pt;line-height:11pt">{f(it["body"])}</div></div></div>'
                   for it in rt["layers"])
    gate = "".join(f'<div class="step"><div class="num">{k + 1}</div><div class="p" style="font-family:var(--tac-font-display);font-weight:600;'
                   f'color:var(--tac-pine-teal);font-size:8.5pt;line-height:11pt;padding-top:0.6mm">{f(s_)}</div></div>' for k, s_ in enumerate(rt["flow"]))
    chips = "".join(f'<span class="chip" style="font-size:7pt;background:var(--tac-white)">{e(x)}</span>' for x in rt["chips"])
    nq = qr_svg(fill(rt.get("qr_url", ""), v))
    nqb = (f'<div class="qr" style="width:20mm;height:20mm;padding:1mm;flex:none">{nq}</div>' if nq else
           '<div class="qr ph" style="width:20mm;height:20mm;flex:none">QR</div>')
    right = f"""{sp}<div style="{box(rx, rw)}">
<div class="eb" style="width:52mm">{f(rt["eyebrow"])}</div>
<div class="h1" style="font-size:17pt;width:58mm;margin:2mm 0 2.5mm">{f(rt["title"])}</div>
<div class="p" style="margin-bottom:4.5mm">{f(rt["line"])}</div>
{rows}
<div class="eb" style="margin:3.5mm 0 2.4mm">{f(rt["flow_title"])}</div>
<div class="steps compact">{gate}</div>
<div style="margin-top:0.5mm">{chips}</div>
<div style="position:absolute;left:0;right:0;bottom:0;display:flex;gap:3.5mm;align-items:flex-end">{nqb}
  <div><div class="h3" style="font-size:10pt">{f(rt["qr_title"])}</div><div class="cap" style="font-size:8pt">{f(rt["qr_label"])}</div>
  <div class="cap" style="font-size:8pt;margin-top:1.2mm">{f(rt["lead"])}</div></div></div></div>"""

    inside = (f'<section class="pg">{bg(lx, lw_, "pine-teal", left_bleed=True)}{bg(ex, ew, "canvas")}'
              f'{bg(rx, rw, "mint-tint", right_bleed=True)}{left}{centre}{right}</section>')
    return [outside, inside]


def write(out_dir, stem, pages, pw, ph, bleed, draft):
    rel = os.path.relpath(HTML_DIR, out_dir)
    mark = '<div class="draft"><span>DRAFT - NOT FOR PRINT</span></div>' if draft else ""
    body = "\n".join(p.replace("</section>", mark + "</section>") for p in pages)
    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{stem}</title>'
           f'<style>{css(rel.replace(chr(92), "/"), pw, ph, bleed)}</style></head><body>{body}</body></html>')
    html_path = out_dir / f"{stem}.html"
    html_path.write_text(doc, encoding="utf-8")
    pdf = out_dir / f"{stem}.pdf"
    subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=10000",
                    f"--print-to-pdf={pdf}", html_path.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", pdf)


def flatten(d, prefix=""):
    out = {}
    for k, val in d.items():
        if k.startswith("_"):
            continue
        key = f"{prefix}{k}"
        if isinstance(val, dict):
            out.update(flatten(val, key + "."))
        elif isinstance(val, (str, int, float)):
            out[key] = str(val)
    return out


def short_url(url):
    return re.sub(r"^https?://(www\.)?", "", url or "").rstrip("/")


def with_utm(url, source, campaign):
    if not url or "linkedin.com" in url:
        return url
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source={source}&utm_medium=print&utm_campaign={campaign}"


def person_ctx(slug, people, prefix):
    if slug not in people:
        sys.exit(f"person '{slug}' not found in brand/data/people.json")
    p = dict(people[slug])
    p["slug"] = slug
    p["name"] = p.get("display_name") or " ".join(x for x in (p.get("first_name", ""), p.get("last_name", "")) if x)
    p["qr_target"] = p.get("booking_url") or p.get("linkedin", "")
    return {f"{prefix}.{k}": str(v) for k, v in p.items() if not isinstance(v, (dict, list))}


def build_context(kit_path, kit):
    data = REPO / "brand" / "data"
    people = json.loads((data / "people.json").read_text(encoding="utf-8"))["people"]
    company = json.loads((data / "company.json").read_text(encoding="utf-8"))
    event = json.loads((kit_path.parent / kit.get("event", "event.json")).read_text(encoding="utf-8"))
    ctx = flatten(event, "event.")
    ctx["event.place"] = ", ".join(x for x in (event.get("venue", ""), event.get("city", "")) if x)
    ctx.update(flatten({k: v for k, v in company.items() if k != "products"}, "company."))
    niha = company.get("products", {}).get("niha", {})
    ctx.update(flatten({k: v for k, v in niha.items() if k != "lead"}, "niha."))
    if niha.get("lead"):
        ctx.update(person_ctx(niha["lead"], people, "niha.lead"))
    if event.get("primary_contact"):
        ctx.update(person_ctx(event["primary_contact"], people, "contact"))
    if event.get("secondary_contact"):
        ctx.update(person_ctx(event["secondary_contact"], people, "contact2"))
    for i, slug in enumerate(event.get("attendees", [])):
        ctx.update(person_ctx(slug, people, f"team.{i}"))
    ctx["team.count"] = str(len(event.get("attendees", [])))
    return ctx, event, people


def part_ctx(ctx, piece, campaign, person=None):
    c = dict(ctx)
    if person:
        c.update(person)
    c["niha.qr"] = with_utm(c.get("niha.url", ""), piece, campaign)
    for who in ("contact", "contact2", "person"):
        if f"{who}.qr_target" in c:
            c[f"{who}.qr"] = with_utm(c[f"{who}.qr_target"], piece, campaign)
            c[f"{who}.qr_label"] = short_url(c[f"{who}.qr_target"])
    return c


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    kit = json.loads(src.read_text(encoding="utf-8"))
    ctx, event, people = build_context(src, kit)
    campaign = event.get("campaign", "")
    sizes = {"booklet": (105, 148), "card": (88.9, 50.8), "onepager": (210, 297), "brochure": (297, 210)}
    builders = {"booklet": booklet_pages, "card": card_pages, "onepager": onepager_pages, "brochure": brochure_pages}
    jobs = []
    for key in [k for k in ("booklet", "card", "onepager", "brochure") if k in kit]:
        if key == "card":  # one card per attendee
            for slug in event.get("attendees", []):
                jobs.append((key, part_ctx(ctx, key, campaign, person_ctx(slug, people, "person"))))
        else:
            jobs.append((key, part_ctx(ctx, key, campaign)))
    for key, v in jobs:
        part = kit[key]
        qr = qr_svg(fill(part.get("qr_url", ""), v))
        left = sorted(set(PH.findall(fill(json.dumps(part), v))))
        draft = bool(left) or qr is None
        who = v.get("person.slug", "") if key == "card" else "all"
        if draft:
            print(f"{key} ({who}): DRAFT, unfilled: {', '.join(left) or 'qr_url'}")
        build = builders[key]
        tw, th = sizes[key]
        name = fill(kit["files"][key], v)
        if draft:
            write(out_dir, f"{name}-draft", build(part, v, qr, BLEED), tw + 2 * BLEED, th + 2 * BLEED, BLEED, True)
        else:
            write(out_dir, f"{name}-print", build(part, v, qr, BLEED), tw + 2 * BLEED, th + 2 * BLEED, BLEED, False)
            write(out_dir, f"{name}-screen", build(part, v, qr, 0), tw, th, 0, False)


if __name__ == "__main__":
    main()
