#!/usr/bin/env python3
"""Builds the verification report: content.py + figure_data.json -> report.html -> PDF (headless Chrome).
Run from the project root:  scripts/pyrun.sh reports/osdr_record_report/build_report.py
"""
import json, os, re, subprocess, sys, html
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content as C  # noqa: E402

FD = json.load(open(os.path.join(HERE, "figure_data.json")))
PDF = os.path.join(ROOT, "reports", "OSDR record and data-quality findings - verification report.pdf")
CFG = json.load(open(os.path.join(HERE, "report_config.json")))  # point of contact and public repository

BLUE, ORANGE, INK, MUTED, RULE = "#257de0", "#f47230", "#191919", "#666666", "#d9dde3"


# ----------------------------------------------------------------------------- figures (inline SVG)
def fnum(v):
    return f"{int(round(v)):,}"


def fig217():
    d = FD["osd217"]
    cols = d["columns"]
    order = [c for g in ("root_GC", "root_FLT", "leaf_GC", "leaf_FLT") for c in cols if g in c]
    W, H, L, R, T, B = 660, 250, 66, 14, 30, 60
    pw, ph = W - L - R, H - T - B
    y = lambda v: T + ph - (np.log10(max(v, 1)) / 6.0) * ph
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Leaf and root gene counts in the twelve libraries of OSD-217">']
    for e in range(0, 7):
        yy = T + ph - e / 6 * ph
        o.append(f'<line x1="{L}" x2="{W-R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{RULE}" stroke-width="1"/>')
        o.append(f'<text x="{L-8}" y="{yy+3.5:.1f}" text-anchor="end" class="ax">{("1" if e == 0 else f"{10**e:,}")}</text>')
    o.append(f'<text x="14" y="{T+ph/2:.0f}" transform="rotate(-90 14 {T+ph/2:.0f})" text-anchor="middle" class="ax">raw read count (log scale)</text>')
    gw = pw / 4
    labels = [("root, Ground Control", "is root"), ("root, Space Flight", "is LEAF"), ("leaf, Ground Control", "is ROOT"), ("leaf, Space Flight", "is leaf")]
    for gi, (lab, verdict) in enumerate(labels):
        x0 = L + gi * gw
        if gi in (1, 2):
            o.append(f'<rect x="{x0+3:.1f}" y="{T}" width="{gw-6:.1f}" height="{ph}" fill="#fff4ec"/>')
        if gi:
            o.append(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{T}" y2="{T+ph+44}" stroke="{RULE}"/>')
        o.append(f'<text x="{x0+gw/2:.1f}" y="{T+ph+18}" text-anchor="middle" class="ax">NASA label:</text>')
        o.append(f'<text x="{x0+gw/2:.1f}" y="{T+ph+31}" text-anchor="middle" class="lab">{lab}</text>')
        o.append(f'<text x="{x0+gw/2:.1f}" y="{T+ph+46}" text-anchor="middle" class="{"bad" if gi in (1, 2) else "ax"}">by the data: {verdict}</text>')
    for i, c in enumerate(order):
        gi, k = divmod(i, 3)
        x = L + gi * gw + gw * (0.28 + 0.22 * k)
        a = d["RBCS1A_AT1G67090"][cols.index(c)]; b = d["PRP3_AT3G62680"][cols.index(c)]
        o.append(f'<circle cx="{x-5.5:.1f}" cy="{y(a):.1f}" r="5" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>')
        o.append(f'<rect x="{x+1:.1f}" y="{y(b)-4.5:.1f}" width="9" height="9" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
    o.append(f'<circle cx="{L+6}" cy="14" r="5" fill="{BLUE}"/><text x="{L+16}" y="18" class="lab">Rubisco small subunit (a leaf gene)</text>')
    o.append(f'<rect x="{L+250}" y="9.5" width="9" height="9" fill="{ORANGE}"/><text x="{L+265}" y="18" class="lab">Root-hair protein PRP3 (a root gene)</text>')
    o.append("</svg>")
    return "".join(o), ("Figure 1. OSD-217: one leaf gene and one root gene in each of the twelve libraries, from NASA's raw count table. "
                        "The two shaded groups carry the wrong organ label. Each point is one library.")


def fig152():
    d = FD["osd152"]
    xs, ys, sx = np.array(d["XIST"]), np.array(d["RPS4Y1"]), d["recorded_sex"]
    W, H, L, R, T, B = 660, 262, 66, 190, 14, 40
    pw, ph = W - L - R, H - T - B
    lo, hi = 1.0, 14.0
    X = lambda v: L + (v - lo) / (hi - lo) * pw
    Y = lambda v: T + ph - (v - lo) / (hi - lo) * ph
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="XIST against RPS4Y1 for the 50 arrays of OSD-152">']
    for v in range(2, 15, 2):
        o.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}"/><text x="{L-8}" y="{Y(v)+3.5:.1f}" text-anchor="end" class="ax">{v}</text>')
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T}" y2="{T+ph}" stroke="{RULE}"/><text x="{X(v):.1f}" y="{T+ph+14}" text-anchor="middle" class="ax">{v}</text>')
    o.append(f'<text x="{L+pw/2:.0f}" y="{H-8}" text-anchor="middle" class="ax">XIST, expressed only in female cells (log2)</text>')
    o.append(f'<text x="14" y="{T+ph/2:.0f}" transform="rotate(-90 14 {T+ph/2:.0f})" text-anchor="middle" class="ax">RPS4Y1, on the Y chromosome (log2)</text>')
    fem = xs > ys
    for x, yv, s in zip(xs, ys, sx):
        if s.lower().startswith("f"):
            o.append(f'<circle cx="{X(x):.1f}" cy="{Y(yv):.1f}" r="4.6" fill="{BLUE}" stroke="#fff" stroke-width="1.2"/>')
        else:
            o.append(f'<rect x="{X(x)-4.2:.1f}" y="{Y(yv)-4.2:.1f}" width="8.4" height="8.4" fill="{ORANGE}" stroke="#fff" stroke-width="1.2"/>')
    nf_f = sum(1 for f, s in zip(fem, sx) if f and s.lower().startswith("f")); nf_m = sum(1 for f, s in zip(fem, sx) if f and not s.lower().startswith("f"))
    nm_m = sum(1 for f, s in zip(fem, sx) if not f and not s.lower().startswith("f")); nm_f = sum(1 for f, s in zip(fem, sx) if not f and s.lower().startswith("f"))
    lx = L + pw + 16
    o.append(f'<text x="{lx}" y="{T+12}" class="lab">Recorded sex</text>')
    o.append(f'<circle cx="{lx+5}" cy="{T+28}" r="4.6" fill="{BLUE}"/><text x="{lx+16}" y="{T+32}" class="ax">Female (25 arrays)</text>')
    o.append(f'<rect x="{lx+0.8}" y="{T+41.8}" width="8.4" height="8.4" fill="{ORANGE}"/><text x="{lx+16}" y="{T+50}" class="ax">Male (25 arrays)</text>')
    o.append(f'<text x="{lx}" y="{T+84}" class="lab">Male by the genes</text><text x="{lx}" y="{T+98}" class="ax">(upper left): 25 arrays,</text><text x="{lx}" y="{T+111}" class="bad">{nm_f} recorded Female</text>')
    o.append(f'<text x="{lx}" y="{T+146}" class="lab">Female by the genes</text><text x="{lx}" y="{T+160}" class="ax">(lower right): 25 arrays,</text><text x="{lx}" y="{T+173}" class="bad">{nf_m} recorded Male</text>')
    o.append(f'<text x="{lx}" y="{T+208}" class="ax">Agree with the record: {nf_f + nm_m}</text><text x="{lx}" y="{T+221}" class="bad">Contradict it: {nf_m + nm_f} of 50</text>')
    o.append("</svg>")
    return "".join(o), ("Figure 2. OSD-152: the two sex-specific genes on each of the 50 arrays, from NASA's normalised table. The arrays fall into two clear groups. "
                        "If the record were right, each group would hold one marker shape only.")


