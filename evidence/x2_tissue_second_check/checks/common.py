"""Shared helpers for the x2 second check. Run only via scripts/pyrun.sh."""
import os, re, glob
import numpy as np, pandas as pd

ROOT = "<project>"
OUT = ROOT + "/research_notes/NASA record verification/x2_tissue_second_check/checks"
EXT = ROOT + "/external/verification/x2_tissue_second_check"

def dpath(osd, pattern):
    fs = sorted(glob.glob(f"{ROOT}/data/OSD-{osd}/{pattern}"))
    fs = [f for f in fs if "rRNArm" not in f]
    if not fs:
        raise FileNotFoundError((osd, pattern))
    return fs[0]

def load_counts(osd, kind="RSEM"):
    """Raw (unnormalised) count table: genes x samples, Ensembl id index."""
    try:
        f = dpath(osd, f"*{kind}_Unnormalized_Counts*.csv")
    except FileNotFoundError:
        f = dpath(osd, "*_Unnormalized_Counts.csv")
    df = pd.read_csv(f, index_col=0)
    return df

_SYM = {}
def load_symbols(osd=None):
    """Ensembl->symbol map pooled over all studies used here (so filtered-out genes still resolve)."""
    if not _SYM:
        for o in [248,379,245,236,274,580,759,244,515,576]:
            f = dpath(o, "*differential_expression*.csv")
            d = pd.read_csv(f, usecols=["ENSEMBL", "SYMBOL"]).dropna().drop_duplicates("ENSEMBL")
            for e, sy in zip(d.ENSEMBL, d.SYMBOL):
                _SYM.setdefault(e, sy)
    return pd.Series(_SYM)

def short(name):
    """Strip the 'Mmus_<strain>_<tissue>_' prefix so names match the claim text."""
    return re.sub(r"^Mmus_C57-6[TJ]_", "", name)

def cpm(counts):
    c = counts[~counts.index.astype(str).str.startswith("ERCC")]
    return c / c.sum(0) * 1e6

def marker_cpm(osd, markers, kind="RSEM"):
    # NB: Hbb-bs is annotated 'Hbb-b1|Hbb-bs'; mouse transferrin is Trf
    """CPM of named genes (symbols). Returns DataFrame samples x genes."""
    cnt = load_counts(osd, kind)
    sym = load_symbols(osd)
    cp = cpm(cnt)
    cp.index = [sym.get(i, i) for i in cp.index]
    cp = cp.groupby(level=0).sum()
    present = [g for g in markers if g in cp.index]
    return cp.loc[present].T

PANELS = {
 "liver": ["Alb","Apoa1","Apoa2","Apoc3","Apoh","Ttr","Fgb","Fga","Fgg","Ahsg","Serpina1a","Serpina1b","Trf","Fabp1","Rbp4","Cyp2e1"],
 "skmuscle": ["Acta1","Ckm","Mylpf","Myh1","Myh2","Myh4","Tnnt3","Tnni2","Tnnc2","Myl1","Actn3","Pvalb","Atp2a1"],
 "heart": ["Myh6","Nppa","Nppb","Myl7","Myl4","Tnnt2","Sln"],
 "blood": ["Hba-a1","Hba-a2","Hbb-b1|Hbb-bs","Hbb-bt","Alas2","Slc4a1","Snca","Bpgm"],
 "lymphoid": ["Cd3e","Cd3g","Cd79a","Cd79b","Ms4a1","Cd19","Ptprc","Cd2","Igkc","Ighm"],
 "fat": ["Adipoq","Cidec","Plin1","Cfd","Lep","Retn","Fabp4"],
 "lung": ["Sftpc","Sftpb","Sftpa1","Sftpd","Scgb1a1","Napsa","Lamp3","Ager","Scgb3a2","Slc34a2"],
 "thymocyte": ["Rag1","Rag2","Dntt","Ptcra","Cd8b1","Cd8a","Cd4","Cd3e","Cd1d1"],
 "myelin": ["Mbp","Plp1","Mog","Mobp","Mag","Cldn11"],
}

def evidence(osd, samples, genes, kind="RSEM", exclude=()):
    """Raw count + CPM of named genes in chosen samples vs. all OTHER samples of the study.
    Returns long DataFrame. `samples` are matched as exact short names."""
    cnt = load_counts(osd, kind)
    sym = load_symbols()
    cnt.index = [sym.get(i, i) for i in cnt.index]
    cnt = cnt.groupby(level=0).sum()
    cnt.columns = [short(c) for c in cnt.columns]
    tot = cnt[~cnt.index.astype(str).str.startswith("ERCC")].sum()
    rows = []
    for s in samples:
        if s not in cnt.columns:
            cand = [c for c in cnt.columns if c.endswith(s) or s in c]
            if len(cand) != 1:
                raise KeyError((osd, s, cand))
            s = cand[0]
        others = [c for c in cnt.columns if c != s]
        for g in genes:
            if g not in cnt.index:
                rows.append(dict(osd=osd, sample=s, gene=g, raw=np.nan)); continue
            v = cnt.loc[g]
            cp = v / tot * 1e6
            o = cp[others]
            rows.append(dict(osd=osd, sample=s, gene=g, raw=float(v[s]), cpm=float(cp[s]), lib_total=float(tot[s]),
                             others_median_cpm=float(o.median()), others_min_cpm=float(o.min()), others_max_cpm=float(o.max()),
                             rank_from_top=int((o > cp[s]).sum()) + 1, n_total=len(cnt.columns)))
    return pd.DataFrame(rows)
