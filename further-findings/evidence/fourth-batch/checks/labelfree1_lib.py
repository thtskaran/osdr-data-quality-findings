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