def fig244():
    import csv
    rows = list(csv.DictReader(open(os.path.join(HERE, "thymus_markers_OSD-244.csv"))))
    rows.sort(key=lambda r: float(r["thymus_ratio"]))
    W, H, L, R, T, B = 660, 200, 66, 14, 14, 38
    pw, ph = W - L - R, H - T - B
    mx = 2.0
    Y = lambda v: T + ph - min(v, mx) / mx * ph
    bw = pw / len(rows)
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Thymus-cell genes in the 57 samples of OSD-244">']
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        o.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE if v != 1 else "#8a8f98"}" {"stroke-dasharray=\"4 3\"" if v == 1 else ""}/>'
                 f'<text x="{L-8}" y="{Y(v)+3.5:.1f}" text-anchor="end" class="ax">{int(v*100)}%</text>')
    o.append(f'<text x="14" y="{T+ph/2:.0f}" transform="rotate(-90 14 {T+ph/2:.0f})" text-anchor="middle" class="ax">thymus-cell genes, % of study median</text>')
    for i, r in enumerate(rows):
        v = float(r["thymus_ratio"]); flag = i < 10
        x = L + i * bw + 1
        o.append(f'<rect x="{x:.1f}" y="{Y(v):.1f}" width="{bw-2:.1f}" height="{max(T+ph-Y(v), 1.2):.1f}" rx="1.5" fill="{ORANGE if flag else BLUE}"/>')
    o.append(f'<text x="{L+5*bw:.0f}" y="{T+ph+15}" text-anchor="middle" class="bad">the ten samples of finding A3</text>')
    o.append(f'<text x="{L+5*bw:.0f}" y="{T+ph+28}" text-anchor="middle" class="ax">5% to 21% of the median</text>')
    o.append(f'<text x="{L+34*bw:.0f}" y="{T+ph+15}" text-anchor="middle" class="ax">the other 47 samples, in rising order (next lowest: 36%)</text>')
    o.append(f'<text x="{W-R-4}" y="{Y(1)-5:.1f}" text-anchor="end" class="ax">study median</text>')
    o.append("</svg>")
    return "".join(o), ("Figure 3. OSD-244: thymus-cell genes in each of the 57 samples as a share of the study median (mean of Rag1, Dntt, Cd3e and Cd4 in counts per million), "
                        "from NASA's raw count table. One bar per sample.")


