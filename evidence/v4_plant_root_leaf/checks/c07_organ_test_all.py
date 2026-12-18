"""C07: the same organ test applied to every Arabidopsis study on disk whose samples claim more than one organ.
Organ label per sample from catalogue/samples.csv ('Organism Part=' in the group string, else material).
Score per sample = mean log2(CPM+1) of the leaf/green panel minus mean of the root panel (markers.py);
for microarray tables: mean log2 expression of the panels (log2-transformed if the table is linear).
A study passes if every green-organ sample scores above every root sample (perfect separation) with a
gap between group medians of >= 3 log2 units. Samples on the wrong side of the midpoint between the
two group medians are listed.
Usage: scripts/pyrun.sh <this> <project root>
"""
import sys, os, glob, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from markers import LEAF, ROOT
root = sys.argv[1]
st = pd.read_csv(f"{root}/catalogue/studies.csv")
sa = pd.read_csv(f"{root}/catalogue/samples.csv")
ath = set(st[st.organism.fillna("").str.contains("Arabidopsis")].study)
sa = sa[sa.study.isin(ath)].copy()

def organ(row):
    m = re.search(r"Organism [Pp]art=([^|]+)", str(row["group"]))
    o = (m.group(1) if m else str(row["material"])).strip().lower()
    if re.search(r"leaf|leaves|shoot|cotyledon|rosette|aboveground", o): return "GREEN", o
    if re.search(r"root", o): return "ROOT", o
    return "OTHER", o
sa[["cls", "organ"]] = sa.apply(lambda r: pd.Series(organ(r)), axis=1)

PREF = ["*RSEM_Unnormalized_Counts_GLbulkRNAseq.csv", "*RSEM_Unnormalized_Counts.csv", "*_Unnormalized_Counts.csv",
        "*STAR_Unnormalized_Counts*.csv", "*Normalized_Counts*.csv", "*normalized_expression_probeset*.csv",
        "*normalized_expression*.csv", "*normalized-annotated*.csv"]
def find_table(s):
    for p in PREF:
        f = [x for x in glob.glob(f"{root}/data/{s}/{p}") if "rRNArm" not in x]
        if f: return sorted(f)[0]
    return None

summary = []
for s, g in sa.groupby("study"):
    if not ({"GREEN", "ROOT"} <= set(g.cls)): continue
    f = find_table(s)
    print("=" * 100); print(s, "organs:", dict(g.organ.value_counts()), "\n table:", f)
    if f is None:
        summary.append((s, "no table on disk", "", "", "")); continue
    head = pd.read_csv(f, nrows=0).columns
    idcol = head[0]
    if "TAIR" in head: idcol = "TAIR"
    samples = [c for c in g["sample"] if c in head]
    if not samples:
        print("  sample names do not match table columns:", list(head)[:8]); summary.append((s, "names unmatched", "", "", "")); continue
    t = pd.read_csv(f, usecols=[idcol] + samples)
    t[idcol] = t[idcol].astype(str).str.upper().str.replace(r"\..*$", "", regex=True)
    t = t.groupby(idcol).mean(numeric_only=True)
    is_array = "probeset" in f or "GLmicroarray" in f
    if is_array:
        v = t if t.max().max() < 50 else np.log2(t.clip(lower=1))
    else:
        v = np.log2(t / t.sum() * 1e6 + 1)
    lp = [x for x in LEAF if x in v.index]; rp = [x for x in ROOT if x in v.index]
    sc = v.loc[lp].mean() - v.loc[rp].mean()
    lab = g.set_index("sample").loc[samples]
    if not ({"GREEN", "ROOT"} <= set(lab.cls)):
        print("  table holds only", dict(lab.organ.value_counts()), "- organ test not applicable; scores:", sc.round(2).describe()[["min","50%","max"]].to_dict())
        summary.append((s, "N/A: one organ in table (" + ",".join(sorted(set(lab.organ))) + ")", "", "", "")); continue
    df = pd.DataFrame({"organ": lab.organ, "cls": lab.cls, "score": sc.round(2)})
    gm = df[df.cls != "OTHER"].groupby("cls").score.median()
    mid = gm.mean(); gap = gm.get("GREEN", np.nan) - gm.get("ROOT", np.nan)
    wrong = df[((df.cls == "GREEN") & (df.score < mid)) | ((df.cls == "ROOT") & (df.score > mid))]
    sep = df[df.cls == "GREEN"].score.min() > df[df.cls == "ROOT"].score.max()
    print(f"  panel genes found: leaf {len(lp)}/{len(LEAF)}, root {len(rp)}/{len(ROOT)}; matched samples {len(samples)}/{len(g)}")
    print("  score by organ label (min / median / max):")
    print(df.groupby("organ").score.agg(["count", "min", "median", "max"]).round(2).to_string())
    print(f"  GREEN-ROOT median gap {gap:.2f}; perfect separation: {sep}; samples on wrong side of midpoint {mid:.2f}: {len(wrong)}")
    if len(wrong): print(wrong.to_string())
    verdict = "PASS" if (sep and gap >= 3) else "FAIL"
    summary.append((s, verdict, f"{gap:.2f}", str(sep), f"{len(wrong)}/{len(df[df.cls!='OTHER'])}"))
print("\nSUMMARY (study, verdict, median gap, perfect separation, wrong-side samples)")
for r in summary: print("  ", " | ".join(r))
