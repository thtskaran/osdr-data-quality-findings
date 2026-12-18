"""Sex-marker table for EVERY OSDR RNA-seq study with a GeneLab unnormalised count table (all in data/OSD-*/).
Per sample: recorded sex (ISA study file; Characteristics[Sex] or Factor Value[Sex]; runsheet fallback), tissue,
XIST/Xist CPM and summed CPM of Y-linked genes. Output: all_rnaseq_sex.tsv"""
import sys, glob, os, json, re, csv
import pandas as pd, numpy as np
ROOT = "<project>"
MK = {sp: json.load(open(f"{ROOT}/external/verification/x1_sex_second_check/markers/markers_{sp}.json")) for sp in ("mouse", "human")}
def ids(sp):
    X = {d["gene_id"]: g for g, d in MK[sp].items() if d["role"] == "X"}
    Y = {d["gene_id"]: g for g, d in MK[sp].items() if d["role"] == "Y"}
    return X, Y
def isa_sex(osd):
    fs = glob.glob(f"{ROOT}/data/{osd}/*ISA*/s_*.txt")
    if not fs: return {}, {}
    d = pd.read_csv(fs[0], sep="\t", dtype=str).fillna("")
    cols = [c for c in d.columns if re.match(r"(Characteristics|Factor Value)\[(Sex|Gender)\]", c)]
    tcol = [c for c in d.columns if c.startswith("Characteristics[Material Type]") or c.startswith("Characteristics[Organ")]
    sex = {}; tis = {}
    for _, r in d.iterrows():
        v = next((r[c] for c in cols if r[c]), "")
        sex[r["Sample Name"]] = v
        sex[r["Source Name"]] = v
        tis[r["Sample Name"]] = r[tcol[0]] if tcol else ""
    return sex, tis
out = []
for dpath in sorted(glob.glob(f"{ROOT}/data/OSD-*")):
    osd = os.path.basename(dpath)
    fs = [f for f in glob.glob(f"{dpath}/*RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")] or glob.glob(f"{dpath}/*STAR_Unnormalized_Counts_GLbulkRNAseq.csv")
    if not fs: continue
    f = fs[0]
    try:
        head = pd.read_csv(f, nrows=3, index_col=0)
    except Exception as e:
        continue
    sp = "mouse" if str(head.index[0]).startswith("ENSMUSG") else ("human" if str(head.index[0]).startswith("ENSG") else None)
    if sp is None: continue
    X, Y = ids(sp); want = set(X) | set(Y)
    rows = []; tot = None
    for ch in pd.read_csv(f, index_col=0, chunksize=10000):
        ch.index = ch.index.astype(str).str.replace(r"\..*$", "", regex=True)
        tot = ch.sum() if tot is None else tot + ch.sum()
        rows.append(ch.loc[ch.index.isin(want)])
    sub = pd.concat(rows); cpm = sub / tot * 1e6
    sex, tis = isa_sex(osd)
    xi = [g for g in X if g in cpm.index]; yi = [g for g in Y if g in cpm.index]
    for s in cpm.columns:
        out.append(dict(study=osd, species=sp, sample=s, recorded=sex.get(str(s), "NA"), tissue=tis.get(str(s), ""),
                        libsize=int(tot[s]), xist_cpm=float(cpm.loc[xi, s].sum()) if xi else np.nan,
                        y_cpm=float(cpm.loc[yi, s].sum()) if yi else np.nan,
                        y_det=int((sub.loc[yi, s] >= 1).sum()) if yi else 0, n_ygenes=len(yi)))
    print(osd, sp, len(cpm.columns), flush=True)
pd.DataFrame(out).to_csv(f"{ROOT}/research_notes/NASA record verification/x1_sex_second_check/checks/all_rnaseq_sex.tsv", sep="\t", index=False)
