"""Extract vector artwork unchanged from the single-page VIG PDF into SVG.
Usage: python3 -I vig_extract.py <pdf> <jobs.json> <outdir>
Each job: {name, frame, rect:[x0,y0,x1,y1] frame-local, colors:[hex,...] (keep only these fills),
           mode:'inside'|'intersect', bg: optional hex for a background rect (presentation only)}"""
import sys, json, os, pymupdf
pdf, jobs_path, out = sys.argv[1:4]
doc = pymupdf.open(pdf); page = doc[0]
drawings = page.get_drawings()
def hx(c):
    if c is None: return None
    return '#%02X%02X%02X' % tuple(round(v*255) for v in c[:3])
def path_d(d, ox, oy):
    parts = []; cur = None
    for it in d['items']:
        op = it[0]
        if op == 'l':
            p1, p2 = it[1], it[2]
            if cur is None or abs(cur.x-p1.x) > 1e-3 or abs(cur.y-p1.y) > 1e-3:
                parts.append(f"M{p1.x-ox:.2f} {p1.y-oy:.2f}")
            parts.append(f"L{p2.x-ox:.2f} {p2.y-oy:.2f}"); cur = p2
        elif op == 'c':
            p1, c1, c2, p2 = it[1:5]
            if cur is None or abs(cur.x-p1.x) > 1e-3 or abs(cur.y-p1.y) > 1e-3:
                parts.append(f"M{p1.x-ox:.2f} {p1.y-oy:.2f}")
            parts.append(f"C{c1.x-ox:.2f} {c1.y-oy:.2f} {c2.x-ox:.2f} {c2.y-oy:.2f} {p2.x-ox:.2f} {p2.y-oy:.2f}"); cur = p2
        elif op == 're':
            r = it[1]
            parts.append(f"M{r.x0-ox:.2f} {r.y0-oy:.2f}H{r.x1-ox:.2f}V{r.y1-oy:.2f}H{r.x0-ox:.2f}Z"); cur = None
        elif op == 'qu':
            q = it[1]
            pts = [q.ul, q.ur, q.lr, q.ll]
            parts.append("M" + " L".join(f"{p.x-ox:.2f} {p.y-oy:.2f}" for p in pts) + "Z"); cur = None
    if d.get('closePath'): parts.append('Z')
    return ''.join(parts)
os.makedirs(out, exist_ok=True)
report = []
for job in json.load(open(jobs_path)):
    f = job['frame']; x0, y0, x1, y1 = job['rect']
    ox, oy = x0, y0 + f*1080
    R = pymupdf.Rect(x0, oy, x1, y1 + f*1080)
    keep = [c.upper() for c in job['colors']]
    els = []
    for d in drawings:
        if d['type'] != 'f': continue
        col = hx(d.get('fill'))
        if col not in keep: continue
        r = d['rect']
        ok = R.contains(r) if job.get('mode', 'inside') == 'inside' else R.intersects(r)
        if not ok: continue
        if r.width >= 0.97*R.width and r.height >= 0.97*R.height and not job['name'].startswith('logos/'): continue
        if r.width >= 1919 and r.height >= 1079: continue
        its = d['items']
        if len(its) <= 4 and all(it[0] in ('l','re','qu') for it in its) and r.width > 10 and r.height > 10:
            continue  # axis-aligned mask/clip rectangle, not artwork
        rule = ' fill-rule="evenodd"' if d.get('even_odd') else ''
        els.append((d, col, rule))
    if job.get('tight') and els:
        U = pymupdf.Rect(els[0][0]['rect'])
        for d,_,_ in els: U |= d['rect']
        ox, oy, x1, y1 = U.x0, U.y0, U.x1, U.y1 - f*1080
        x0 = ox; y0 = U.y0 - f*1080
    els = [f'<path fill="{col}"{rule} d="{path_d(d, ox, oy)}"/>' for d,col,rule in els]
    w, h = round(x1-x0, 2), round(y1-y0, 2)
    bg = f'<rect width="{w}" height="{h}" fill="{job["bg"]}"/>' if job.get('bg') else ''
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">'
           f'<!-- {job["name"]}: extracted unchanged from tac VIG New.pdf (VIG page frame {f}), not a designer master. -->'
           + bg + ''.join(els) + '</svg>')
    open(os.path.join(out, job['name'] + '.svg'), 'w').write(svg)
    report.append((job['name'], len(els)))
for n, c in report: print(f"{c:4d} shapes  {n}")
