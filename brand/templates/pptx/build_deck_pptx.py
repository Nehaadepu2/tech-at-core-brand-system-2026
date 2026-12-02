#!/usr/bin/env python3
"""Build a PowerPoint deck from a deck content file (JSON) using slide templates S-xx.

Usage:
  python3 brand/templates/pptx/build_deck_pptx.py <content.json> <out-dir>

Requires: python-pptx (pip install python-pptx).
Same content file and same templates as brand/templates/html/deck/render_deck.py,
so both outputs can be compared (D-02 pilot). Geometry is specified in px on the
1920 x 1080 slide canvas (layout-patterns.md section 2) and converted:
1 px = 6350 EMU on a 13.333 x 7.5 in slide, and 1 px of type = 0.5 pt.

The deck's theme is set to brand colours and fonts, so later edits in PowerPoint
pick brand values from the theme. Viewers need Geist and Manrope installed
(brand/typography/files/static) or PowerPoint substitutes a fallback.
"""
import json
import re
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Emu, Pt

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
TOKENS_CSS = REPO / "brand" / "templates" / "html" / "tokens.css"


def load_colours():
    css = TOKENS_CSS.read_text(encoding="utf-8")
    return {n: h.lstrip("#").upper() for n, h in re.findall(r"--tac-([a-z0-9-]+):\s*(#[0-9A-Fa-f]{6})", css)}


C = load_colours()


def rgb(name):
    return RGBColor.from_string(C[name])


def px(v):
    return Emu(int(round(v * 6350)))


def font_name(family, weight):
    if family == "display":
        return {800: "Geist ExtraBold", 700: "Geist", 600: "Geist SemiBold", 500: "Geist Medium"}.get(weight, "Geist")
    return {700: "Manrope", 600: "Manrope SemiBold", 500: "Manrope Medium"}.get(weight, "Manrope")


# ---------- primitives ----------

def text(slide, x, y, w, h, s, size, colour, family="body", weight=400, upper=False, spacing=None,
         line=1.2, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    r = p.add_run()
    r.text = s.upper() if upper else s
    f = r.font
    f.size = Pt(size * 0.5)
    f.name = font_name(family, weight)
    f.bold = weight == 700
    f.color.rgb = rgb(colour)
    if spacing:  # letter spacing in hundredths of a point
        r._r.get_or_add_rPr().set("spc", str(int(size * 0.5 * spacing * 100)))
    return tb


def two_tone_text(slide, x, y, w, h, s, size, colour, accent, weight=800, line=0.92):
    """Display title where *word* is set in the accent colour (brand-design-system.md 10.1 rule 4)."""
    import re
    tb = text(slide, x, y, w, h, "", size, colour, "display", weight, True, -0.02, line=line)
    p = tb.text_frame.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for i, part in enumerate(re.split(r"\*", s)):
        if not part:
            continue
        r = p.add_run(); r.text = part.upper()
        r.font.size = Pt(size * 0.5); r.font.name = font_name("display", weight)
        r.font.color.rgb = rgb(accent if i % 2 else colour)
    return tb


LOGO_WHITE = REPO / "brand/logos/interim/png/tac-logo-horizontal-white-1200w.png"
LOGO_TAGLINE_WHITE = REPO / "brand/logos/interim/png/tac-logo-horizontal-tagline-white-1200w.png"


def box(slide, x, y, w, h, fill=None, line=None, radius=0, dash=False, shape=None):
    shp = slide.shapes.add_shape(shape or (MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE),
                                 px(x), px(y), px(w), px(h))
    if radius and shp.adjustments:
        shp.adjustments[0] = min(0.5, radius / min(w, h))
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(1)
        if dash:
            shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    shp.text_frame.text = ""
    return shp


def label_in(shp, s, size, colour, family="display", weight=600, upper=False):
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = s.upper() if upper else s
    r.font.size = Pt(size * 0.5)
    r.font.name = font_name(family, weight)
    r.font.bold = weight == 700
    r.font.color.rgb = rgb(colour)


def arrow(slide, x1, y1, x2, y2, colour="charcoal"):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x1), px(y1), px(x2), px(y2))
    c.line.color.rgb = rgb(colour)
    c.line.width = Pt(1)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, "{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd")
    tail.set("type", "triangle")
    return c


def line(slide, x1, y1, x2, y2, colour="charcoal"):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, px(x1), px(y1), px(x2), px(y2))
    c.line.color.rgb = rgb(colour)
    c.line.width = Pt(1)


def background(slide, colour):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(colour)