FIGS = {"fig217": fig217, "fig152": fig152, "fig244": fig244}


# ----------------------------------------------------------------------------- HTML pieces
def tbl(head, rows, cls=""):
    return (f'<table class="t {cls}"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>" +
            "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")


def items(lst):
    o = []
    for it in lst:
        if isinstance(it, tuple) and it[0] == "table":
            o.append(tbl(it[1], it[2]))
        else:
            o.append(f"<p>{it}</p>")
    return "".join(o)


def steps(lst, ordered=True):
    tag = "ol" if ordered and len(lst) > 1 else "ul"
    return f"<{tag}>" + "".join(f"<li>{s}</li>" for s in lst) + f"</{tag}>"


def finding(f):
    full = f["sec"] == "A"
    st = ", ".join(C.osd(n) for n in f["studies"][:6]) + (f" and {len(f['studies'])-6} more" if len(f["studies"]) > 6 else "")
    o = [f'<section class="finding {"full" if full else "compact"}" id="{f["id"]}">', '<div class="head">',
         f'<div class="fh"><span class="fid">{f["id"]}</span><h3>{f["title"]}</h3></div>',
         '<div class="meta">',
         f'<span><b>Studies</b> {st}</span><span><b>Where the error entered</b> {C.ORIGIN[f["origin"]]}</span>']
    if f.get("effect"):
        o.append(f'<span><b>Consequence</b> {f["effect"]}</span>')
    o.append("</div>")
    o.append(f'<div class="blk"><h4>What is wrong</h4><p>{f["what"]}</p></div></div>')
    if f.get("fig"):
        svg, cap = FIGS[f["fig"]]()
        o.append(f'<figure>{svg}<figcaption>{cap}</figcaption></figure>')
    if f.get("evidence"):
        o.append(f'<div class="blk"><h4>Evidence</h4>{items(f["evidence"])}</div>')
    if f.get("how"):
        o.append(f'<div class="blk"><h4>How it was checked</h4><p>{f["how"]}</p></div>')
    if f.get("alt"):
        o.append(f'<div class="blk"><h4>Other explanations considered</h4><p>{f["alt"]}</p></div>')
    o.append(f'<div class="tail"><div class="blk check"><h4>Check it yourself in about five minutes</h4>{steps(f["check"])}</div>')
    o.append(f'<div class="blk fix"><h4>Correction requested</h4>{steps(f["fix"], ordered=False)}</div>')
    o.append(f'<div class="blk conf"><h4>Confidence</h4><p>{f["conf"]}</p></div>')
    if f.get("pending"):
        o.append(f'<div class="blk pend"><h4>Still to be confirmed by others</h4><p>{f["pending"]}</p></div>')
    o.append(f'<div class="blk ev"><h4>Evidence files in the repository, under evidence/</h4><p><code>{f["ev"]}</code></p></div></div>')
    o.append("</section>")
    return "".join(o)


