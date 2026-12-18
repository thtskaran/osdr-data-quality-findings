"""Sex markers for every OSDR microarray study with a GeneLab normalised expression table (symbols as rows):
per array mean log2 of XIST/Xist probes and of Y-gene probes, minus the array's 10th percentile level (background proxy), vs recorded sex (ISA).
Classification used for controls: Y-high if (Ymean - Xmean) > 0 within 2-cluster separation: call = 'M' if gap>0 else 'F' (gap = Y - X)."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, glob, os, re
ROOT = "<project>/"
Ysym = {"RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY", "ZFY", "USP9Y", "TXLNGY", "NLGN4Y", "PRKY", "EIF2S3Y", "ZFY1", "ZFY2", "TMSB4Y"}
out = []
files = sorted(glob.glob(ROOT + "data/OSD-*/*normalized_expression_probeset*.csv") + glob.glob(ROOT + "data/OSD-*/*normalized_expression_GLmicroarray.csv"))
for f in files:
    osd = f.split("/")[-2]
    try:
        d = pd.read_csv(f, low_memory=False)
    except Exception as e:
        continue
    if "SYMBOL" not in d.columns: continue
    cols = [c for c in d.columns if c not in ("ENSEMBL", "SYMBOL", "GENENAME", "REFSEQ", "ENTREZID", "STRING_id", "GOSLIM_IDS", "ProbesetID", "ProbeUID", "ProbeName", "count_ENSEMBL_mappings", "PROBEID", "AGILENT_ProbeID") and not d[c].dtype == object]
    if len(cols) < 3: continue
    s = d.SYMBOL.astype(str).str.upper()
    x = d[s == "XIST"][cols]; y = d[s.isin(Ysym)][cols]
    if len(x) == 0 or len(y) == 0: continue
    base = d[cols].quantile(0.10)
    isa = glob.glob(f"{ROOT}data/{osd}/*ISA*/s_*.txt")
    sex = {}
    if isa:
        t = pd.read_csv(isa[0], sep="\t", dtype=str).fillna("")
        sc = [c for c in t.columns if re.match(r"(Characteristics|Factor Value)\[(Sex|Gender)\]", c)]
        for _, r in t.iterrows():
            v = next((r[c] for c in sc if r[c]), ""); sex[r["Sample Name"]] = v
    for c in cols:
        key = re.sub(r"_Cyanine.*$", "", c)
        rec = sex.get(c) or sex.get(c.replace("_", " ")) or next((v for k, v in sex.items() if k.replace(" ", "_") == c or k.split(" ")[0] == c or c.startswith(k.split(" ")[0] + "_") and False), "")
        out.append(dict(study=osd, array=c, recorded=rec, xist=float(x[c].mean() - base[c]), y=float(y[c].mean() - base[c]), nx=len(x), ny=len(y)))
r = pd.DataFrame(out); r["gap"] = r.y - r.xist
r.round(3).to_csv(ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/all_array_sex.tsv", sep="\t", index=False)
print(r.groupby("study").size().to_string())
