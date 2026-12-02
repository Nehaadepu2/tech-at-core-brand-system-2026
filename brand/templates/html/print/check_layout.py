#!/usr/bin/env python3
"""Precision check for print PDFs (design-rules.md MUST 0 and section 7).

Usage:
  python3 brand/templates/html/print/check_layout.py <pdf> [<pdf> ...]

Needs: pip install pymupdf
Assumes 3 mm bleed on every page. Reports, per page:
  SAFE      text closer than 5 mm to the trim (cutting-safe zone)
  MARGIN    A4: text inside the 12 mm page margin
  NEARMISS  left edges or tops that almost align (0.15 to 1.2 mm apart): align them or separate them clearly
  REPEAT    recurring elements (eyebrow, title, folio) at different positions on comparable pages
  RIBBON    text overlapping Core Flow pattern lines (DISABLED for the 2026-12 monoline patterns until
            task T8.2 rebuilds it: Forest Green is both a pattern and a text colour, so colour sampling
            cannot tell them apart. Check text/pattern clearance by eye at 300% zoom.)
  OVERLAP   text overlapping other text
  SMALL     text below 6.5 pt
  ORPHAN    a paragraph whose last line is a single short word
Exit code 1 if anything is found.
"""
import sys
from collections import defaultdict

import pymupdf as fitz

PT = 72 / 25.4  # points per mm
BLEED = 3
PATTERN_FILLS = set()  # 2026-12: RIBBON check disabled (see docstring); 2026-11 ribbon colours removed


def mm(v):
    return v / PT


def safe_margin(w_mm, h_mm):
    """Cutting-safe zone (design-tokens.md 5.3): 5 mm from trim for everything that matters, all formats."""
    return 5


def hexcol(c):
    return "#%02X%02X%02X" % tuple(int(round(x * 255)) for x in c) if c else None


def lines_of(page):
    out = []
    d = page.get_text("dict")
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for ln in b["lines"]:
            spans = [s for s in ln["spans"] if s["text"].strip()]
            if not spans:
                continue
            text = "".join(s["text"] for s in spans).strip()
            size = max(s["size"] for s in spans)
            x0 = min(s["bbox"][0] for s in spans)
            y0 = min(s["bbox"][1] for s in spans)
            x1 = max(s["bbox"][2] for s in spans)
            y1 = max(s["bbox"][3] for s in spans)
            font = spans[0]["font"]
            out.append({"text": text, "size": size, "font": font, "bbox": fitz.Rect(x0, y0, x1, y1), "block": id(b)})
    return out


def ribbon_rects(page):
    rects = []
    for d in page.get_drawings():
        f = hexcol(d.get("fill"))
        if f in PATTERN_FILLS and d["rect"].width * d["rect"].height > 400:  # large shapes only (ribbons, not chips)
            rects.append(d["rect"])
    return rects