CSS = """
@page { size: A4; margin: 19mm 17mm 20mm 17mm;
  @bottom-left { content: "OSDR record and data-quality findings"; font: 8pt 'IBM Plex Sans', sans-serif; color: #7a7f87; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'IBM Plex Sans', sans-serif; color: #7a7f87; } }
@page :first { margin: 0; @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { font: 9.6pt/1.46 'IBM Plex Sans', 'Helvetica Neue', Arial, sans-serif; color: #191919; }
body { margin: 0; }
a { color: #1757ac; text-decoration: none; }
code { font: 8.3pt 'IBM Plex Mono', monospace; background: #f1f3f6; padding: 0 2.5px; border-radius: 2px; overflow-wrap: anywhere; }
h1, h2, h3, h4 { font-family: 'IBM Plex Sans Condensed', 'IBM Plex Sans', sans-serif; margin: 0; }
p { margin: 0 0 5px; }
.cover { height: 297mm; padding: 34mm 22mm 20mm; background: #0f2a4a; color: #fff; display: flex; flex-direction: column; page-break-after: always; }
.cover .kicker { font: 600 10pt 'IBM Plex Sans Condensed'; letter-spacing: .14em; text-transform: uppercase; color: #9dc8f7; }
.cover h1 { font-size: 31pt; line-height: 1.12; font-weight: 600; margin: 9mm 0 7mm; max-width: 150mm; }
.cover .sub { font-size: 12.5pt; line-height: 1.45; color: #dbe7f5; max-width: 148mm; }
.cover .tiles { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5mm; margin-top: 16mm; }
.cover .tile { border-top: 2px solid #519ced; padding-top: 3mm; }
.cover .tile b { display: block; font: 600 22pt 'IBM Plex Sans Condensed'; }
.cover .tile span { font-size: 8.8pt; color: #c5d6ea; line-height: 1.35; display: block; }
.cover .toc { margin-top: 15mm; font-size: 10pt; color: #dbe7f5; line-height: 1.75; }
.cover .toc .tk { font: 600 8.6pt 'IBM Plex Sans Condensed'; letter-spacing: .14em; text-transform: uppercase; color: #9dc8f7; margin-bottom: 2mm; }
.cover .toc span { display: inline-block; width: 8mm; color: #84b9f3; font-family: 'IBM Plex Mono'; font-size: 9pt; }
.cover .foot { margin-top: auto; font-size: 9.4pt; color: #c5d6ea; line-height: 1.6; border-top: 1px solid #36557c; padding-top: 5mm; }
.cover .foot b { color: #fff; font-weight: 500; }
h2.sec { font-size: 17pt; font-weight: 600; margin: 0 0 3mm; padding-bottom: 2mm; border-bottom: 2px solid #0f2a4a; break-after: avoid; }
h2.sec .n { color: #257de0; margin-right: 3mm; }
.lede { font-size: 10.2pt; color: #3a3f46; margin-bottom: 5mm; max-width: 165mm; }
.pb { break-before: page; }
table.t { border-collapse: collapse; width: 100%; margin: 3px 0 7px; font-size: 8.6pt; line-height: 1.34; }
table.t th { text-align: left; font: 600 8pt 'IBM Plex Sans Condensed'; letter-spacing: .02em; color: #3a3f46; background: #eef1f5; padding: 4px 6px; border-bottom: 1px solid #c9ced6; vertical-align: bottom; }
table.t td { padding: 3.5px 6px; border-bottom: 1px solid #e3e6eb; vertical-align: top; }
table.t tr { break-inside: avoid; }
table.sum td:first-child { white-space: nowrap; font-weight: 600; }
table.sum td:nth-child(2) { white-space: nowrap; }
.finding { margin: 0 0 8mm; }
.finding.full { margin-bottom: 11mm; }
.blk p { orphans: 3; widows: 3; }
.fh { display: flex; gap: 3.5mm; align-items: baseline; border-left: 4px solid #257de0; padding: 1.5mm 0 1.5mm 3.5mm; background: #f3f7fc; break-after: avoid; }
.fid { font: 600 11pt 'IBM Plex Mono'; color: #1757ac; }
.finding h3 { font-size: 12.6pt; font-weight: 600; line-height: 1.24; }
.compact h3 { font-size: 11pt; }
.meta { display: flex; flex-wrap: wrap; gap: 1mm 7mm; font-size: 8.5pt; color: #3a3f46; padding: 1.8mm 0 1.8mm 4.5mm; border-bottom: 1px solid #e3e6eb; margin-bottom: 2.2mm; break-after: avoid; }
.meta b { font: 600 7.6pt 'IBM Plex Sans Condensed'; text-transform: uppercase; letter-spacing: .05em; color: #7a7f87; margin-right: 1.5mm; }
.blk { margin: 0 0 2.6mm; }
.blk h4 { font-size: 8.2pt; font-weight: 600; text-transform: uppercase; letter-spacing: .07em; color: #5b6068; margin-bottom: .8mm; break-after: avoid; }
.blk ol, .blk ul { margin: 0; padding-left: 5.2mm; }
.blk li { margin-bottom: 1.2px; }
.check { background: #f6f8fb; border: 1px solid #dde2e9; border-radius: 3px; padding: 2.2mm 3mm; break-inside: avoid; }
.fix { border-left: 3px solid #0aac23; padding-left: 3mm; break-inside: avoid; }
.conf { break-inside: avoid; }
.pend { background: #fff7e8; border-left: 3px solid #f2a600; padding: 1.6mm 3mm; break-inside: avoid; }
.ev p { font-size: 8.4pt; color: #5b6068; } .ev code { background: none; padding: 0; font-size: 7.9pt; }
.nw { white-space: nowrap; }
.head { break-inside: avoid; }
.ev { break-inside: avoid; break-before: avoid; }
.pend { break-before: avoid; }
table.keep { break-inside: avoid; }
h2.flow { margin-top: 9mm; }
figure { margin: 2mm 0 3.5mm; break-inside: avoid; border: 1px solid #e3e6eb; border-radius: 3px; padding: 2.5mm 3mm 2mm; }
figcaption { font-size: 8.2pt; color: #5b6068; margin-top: 1.2mm; }
svg text.ax { font: 8.4px 'IBM Plex Sans', sans-serif; fill: #666666; }
svg text.lab { font: 600 8.8px 'IBM Plex Sans', sans-serif; fill: #191919; }
svg text.bad { font: 600 8.8px 'IBM Plex Sans', sans-serif; fill: #b3430f; }
.two { columns: 2; column-gap: 8mm; }
.two > div { break-inside: avoid; margin-bottom: 3mm; }
.two b.h { display: block; font: 600 9.6pt 'IBM Plex Sans Condensed'; }
.note { background: #f6f8fb; border-left: 3px solid #8a8f98; padding: 2.2mm 3.2mm; margin: 3mm 0; font-size: 9.2pt; }
ul.plain { margin: 0 0 3mm; padding-left: 5mm; } ul.plain li { margin-bottom: 1.5px; }
table.kv thead { display: none; } table.kv td:first-child { white-space: nowrap; font-weight: 600; width: 34mm; }
.twocol { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; align-items: start; }
h3.sub { font-size: 12pt; font-weight: 600; margin: 5mm 0 1.6mm; break-after: avoid; }
"""


