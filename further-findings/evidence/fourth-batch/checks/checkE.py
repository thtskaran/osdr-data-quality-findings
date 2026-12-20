import sys, csv, collections, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
def rank(vals):
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    r = [0.0]*len(vals); i = 0
    while i < len(order):
        j = i
        while j+1 < len(order) and vals[order[j+1]] == vals[order[i]]: j += 1
        for k in range(i, j+1): r[order[k]] = (i+j)/2
        i = j+1
    return r
def spearman(x, y):
    if len(x) < 4: return None
    rx, ry = rank(x), rank(y)
    mx = sum(rx)/len(rx); my = sum(ry)/len(ry)
    sx = sum((a-mx)**2 for a in rx); sy = sum((b-my)**2 for b in ry)
    if sx == 0 or sy == 0: return None
    return sum((a-mx)*(b-my) for a, b in zip(rx, ry))/(sx*sy)**0.5
def numkey(v):
    m = re.findall(r"\d+", v)
    return int(m[-1]) if m else None
rows = []
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    spos = {}
    for f, h, b in S:
        sc = col(h, "Sample Name")
        if sc:
            for i, r in enumerate(b): spos.setdefault(r[sc[0]], i)
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc or len(ab) < 5: continue
        names = [r[sc[0]] for r in ab]
        rec = dict(study=f"OSD-{n}", assay_file=af, n=len(ab), rho_rows_vs_sampletable=None, rho_samplename_vs_extract=None, rho_samplename_vs_file=None,
                   rho_source_vs_extract=None, rho_srcacc_vs_assayacc=None, flag="")
        # 1 row order vs sample table order
        pos = [spos.get(s) for s in names]
        if all(p is not None for p in pos): rec["rho_rows_vs_sampletable"] = spearman(list(range(len(pos))), pos)
        # natural rank of sample name vs natural rank of extract / file names
        nat = {s: k for k, s in enumerate(sorted(set(names), key=natkey))}
        sn_r = [nat[s] for s in names]
        for cname, key in (("Extract Name", "rho_samplename_vs_extract"), ("Raw Data File", "rho_samplename_vs_file"), ("Array Data File", "rho_samplename_vs_file")):
            cc = col(ah, cname)
            if cc and len(set(r[cc[0]] for r in ab)) == len(ab):
                vals = [sorted([natkey(r[cc[0]])], key=str)[0] for r in ab]
                try:
                    rn = {v: k for k, v in enumerate(sorted(set(r[cc[0]] for r in ab), key=natkey))}
                    rec[key] = spearman(sn_r, [rn[r[cc[0]]] for r in ab])
                except Exception: pass
        # source accession (sample table) vs assay accession
        sa = []; aa = []
        for r in ab:
            s = r[sc[0]]
            if s in idx:
                f, hh, rr = idx[s][0]
                sacc = accs(" ".join(rr))
                aacc = accs(" ".join(v for c, v in ident_cells(ah, r, "assay")))
                if sacc and aacc and acc_type(sacc[0]) == acc_type(aacc[0]):
                    sa.append(acc_num(sacc[0])); aa.append(acc_num(aacc[0]))
        if len(sa) >= 4: rec["rho_srcacc_vs_assayacc"] = spearman(sa, aa)
        flags = []
        r_ = rec["rho_srcacc_vs_assayacc"]
        if r_ is not None and r_ < 0.9: flags.append("srcacc_vs_assayacc<0.9")
        for k in ("rho_samplename_vs_extract", "rho_samplename_vs_file", "rho_rows_vs_sampletable"):
            if rec[k] is not None and rec[k] < -0.5: flags.append(k + "<-0.5")
        rec["flag"] = ";".join(flags)
        for k in list(rec):
            if isinstance(rec[k], float): rec[k] = round(rec[k], 3)
        rows.append(rec)
with open(OUT + "/E_per_assay_file.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
fl = [r for r in rows if r["flag"]]
print("assay files tested", len(rows), "studies", len({r["study"] for r in rows}), "flagged", len(fl), "studies flagged", len({r["study"] for r in fl}))
for r in fl: print(r["study"], r["n"], r["flag"], r["rho_srcacc_vs_assayacc"], r["rho_samplename_vs_extract"], r["rho_samplename_vs_file"], r["rho_rows_vs_sampletable"])
