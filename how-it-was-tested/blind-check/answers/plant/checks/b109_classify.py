"""B109: root/leaf classification from marker genes (test and threshold written before running, in stated-before-running.md).
Validates on NASA current-generation tables of known tissue, then applies to OSD-217's own normalized table."""
import math
import pandas as pd

ROOT = "."
Q = f"{ROOT}/blind-check/answers/plant/checks"
LEAF = ["AT1G67090", "AT5G38430", "AT5G38420", "AT1G29920", "AT1G29910", "AT2G34430", "AT5G54270", "AT3G54890",
        "AT1G06680", "AT5G66570"]
ROOTM = ["AT1G12560", "AT1G62980", "AT3G62680", "AT1G12040", "AT5G49270", "AT1G05260", "AT5G43350", "AT5G43370"]
WANT = set(LEAF + ROOTM)

TABLES = [
    ("OSD-120", "root", f"{ROOT}/data/OSD-120/GLDS-120_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),
    ("OSD-281", "root", f"{ROOT}/data/OSD-281/GLDS-281_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),
    ("OSD-193", "root", f"{ROOT}/data/OSD-193/GLDS-193_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),
    ("OSD-218", "root", f"{ROOT}/data/OSD-218/GLDS-218_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),
    ("OSD-476", "leaf", f"{ROOT}/data/OSD-476/GLDS-476_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),
    ("OSD-217", "?", f"{ROOT}/data/OSD-217/GLDS-217_rna_seq_Normalized_Counts.csv"),
]


def load(path):
    parts = []
    for ch in pd.read_csv(path, chunksize=5000):
        idcol = ch.columns[0]
        ch[idcol] = ch[idcol].astype(str).str.upper().str.replace(r"\..*$", "", regex=True)
        parts.append(ch[ch[idcol].isin(WANT)])
    df = pd.concat(parts).set_index(ch.columns[0])
    return df


rows = []
for study, truth, path in TABLES:
    df = load(path)
    missing = WANT - set(df.index)
    for s in df.columns:
        leaf = float(df.loc[[g for g in LEAF if g in df.index], s].sum())
        root = float(df.loc[[g for g in ROOTM if g in df.index], s].sum())
        score = math.log2((leaf + 1) / (root + 1))
        call = "leaf" if score > 0 else "root"
        rows.append(dict(study=study, sample=s, truth=truth, leaf_sum=round(leaf, 1), root_sum=round(root, 1),
                         score=round(score, 2), call=call, markers_missing=";".join(sorted(missing))))
out = pd.DataFrame(rows)
out.to_csv(f"{Q}/b109_scores.csv", index=False)
val = out[out.truth != "?"]
err = (val.truth != val.call).sum()
print(f"validation: {len(val)} controls, misclassified {err}")
print(val.groupby(["study", "truth", "call"]).size().to_string())
print("score range by study:")
print(val.groupby("study").score.agg(["min", "median", "max"]).to_string())
print("OSD-217:")
print(out[out.study == "OSD-217"].to_string())
print("missing markers per study:", out.groupby("study").markers_missing.first().to_dict())