def frame(slide, meta, n, eyebrow=None, dark=False):
    if eyebrow:
        text(slide, 64, 64, 900, 24, eyebrow, 16, "soft-mint" if dark else "charcoal", "display", 600, True, 0.04)
    if meta.get("watermark"):
        text(slide, 1056, 64, 800, 24, meta["watermark"], 16, "soft-mint" if dark else "graphite-grey", "display", 600, True,
             0.04, align=PP_ALIGN.RIGHT)
    col = "soft-mint" if dark else "charcoal"
    text(slide, 64, 988, 1200, 28, meta["footer"], 20, col)
    text(slide, 1656, 986, 200, 30, str(n), 24, col, align=PP_ALIGN.RIGHT)


def notes(slide, s):
    slide.notes_slide.notes_text_frame.text = f"Source: {s.get('source', '')}"


# ---------- templates ----------

def s01(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "charcoal")
    sl.shapes.add_picture(str(LOGO_WHITE), px(64), px(64), px(300))
    two_tone_text(sl, 64, 220, 1120, 600, s["title"], 160, "soft-mint", "forest-green")
    text(sl, 64, 820, 1100, 40, s.get("subtitle", ""), 24, "pure-white")
    # Core Flow Hero is not placed in PowerPoint (SVG artwork); add it from brand/patterns/ by hand if needed.
    frame(sl, meta, n, dark=True); notes(sl, s)


def s05(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "pure-white")
    text(sl, 64, 360, 1560, 300, s["statement"], 72, "charcoal", "display", 800, line=1.05)
    frame(sl, meta, n, s["eyebrow"]); notes(sl, s)


def s04(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "pure-white")
    text(sl, 64, 145, 820, 160, s["title"], 54, "charcoal", "display", 700, line=1.1)
    text(sl, 64, 330, 820, 300, s["body"], 24, "charcoal", line=1.4)
    box(sl, 976, 145, 880, 780, fill="soft-mint", radius=24)
    d = s.get("diagram", {})
    if d.get("type") == "DG-7":
        cx = 976 + 440
        for i, (label, y) in enumerate([(d["stages"][0], 200), (d["stages"][1], 330)]):
            nb = box(sl, cx - 130, y, 260, 64, fill="pure-white", line="graphite-grey", radius=16)
            label_in(nb, label, 24, "charcoal")
        arrow(sl, cx, 264, cx, 326); arrow(sl, cx, 394, cx, 456)
        band = box(sl, 1016, 460, 800, 190, fill="pure-white", radius=16)
        text(sl, 1016, 478, 800, 24, "Gates that stall", 16, "charcoal", "display", 600, True, 0.04, align=PP_ALIGN.CENTER)
        gw, gap = 176, 12
        x0 = 1016 + (800 - (4 * gw + 3 * gap)) / 2
        for i, g in enumerate(d["gates"]):
            gb = box(sl, x0 + i * (gw + gap), 530, gw, 64, fill="charcoal", radius=16)
            label_in(gb, g, 20, "pure-white")
        arrow(sl, cx, 650, cx, 712)
        pb = box(sl, cx - 130, 716, 260, 64, fill="pine-green", radius=16); label_in(pb, d["stages"][2], 24, "pure-white")
    frame(sl, meta, n, s["eyebrow"]); notes(sl, s)


def s07(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "pure-white")
    text(sl, 64, 145, 1400, 80, s["title"], 54, "charcoal", "display", 700)
    fills = ["pure-white", "pure-white", "pure-white"]
    w = (1792 - 2 * 32) / 3
    for i, c in enumerate(s["cards"]):
        x = 64 + i * (w + 32)
        box(sl, x, 400, w, 480, fill="soft-mint", radius=24)
        box(sl, x + 40, 440, 64, 64, fill=fills[i % 3], shape=MSO_SHAPE.OVAL)
        icon = HERE / "icons" / f"{c['icon']}.png"
        if icon.exists():
            sl.shapes.add_picture(str(icon), px(x + 56), px(456), px(32), px(32))
        text(sl, x + 40, 536, w - 80, 80, c["title"], 28, "charcoal", "display", 700)
        text(sl, x + 40, 590, w - 80, 240, c["body"], 20, "charcoal", line=1.4)
    frame(sl, meta, n, s["eyebrow"]); notes(sl, s)


