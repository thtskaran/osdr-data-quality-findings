import sys, csv, collections, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
STOP = {"glds","osd","fastq","gz","fq","raw","cel","txt","csv","rna","seq","rnaseq","wgs","rrbs","trimmed","tar","zip","fasta","bam","r1","r2","1","2","microarray","array","scaffolds","filtered","mzml","pdf","xlsx","tsv"}
def tokens(s):
    s = re.sub(r"\.(fastq|fq|cel|gz|raw|csv|txt|tar|zip|fasta|mzml|bam)\b", " ", s, flags=re.I)
    return {t.lower() for t in re.split(r"[^A-Za-z0-9+]+", s) if t and t.lower() not in STOP}
def files_of(h, r):
    out = []
    for k, c in enumerate(h):
        if c in RAW_COLS or c in ("Derived Data File",) :
            for part in re.split(r"\s*,\s*", r[k]):
                if part and part.lower() not in ("n/a", "na"): out.append(part)
    return out
rows_out = []; hits = []
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    rec = dict(study=f"OSD-{n}", assay_rows=0, rows_with_file=0, rows_testable=0, rows_mismatch=0, rows_rep_mismatch=0, rows_tag_mismatch=0, vocab=0)
    items = []
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for ri, r in enumerate(ab):
            rec["assay_rows"] += 1
            fl = files_of(ah, r)
            if not fl: continue
            rec["rows_with_file"] += 1
            items.append((af, ri, r[sc[0]], fl))
    if not items:
        rows_out.append(rec); continue
    sn_tokens = [tokens(s) for _, _, s, _ in items]
    # informative vocabulary: tokens in some, not all sample names, that also appear in some file name
    allfile = set(); 
    ftok = []
    for _, _, _, fl in items:
        t = set()
        for f in fl: t |= tokens(f)
        ftok.append(t); allfile |= t
    cnt = collections.Counter(t for ts in sn_tokens for t in ts)
    N = len(items)
    V = {t for t, c in cnt.items() if c < N and t in allfile}
    rec["vocab"] = len(V)
    for (af, ri, sname, fl), st, ft in zip(items, sn_tokens, ftok):
        # repeated-reads files shared by many samples (all rows) contribute nothing
        S_ = st & V; F_ = ft & V
        if not S_ and not F_: continue
        rec["rows_testable"] += 1
        if S_ != F_ and not (S_ <= F_ and not (F_ - S_)):
            rec["rows_mismatch"] += 1
            rep_s = {t for t in S_ if re.fullmatch(r"rep\d+|r\d+", t)}; rep_f = {t for t in F_ if re.fullmatch(r"rep\d+|r\d+", t)}
            tag_s = {t for t in S_ if re.fullmatch(r"[a-z]{1,3}\d{1,4}", t)}; tag_f = {t for t in F_ if re.fullmatch(r"[a-z]{1,3}\d{1,4}", t)}
            if rep_s and rep_f and rep_s != rep_f: rec["rows_rep_mismatch"] += 1
            if tag_s and tag_f and tag_s != tag_f: rec["rows_tag_mismatch"] += 1
            hits.append(dict(study=f"OSD-{n}", assay_file=af, row=ri + 2, sample_name=sname, files=" ; ".join(fl)[:250],
                             tokens_only_in_sample=" ".join(sorted(S_ - F_)), tokens_only_in_file=" ".join(sorted(F_ - S_))))
    rows_out.append(rec)
with open(OUT + "/B_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)
with open(OUT + "/B_row_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","assay_file","row","sample_name","files","tokens_only_in_sample","tokens_only_in_file"]); w.writeheader(); w.writerows(hits)
t = [r for r in rows_out if r["rows_testable"] >= 3]
print("studies with file rows", sum(r["rows_with_file"]>0 for r in rows_out), "testable (>=3 rows)", len(t),
      "any mismatch", sum(r["rows_mismatch"]>0 for r in t), ">=50% mismatch", sum(r["rows_mismatch"]>=0.5*r["rows_testable"] for r in t),
      "rep mismatch", sum(r["rows_rep_mismatch"]>0 for r in t), "tag mismatch", sum(r["rows_tag_mismatch"]>0 for r in t))