def build():
    fonts = open(os.path.join(ROOT, "scripts", "offline_assets", "fonts_embedded.css"), encoding="utf-8").read()
    F = C.F
    studies = sorted({n for f in F for n in f["studies"]})
    n_a = sum(1 for f in F if f["sec"] == "A")
    by_origin = {}
    for f in F:
        by_origin[f["origin"]] = by_origin.get(f["origin"], 0) + 1
    nasa_own = sum(v for k, v in by_origin.items() if k.startswith("nasa"))
    today = "18 December 2026"
    words = {i: w for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}
    oa = {"deposit": 0, "lab": 0, "nasa": 0}
    for f in F:
        if f["sec"] == "A":
            oa["nasa" if f["origin"].startswith("nasa") else f["origin"]] += 1
    alltxt = json.dumps(F, default=str)
    cited = set(re.findall(r"<code>([A-Za-z0-9_.-]+[.](?:csv|txt|xlsx|md|gz))</code>", alltxt))
    listing = {json.loads(l)["file_name"] for l in open(os.path.join(ROOT, "manifest", "files.jsonl"))}
    import glob
    n_list = sum(1 for c in cited if c in listing)
    isa = [c for c in cited if re.match(r"^[sai]_", c)]
    n_isa = sum(1 for c in isa if glob.glob(os.path.join(ROOT, "data", "OSD-*", "*ISA*", c)))
    unverified = [c for c in cited if c not in listing and c not in isa and not c.startswith("_")]
    assert not unverified and n_isa == len(isa), (unverified, n_isa, len(isa))

    nsec = {k: sum(1 for f in F if f["sec"] == k) for k, _, _ in C.SECTIONS}
    toc_rows = "".join(f'<div><span>{4+i}</span>{t} ({k}1 to {k}{nsec[k]})</div>' for i, (k, t, _) in enumerate(C.SECTIONS))
    toc_rows += f'<div><span>{4+len(C.SECTIONS)}</span>What we tested and found correct, and what we withdrew</div><div><span>{5+len(C.SECTIONS)}</span>Evidence, identifiers and sources</div>'
    P = []
    # ---- cover
    P.append(f"""<div class="cover">
      <div class="kicker">Verification report</div>
      <h1>Record and data-quality findings in the NASA Open Science Data Repository</h1>
      <div class="sub">{len(F)} verified findings in {len(studies)} studies, each with the evidence, a five-minute check that needs no code, and the correction it calls for.</div>
      <div class="tiles">
        <div class="tile"><b>{len(F)}</b><span>findings, each derived at least twice by independent checks</span></div>
        <div class="tile"><b>{n_a}</b><span>change a result in a published table</span></div>
        <div class="tile"><b>{len(studies)}</b><span>studies affected, of 650 in the repository</span></div>
        <div class="tile"><b>21,736</b><span>comparison columns in NASA's result tables tested for direction: none reversed</span></div>
      </div>
      <div class="toc"><div class="tk">Contents</div>
        <div><span>1</span>Summary</div><div><span>2</span>How the findings were produced and verified</div><div><span>3</span>All findings at a glance</div>
        {toc_rows}</div>
      <div class="foot"><b>Date of this report:</b> {today}<br>
        <b>Repository copy examined:</b> downloaded {C.SNAPSHOT}; compared with the live service on {C.LIVE}<br>
        <b>Evidence:</b> evidence sheets, scripts and saved outputs for every finding, in the repository below<br>
        <b>Repository:</b> {CFG["repository"].replace("https://", "")}<br>
        <b>Prepared with:</b> Argus (argus.obvix.io)<br>
        <b>Point of contact:</b> {html.escape(CFG["contact_name"])}, {html.escape(CFG["contact_email"])}</div>
    </div>""")

    # ---- 1 summary
    P.append('<h2 class="sec"><span class="n">1</span>Summary</h2>')
    P.append(f"""<p class="lede">While analysing the repository for a research project we found records and tables that contradict their own data.
    We then tested every one again from nothing before writing this report. What follows is what survived.</p>
    <ul class="plain">
      <li><b>The repository's own processing is sound.</b> We tested the direction of every comparison in 421 of NASA's standard result tables (21,736 columns) and found none reversed. Of the {words[n_a]} findings that change a published result, {words[oa['deposit']]} entered in the original deposit, {words[oa['lab']]} in the samples as collected, and {words[oa['nasa']]} in NASA's records or processing.</li>
      <li><b>{words[n_a].capitalize()} findings change a published result</b> (group A, A1 to A{n_a}). In one study the flight-versus-ground comparisons compare leaves with roots. In two thymus studies a few samples that contain other organs produce 90% or more of the reported flight effect. In one study eight columns hold another sample's data, and in another one sample was never processed. One workbook of astronaut results has the direction of its recovery-period comparisons reversed.</li>
      <li><b>The rest are smaller,</b> and we have kept the kinds apart: samples that carry another tissue (B), field values that contradict sister studies or the original deposit (C), studies entered twice (D), and two patterns in tooling (E).
      A final group (F) lists conventions and formatting in which no value is wrong; these are suggestions and should not be read as defects.</li>
      <li><b>Some points remain open and are marked as such.</b> Where the correct value cannot be established from public data, the finding says “Still to be confirmed by others” and names who can confirm it. Our proposed relabellings are proposals, not corrections.</li>
      <li><b>Where the errors entered:</b> {by_origin.get('deposit', 0)} in the original deposit, {by_origin.get('lab', 0)} in the sample as collected, {nasa_own} in NASA's records, processing or web service, and {by_origin.get('convention', 0)} from a convention.</li>
      <li><b>Nothing here had been corrected</b> on the live service when we compared it with our copy on {C.LIVE.split(',')[0]}.</li>
      <li><b>We also report what we got wrong.</b> {len(C.WITHDRAWN)} of our first observations did not survive re-testing and are listed in the section before last, with {len(C.VERIFIED_OK)} checks in which the repository proved correct.</li>
      <li><b>The evidence is public.</b> Every evidence sheet, script and saved output is published with this report at {CFG["repository"].replace("https://", "")}; each finding names its files there.</li>
    </ul>
    <div class="note">Every finding names the file, row and column concerned and gives a short check that a curator can carry out with a browser and a spreadsheet.
    Where a correct value cannot be established from public data, we say so and name who could supply it. Sample-level problems are rare: in the screen for tissue identity, between 17 and 38 of 3,365 mouse sequencing samples
    (0.5 to 1.1%) were flagged.</div>""")

    # ---- 2 method
    P.append('<h2 class="sec pb"><span class="n">2</span>How the findings were produced and verified</h2>')
    P.append(f"""<div class="two">
      <div><b class="h">Material</b>All 650 studies' metadata and the processed tables of the repository, downloaded on {C.SNAPSHOT} (about 105 GB; no raw reads or images).
      Raw reads, raw array files and original deposit records were fetched where a finding needed them.</div>
      <div><b class="h">Tool</b>The analysis was carried out with Argus (argus.obvix.io), our internal AI-assisted research tool. Argus read the records and tables, wrote and ran the analysis code,
      fetched original deposits and papers, and wrote up each result with its evidence.</div>
      <div><b class="h">First pass</b>Each candidate error was examined against three sources: NASA's record as it stands on the live service; the original deposit NASA copied from
      (GEO, ArrayExpress, the sequence archives) and the paper; and the raw data where that decides the matter.</div>
      <div><b class="h">Independent second pass</b>Because an AI-assisted analysis can be wrong in ways that are hard to see, every finding was derived again by a separate run of the tool
      that was given only a one-sentence statement of the claim. It had no access to the first run's code, methods or results, and had to choose and justify its own. Findings the second run did not
      reproduce were dropped or narrowed.</div>
      <div><b class="h">Controls</b>Each method was first run on cases where the answer is certain. Examples: the organ test made no error on 237 samples of six control studies;
      the tissue-mixture method, in simulation, detected a 5% admixture 90% of the time and, at the 10% level used for flagging, flagged none of 2,200 simulated pure samples; the label reconstruction for the blood study recovered all 95 labels of a clean sister study blind;
      the test of comparison direction returned 0% agreement when a column was deliberately flipped.</div>
      <div><b class="h">Innocent explanations</b>For every finding we asked what else could produce the observation: a biological exception, a documented convention, intended reuse,
      a quality-control exclusion, a difference between pipelines. Several first observations turned out to be exactly these (see the section before last).</div>
      <div><b class="h">Effect on results</b>Where a finding could change a published table we re-ran the comparison with NASA's own published method (DESeq2, run through its Python implementation PyDESeq2, on the raw counts, one group factor,
      all groups in one model). The reproduction matches NASA's fold changes at a correlation of 0.96 to 0.99.</div>
      <div><b class="h">Limits</b>The verification was automated; the five-minute checks exist so that each finding can be confirmed by hand without relying on us.
      Sample sizes in these studies are small. We did not examine raw reads for most studies, and the scans for duplicates and tissue identity cover only studies with tables in our copy.
      The list is therefore not complete.</div>
      <div><b class="h">Reproducibility</b>The repository published with this report holds the scripts with their saved outputs, an evidence sheet for each claim, the proposed relabelling for A2 and the corrected columns for C1.
      Every finding lists its files there. The repository may be updated after the date of this report, for example when a correction is confirmed; its history is public.</div>
      <div><b class="h">File names and identifiers</b>File names are quoted exactly as they appear in each study's file list. NASA's processed files carry a GeneLab or ALSDA identifier (GLDS-… or LSDS-…) that for many studies differs from the study's OSD number:
      the files of OSD-576, for example, are named GLDS-570. These are NASA's own names, not errors; the last section gives the identifier for every study named in a finding whose files carry a different one.</div>
    </div>""")

    # ---- summary table
    P.append('<h2 class="sec pb"><span class="n">3</span>All findings at a glance</h2>')
    rows = []
    for f in F:
        st = ", ".join(f"OSD-{n}" for n in f["studies"][:4]) + ("…" if len(f["studies"]) > 4 else "")
        rows.append([f'<a href="#{f["id"]}">{f["id"]}</a>', st, f["title"], f'<span class="nw">{C.KIND_SHORT[f["sec"]]}</span>', f'<span class="nw">{C.ORIGIN_SHORT[f["origin"]]}</span>'])
    P.append('<p class="lede">The groups run from the most to the least consequential. Groups A to D concern data and records; group E concerns tooling; group F lists conventions and formatting where no value is wrong.</p>')
    P.append(tbl(["No.", "Studies", "Finding", "Kind", "Where it entered"], rows, "sum"))
    P.append('<p style="font-size:8.6pt;color:#5b6068">Kind: <b>Result</b>, changes a published result; <b>Sample</b>, a sample to be flagged; <b>Record</b>, a field value to correct; <b>Cross-reference</b>, a link to add; <b>Tooling</b>, a pattern in the web service or file management; <b>Convention</b>, no value is wrong.</p>')

    # ---- sections
    num = 4
    for key, title, lede in C.SECTIONS:
        fs = [f for f in F if f["sec"] == key]
        P.append(f'<h2 class="sec {"pb" if key == "A" else "flow"}"><span class="n">{num}</span>{title}</h2><p class="lede">{lede}</p>')
        P.append("".join(finding(f) for f in fs))
        num += 1

    # ---- verified ok / withdrawn
    P.append(f'<h2 class="sec"><span class="n">{num}</span>What we tested and found correct, and what we withdrew</h2>')
    P.append('<p class="lede">A list of errors is only as credible as the checks that found nothing. These are reported with the same care as the findings.</p>')
    P.append('<h3 class="sub">Tested and found correct</h3>' + tbl(["What was tested", "Result"], [[f"<b>{a}</b>", b] for a, b in C.VERIFIED_OK], "keep"))
    P.append('<h3 class="sub">First observations that did not survive re-testing</h3>' + tbl(["First observation", "What the independent re-test found"], [[f"<b>{a}</b>", b] for a, b in C.WITHDRAWN], "keep"))
    num += 1

    # ---- further observations
    if getattr(C, "PENDING", None):
        P.append(f'<h3 class="sub">Observations checked once only</h3><p>{C.PENDING_LEDE}</p>' + tbl(["Study", "Observation"], C.PENDING))

    # ---- closing
    import collections
    ident = collections.defaultdict(collections.Counter)
    for line in open(os.path.join(ROOT, "manifest", "files.jsonl")):
        r = json.loads(line)
        m = re.match(r"^(GLDS-\d+|LSDS-\d+)", r["file_name"])
        if m:
            ident[r["study"]][m.group(1)] += 1
    idrows = []
    for n in studies:
        d = ident.get(f"OSD-{n}", {})
        diff = [g for g in d if g != f"GLDS-{n}"]
        if diff:
            idrows.append([C.osd(n), ", ".join(sorted(d, key=lambda g: -d[g]))])
    half = (len(idrows) + 1) // 2
    P.append(f'<h2 class="sec pb"><span class="n">{num}</span>Evidence, identifiers and sources</h2>')
    P.append(f"""<h3 class="sub">The evidence</h3>
    <p>The evidence behind every finding is public at
    <a href="{CFG['repository']}">{CFG['repository'].replace('https://', '')}</a>. Each finding above names its files; in the repository they are under <code>evidence/</code>.</p>
    {tbl(["", ""], [["Repository", f"<a href=\"{CFG['repository']}\">{CFG['repository']}</a>"],
                    ["Contents", "This report; an index of the findings; an evidence sheet for each claim; the scripts with their saved outputs; result tables; the files that build this report and its figures; and a read-me that maps each finding to its files. The same evidence is also provided there as a single archive"],
                    ["Updates", "The repository may be updated after the date of this report, for example when a correction is confirmed or a reply is received. Its history is public, so the state at the date of this report remains available"]], "kv")}
    <h3 class="sub">Identifiers in file names</h3>
    <p>NASA's processed files are named with a GeneLab (GLDS) or ALSDA (LSDS) identifier. For the studies below it differs from the OSD number. The file names in this report are those in each study's file list.
    Of the names we quote in full, all {n_list} processed or raw files were found in NASA's listing of 163,326 files, and all {n_isa} sample, assay and investigation tables were found inside the studies' metadata archives.</p>
    <div class="twocol">{tbl(["Study", "Identifier in its file names"], idrows[:half])}{tbl(["Study", "Identifier in its file names"], idrows[half:])}</div>
    <h3 class="sub">Where to look</h3>
    <ul class="plain">
      <li><b>Study pages:</b> <code>https://osdr.nasa.gov/bio/repo/data/studies/OSD-&lt;number&gt;</code> (every study number in this report is a link).</li>
      <li><b>Metadata of a study as served today:</b> <code>https://osdr.nasa.gov/osdr/data/osd/meta/&lt;number&gt;</code></li>
      <li><b>File list of a study with sizes and dates:</b> <code>https://osdr.nasa.gov/osdr/data/osd/files/&lt;number&gt;</code></li>
      <li><b>A file:</b> <code>https://osdr.nasa.gov/geode-py/ws/studies/OSD-&lt;number&gt;/download?source=datamanager&amp;file=&lt;file name&gt;</code></li>
      <li><b>Sample and assay tables</b> (<code>s_OSD-&lt;number&gt;.txt</code>, <code>a_OSD-&lt;number&gt;_….txt</code>, <code>i_Investigation.txt</code>) are inside each study's metadata archive, <code>OSD-&lt;number&gt;_metadata_OSD-&lt;number&gt;-ISA.zip</code>.</li>
      <li><b>Original deposits:</b> <code>https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=&lt;GSE or GSM number&gt;</code>; ArrayExpress and BioStudies at <code>https://www.ebi.ac.uk/biostudies/</code>.</li>
      <li><b>NASA's processing pipeline:</b> <a href="https://github.com/nasa/GeneLab_Data_Processing">github.com/nasa/GeneLab_Data_Processing</a>, read at tag NF_RCP_2.0.1 (commit 335518184c).</li>
    </ul>
    <p>Sample names are given as in NASA's tables, sometimes by their distinguishing suffix. Gene identifiers are Ensembl or TAIR identifiers as used in the row names of NASA's tables.
    Counts are raw read counts unless “per million” is stated. “Adjusted p” is the multiple-testing-adjusted p-value in NASA's tables. Values quoted from a record are given exactly as they stand there, including evident typing errors.</p>
    <h3 class="sub">Point of contact</h3>
    <p>{html.escape(CFG["contact_name"])}, <a href="mailto:{CFG['contact_email']}">{CFG['contact_email']}</a>. Corrections to this report are as welcome as the ones it proposes; they can also be raised as issues in the repository.</p>
    <div class="note">We are grateful for a repository that makes checks of this kind possible at all. The findings are offered to help its curators and the depositing laboratories.</div>""")

    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Record and data-quality findings in the NASA Open Science Data Repository: verification report</title>
<style>{fonts}</style><style>{CSS}</style></head><body>{''.join(P)}</body></html>"""
    hp = os.path.join(HERE, "report.html")
    open(hp, "w", encoding="utf-8").write(doc)
    print("findings", len(F), "| studies", len(studies), "| by origin", by_origin, "| html", os.path.getsize(hp))
    return hp


if __name__ == "__main__":
    hp = build()
    if "--html-only" not in sys.argv:
        r = subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                            f"--user-data-dir={os.path.join(os.environ.get('TMPDIR', '/tmp'), 'chr-report')}",
                            f"--print-to-pdf={PDF}", "file://" + hp], capture_output=True, text=True, timeout=180)
        print("chrome exit", r.returncode, (r.stderr or "")[-200:].strip())
        print("pdf", PDF, os.path.getsize(PDF) if os.path.exists(PDF) else "MISSING")