def s08(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "pure-white")
    text(sl, 64, 145, 960, 160, s["title"], 54, "charcoal", "display", 700, line=1.1)
    y = 330
    for x in s["sections"]:
        text(sl, 64, y, 960, 40, x["title"], 28, "charcoal", "display", 700)
        text(sl, 64, y + 44, 960, 60, x["body"], 20, "charcoal")
        y += 132
    ph = box(sl, 1120, 145, 736, 410, fill="soft-mint", line="graphite-grey", radius=16, dash=True)
    label_in(ph, "Real image or DG-2 diagram from the case study", 16, "graphite-grey", upper=True)
    box(sl, 1120, 588, 736, 300, fill="soft-mint", radius=24)
    st = s["stat"]
    text(sl, 1152, 620, 680, 110, st["value"], 96, "forest-green", "display", 700, line=1.0)
    text(sl, 1152, 744, 680, 60, st["label"], 20, "charcoal")
    text(sl, 1152, 820, 680, 24, st["source"], 16, "graphite-grey", "display", 600, True, 0.04)
    frame(sl, meta, n, s["eyebrow"]); notes(sl, s)


def s09(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "pure-white")
    text(sl, 64, 145, 1400, 80, s["title"], 54, "charcoal", "display", 700)
    line(sl, 88, 444, 1832, 444)
    w = 1792 / len(s["steps"])
    for i, x in enumerate(s["steps"]):
        x0 = 64 + i * w
        c = box(sl, x0, 420, 48, 48, fill="forest-green", shape=MSO_SHAPE.OVAL); label_in(c, str(i + 1), 22, "pure-white", weight=700)
        text(sl, x0, 500, w - 48, 24, x["label"], 16, "graphite-grey", "display", 600, True, 0.04)
        text(sl, x0, 532, w - 48, 40, x["title"], 28, "charcoal", "display", 700)
        text(sl, x0, 580, w - 48, 120, x["body"], 20, "charcoal", line=1.4)
    frame(sl, meta, n, s["eyebrow"]); notes(sl, s)


def s12(prs, s, meta, n):
    sl = prs.slides.add_slide(prs.slide_layouts[6]); background(sl, "forest-green")
    sl.shapes.add_picture(str(LOGO_TAGLINE_WHITE), px(64), px(300), px(640))
    text(sl, 64, 600, 1000, 50, s["contact_name"], 36, "pure-white", "display", 700)
    text(sl, 64, 660, 1000, 40, s["contact_line"], 24, "soft-mint", "display", 700)
    q = box(sl, 1100, 300, 260, 260, fill="pure-white", radius=16); label_in(q, "QR", 16, "pine-green", upper=True)
    text(sl, 1100, 580, 260, 30, s["qr_label"], 24, "pure-white", "display", 700, align=PP_ALIGN.CENTER)
    frame(sl, meta, n, dark=True); notes(sl, s)


TEMPLATES = {"S-01": s01, "S-04": s04, "S-05": s05, "S-07": s07, "S-08": s08, "S-09": s09, "S-12": s12}


# ---------- theme ----------

def set_theme(prs):
    """Brand colours and fonts in the PowerPoint theme (colour picker and theme fonts)."""
    theme_part = prs.slide_master.part.part_related_by(RT.THEME)
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    root = etree.fromstring(theme_part.blob)
    scheme = {"dk1": "charcoal", "lt1": "pure-white", "dk2": "pine-green", "lt2": "soft-mint", "accent1": "forest-green",
              "accent2": "pine-green", "accent3": "mint-green", "accent4": "graphite-grey", "accent5": "warm-off-white",
              "accent6": "charcoal", "hlink": "pine-green", "folHlink": "graphite-grey"}
    clr = root.find(".//a:clrScheme", ns)
    clr.set("name", "tac 2026-12")
    for slot, token in scheme.items():
        el = clr.find(f"a:{slot}", ns)
        for child in list(el):
            el.remove(child)
        etree.SubElement(el, f"{{{ns['a']}}}srgbClr").set("val", C[token])
    fonts = root.find(".//a:fontScheme", ns)
    fonts.set("name", "tac 2026-12")
    fonts.find("a:majorFont/a:latin", ns).set("typeface", "Geist")
    fonts.find("a:minorFont/a:latin", ns).set("typeface", "Manrope")
    theme_part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    content = json.loads(src.read_text(encoding="utf-8"))
    prs = Presentation()
    prs.slide_width, prs.slide_height = px(1920), px(1080)
    set_theme(prs)
    for i, s in enumerate(content["slides"], start=1):
        fn = TEMPLATES.get(s["template"])
        if not fn:
            sys.exit(f"template {s['template']} not implemented in build_deck_pptx.py")
        fn(prs, s, content["meta"], i)
    out = out_dir / f"{src.stem}.pptx"
    prs.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