def check(pdf):
    doc = fitz.open(pdf)
    issues = []
    repeats = defaultdict(list)
    for pno, page in enumerate(doc, start=1):
        W, H = mm(page.rect.width), mm(page.rect.height)
        safe = safe_margin(W, H)
        trim = fitz.Rect(BLEED * PT, BLEED * PT, page.rect.width - BLEED * PT, page.rect.height - BLEED * PT)
        ls = lines_of(page)
        for ln in ls:
            r = ln["bbox"]
            gaps = {"left": mm(r.x0 - trim.x0), "right": mm(trim.x1 - r.x1), "top": mm(r.y0 - trim.y0), "bottom": mm(trim.y1 - r.y1)}
            for side, g in gaps.items():
                if g < safe - 0.05:
                    issues.append((pno, "SAFE", f'"{ln["text"][:40]}" {g:.1f} mm from {side} trim (safe {safe} mm)'))
            if W - 2 * BLEED > 150 and (gaps["left"] < 11.95 or gaps["right"] < 11.95) and gaps["left"] >= safe and gaps["right"] >= safe:
                issues.append((pno, "MARGIN", f'"{ln["text"][:40]}" inside the 12 mm A4 page margin'))
            if ln["size"] < 6.45:
                issues.append((pno, "SMALL", f'"{ln["text"][:40]}" {ln["size"]:.1f} pt'))
        # near-miss alignment: left edges (all text), tops (same role: same font and size, different blocks)
        # left edges: skip centred numerals (<= 2 chars) and lines of the same paragraph (glyph side bearings)
        cand = [ln for ln in ls if len(ln["text"]) > 2]
        for i, a in enumerate(cand):
            for b in cand[i + 1:]:
                if a["block"] == b["block"]:
                    continue
                d = abs(mm(a["bbox"].x0) - mm(b["bbox"].x0))
                if 0.25 <= d <= 1.2:
                    issues.append((pno, "NEARMISS", f'left edges differ {d:.2f} mm ("{a["text"][:22]}" / "{b["text"][:22]}")'))
        for i, a in enumerate(ls):
            for b in ls[i + 1:]:
                if a["block"] == b["block"] or a["font"] != b["font"] or abs(a["size"] - b["size"]) > 0.1:
                    continue
                d = abs(mm(a["bbox"].y0) - mm(b["bbox"].y0))
                if 0.15 <= d <= 1.2 and abs(mm(a["bbox"].x0) - mm(b["bbox"].x0)) > 5:
                    issues.append((pno, "NEARMISS", f'row tops differ {d:.2f} mm ("{a["text"][:22]}" / "{b["text"][:22]}")'))
        # text on ribbons
        rr = ribbon_rects(page)
        for ln in ls:
            for r in rr:
                inter = ln["bbox"] & r
                if not inter.is_empty and inter.width * inter.height > 4:
                    # only flag if the line actually sits on painted ribbon area (bounding boxes of curved ribbons are loose)
                    pix = page.get_pixmap(clip=ln["bbox"], matrix=fitz.Matrix(2, 2))
                    cols = set()
                    for y in range(0, pix.height, 2):
                        for x in range(0, pix.width, 2):
                            cols.add("#%02X%02X%02X" % pix.pixel(x, y)[:3])
                    if cols & PATTERN_FILLS:
                        issues.append((pno, "RIBBON", f'"{ln["text"][:40]}" overlaps pattern'))
                    break
        # text on text
        for i, a in enumerate(ls):
            for b in ls[i + 1:]:
                if a["block"] == b["block"]:
                    continue
                if a["font"] == b["font"] and abs(a["size"] - b["size"]) < 0.1 and abs(a["bbox"].x0 - b["bbox"].x0) < 2 * PT:
                    continue  # consecutive lines of one paragraph split into blocks
                inter = a["bbox"] & b["bbox"]
                if not inter.is_empty and inter.width > 0.5 * PT and inter.height > 0.5 * PT:
                    issues.append((pno, "OVERLAP", f'"{a["text"][:24]}" and "{b["text"][:24]}"'))
        # orphans: last line of a multi-line block with a single short word
        blocks = defaultdict(list)
        for ln in ls:
            blocks[ln["block"]].append(ln)
        for bl in blocks.values():
            if len(bl) >= 2:
                last = bl[-1]["text"]
                same_row = bl[-1]["bbox"].y0 <= bl[-2]["bbox"].y0 + 1
                if (len(last.split()) == 1 and 2 < len(last) <= 9 and bl[-2]["size"] == bl[-1]["size"]
                        and bl[-1]["size"] < 20 and not same_row):
                    issues.append((pno, "ORPHAN", f'"{last}" alone on the last line'))
        # recurring elements: first line (eyebrow) and folio positions
        if ls:
            top = min(ls, key=lambda l: l["bbox"].y0)
            if top["size"] < 8:
                repeats["eyebrow top"].append((pno, round(mm(top["bbox"].y0), 2)))
            bottom = max(ls, key=lambda l: l["bbox"].y1)
            if bottom["size"] < 8.5 and mm(trim.y1 - bottom["bbox"].y1) < 12:
                repeats["folio bottom"].append((pno, round(mm(bottom["bbox"].y1), 2)))
    for key, vals in repeats.items():
        common = max(set(v for _, v in vals), key=[v for _, v in vals].count) if vals else None
        for pno, v in vals:
            if common is not None and 0.1 < abs(v - common) <= 3:
                issues.append((pno, "REPEAT", f"{key} at {v:.2f} mm, most pages at {common:.2f} mm"))
    return issues


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total = 0
    for pdf in sys.argv[1:]:
        issues = check(pdf)
        total += len(issues)
        print(f"== {pdf.split('/')[-1]}: {len(issues)} issue(s)")
        for pno, kind, msg in sorted(issues):
            print(f"   p{pno:<3} {kind:<9} {msg}")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
