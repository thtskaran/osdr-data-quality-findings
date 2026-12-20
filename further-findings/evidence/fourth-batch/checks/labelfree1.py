import sys, os, glob, numpy as np, pandas as pd
ROOT="data"
def load(n, pat, genes=None):
    p = sorted(glob.glob(f"{ROOT}/OSD-{n}/{pat}"))
    p = [x for x in p if "rRNArm" not in x][0]
    hdr = pd.read_csv(p, nrows=0).columns.tolist()
    meta = {"ENSEMBL","SYMBOL","GENENAME","REFSEQ","ENTREZID","STRING_id","GOSLIM_IDS","ProbesetID","ProbeUID","ProbeName","count_ENSEMBL_mappings","count_SYMBOL_mappings","count_ENTREZID_mappings","ProbeID","TAIR","gene_mapping_source"}
    samp = [c for c in hdr if c != "" and c.lower() not in {m.lower() for m in meta} and c not in meta and not c.startswith(("Log2fc","Stat_","P.value","Adj.p","Updown","Group.","All.","T.stat","F"))]
    use = ["SYMBOL"] + samp if "SYMBOL" in hdr else samp
    out = []
    for ch in pd.read_csv(p, usecols=use, chunksize=20000):
        out.append(ch if genes is None else ch[ch["SYMBOL"].isin(genes)])
    d = pd.concat(out)
    samp = [c for c in samp if pd.api.types.is_numeric_dtype(d[c])]
    return os.path.basename(p), d, samp
def pair(df, a, b):
    x, y = df[a].astype(float).values, df[b].astype(float).values
    return float(np.corrcoef(x, y)[0, 1]), float(np.max(np.abs(x - y)))
print("== OSD-455 duplicate columns (normalized expression)")
fn, df, samp = load(455, "*normalized_expression_GL*.csv")
print(fn, "n samples", len(samp), "rows", len(df))
for a, b in [("GSM3537692","GSM3537693"),("GSM3537707","GSM3537708"),("GSM3537691","GSM3537692"),("GSM3537693","GSM3537694"),("GSM3537706","GSM3537707")]:
    print(a, b, "r=%.6f maxabsdiff=%.6g" % pair(df, a, b))
# any identical columns anywhere
vals = df[samp].astype(float).round(6)
dups = [(a, b) for i, a in enumerate(samp) for b in samp[i+1:] if np.allclose(vals[a].values, vals[b].values)]
print("identical column pairs in OSD-455:", dups)
print("== OSD-900 duplicate columns (normalized counts)")
fn, df, samp = load(900, "*Normalized_Counts_GL*.csv")
print(fn, len(samp), len(df))
vals = df[samp].astype(float)
dups = [(a, b) for i, a in enumerate(samp) for b in samp[i+1:] if np.allclose(vals[a].values, vals[b].values)]
print("identical column pairs:", dups)
for a, b in [("RR10_LNG_VIV_WT_V2","RR10_LNG_VIV_KO_V2")]:
    if a in samp and b in samp: print(a, b, "r=%.6f maxabsdiff=%.6g" % pair(df, a, b))
print("columns containing V2:", [c for c in samp if c.endswith("V2")])
