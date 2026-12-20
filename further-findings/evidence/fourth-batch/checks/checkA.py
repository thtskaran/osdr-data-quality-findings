import sys, csv, collections, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
study_rows = []; row_hits = []
TYPEFAM = {"GSM":"GSM","SAMN":"SAMN","SAMD":"SAMN","SAMEA":"SAMN","ERS":"SRS","SRS":"SRS","DRS":"SRS","SRR":"SRR","ERR":"SRR","DRR":"SRR","SRX":"SRX","ERX":"SRX"}
def fam(a): return TYPEFAM[acc_type(a)]
def toks(v):
    return [t for t in re.split(r"[\s,;|]+", v) if t]
def keys_of(h, r):
    ks = set()
    for k, c in enumerate(h):
        v = r[k]
        if not v or c.startswith(SKIP_PREFIX) or c.startswith("Factor Value"): continue
        if len(v) <= 80 and len(v) >= 4 and re.search(r"\d", v): ks.add(v)
        for t in toks(v):
            if len(t) >= 5 and re.search(r"\d", t) and not t.startswith("http"): ks.add(t)
    return ks
def contains(text, key):
    return re.search(r"(?<![A-Za-z0-9])" + re.escape(key) + r"(?![A-Za-z0-9])", text) is not None
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    rec = dict(study=f"OSD-{n}", n_sample_files=len(S), n_assay_files=len(A), assay_rows=0, matched_rows=0,
               unmatched_rows=0, rows_with_acc_both=0, rows_acc_agree=0, rows_acc_disagree=0, rows_key_disagree=0,
               rows_key_checked=0, rows_acc_foreign=0, pattern="", has_embedded_acc=False)
    # discriminating sample keys
    keyowner = collections.defaultdict(set)
    skeys = {}
    for sname, lst in idx.items():
        ks = set()
        for f, h, r in lst: ks |= keys_of(h, r)
        ks.add(sname)
        skeys[sname] = ks
        for k in ks: keyowner[k].add(sname)
    offs = []; sums = []
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for ri, r in enumerate(ab):
            rec["assay_rows"] += 1
            sname = r[sc[0]]
            if sname not in idx:
                rec["unmatched_rows"] += 1; continue
            rec["matched_rows"] += 1
            scell = []
            for f, h, rr in idx[sname]: scell += [v for c, v in ident_cells(h, rr, "sample")] + [sname]
            acell = [v for c, v in ident_cells(ah, r, "assay")]
            S_t = collections.defaultdict(set); A_t = collections.defaultdict(set)
            for v in scell:
                for x in accs(v): S_t[fam(x)].add(x)
            for v in acell:
                for x in accs(v): A_t[fam(x)].add(x)
            if S_t or A_t: rec["has_embedded_acc"] = True
            common = set(S_t) & set(A_t)
            status = "nocompare"
            if common:
                rec["rows_with_acc_both"] += 1
                dis = [t for t in common if not (S_t[t] & A_t[t])]
                if dis:
                    status = "disagree"; rec["rows_acc_disagree"] += 1
                    t = dis[0]
                    if len(S_t[t]) == 1 and len(A_t[t]) == 1:
                        sa = acc_num(next(iter(S_t[t]))); aa = acc_num(next(iter(A_t[t])))
                        offs.append(aa - sa); sums.append(aa + sa)
                    row_hits.append(dict(study=f"OSD-{n}", assay_file=af, row=ri + 2, sample_name=sname, kind="accession",
                        sample_side=";".join(sorted(x for t in dis for x in S_t[t])), assay_side=";".join(sorted(x for t in dis for x in A_t[t])),
                        assay_cells=" | ".join(acell)[:300]))
                else:
                    status = "agree"; rec["rows_acc_agree"] += 1
                    fr = [t for t in common if (A_t[t] - S_t[t])]
                    if fr:
                        rec["rows_acc_foreign"] += 1
                        row_hits.append(dict(study=f"OSD-{n}", assay_file=af, row=ri + 2, sample_name=sname, kind="accession_foreign_extra",
                            sample_side=";".join(sorted(x for t in fr for x in S_t[t]))[:100], assay_side=";".join(sorted(x for t in fr for x in (A_t[t]-S_t[t]))),
                            assay_cells=" | ".join(acell)[:300]))
            # key-based
            own = skeys[sname]
            atext = " \u0001 ".join(acell)
            ownhit = any(k in atext for k in own if len(k) >= 4 and contains(atext, k)) if atext else False
            other = set()
            if atext:
                for k, owners in keyowner.items():
                    if len(owners) == 1 and sname not in owners and len(k) >= 5 and k in atext and contains(atext, k):
                        other |= owners
            if atext and (ownhit or other):
                rec["rows_key_checked"] += 1
                if other and not ownhit:
                    rec["rows_key_disagree"] += 1
                    row_hits.append(dict(study=f"OSD-{n}", assay_file=af, row=ri + 2, sample_name=sname, kind="sample_key",
                        sample_side="own keys not found", assay_side="found keys of: " + ";".join(sorted(other))[:200], assay_cells=" | ".join(acell)[:300]))
    # pattern
    d = rec["rows_acc_disagree"]
    if d:
        if offs and len(set(offs)) == 1: rec["pattern"] = f"constant offset {offs[0]}"
        elif sums and len(set(sums)) == 1: rec["pattern"] = f"reversed (sum {sums[0]})"
        elif offs and len(set(offs)) <= 3: rec["pattern"] = "few offsets " + str(sorted(set(offs)))
        else: rec["pattern"] = "irregular"
    study_rows.append(rec)
with open(OUT + "/A_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(study_rows[0].keys())); w.writeheader(); w.writerows(study_rows)
with open(OUT + "/A_row_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","assay_file","row","sample_name","kind","sample_side","assay_side","assay_cells"]); w.writeheader(); w.writerows(row_hits)
print("studies", len(study_rows), "with embedded acc", sum(r["has_embedded_acc"] for r in study_rows),
      "acc comparable", sum(r["rows_with_acc_both"]>0 for r in study_rows),
      "acc disagree", sum(r["rows_acc_disagree"]>0 for r in study_rows), "acc foreign", sum(r["rows_acc_foreign"]>0 for r in study_rows),
      "key checked", sum(r["rows_key_checked"]>0 for r in study_rows), "key disagree", sum(r["rows_key_disagree"]>0 for r in study_rows))
