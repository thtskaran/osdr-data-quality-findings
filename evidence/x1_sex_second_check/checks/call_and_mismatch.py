"""Apply the two-marker call (thresholds from calibrate.py distributions) to all samples; list mismatches with record.
Call: Y+ if y_cpm >= TY ; X+ if xist_cpm >= TX.  F = X+ & !Y+ ; M = Y+ & !X+ ; both = 'mixed' ; neither = 'none'.
Thresholds: mouse TY=10, TX=20 ; human TY=10, TX=2 (human XIST is lower in many tissues; recorded-M 99th pct = 9.5)."""
import pandas as pd, numpy as np, sys
R = "<project>/research_notes/NASA record verification/x1_sex_second_check/checks/"
d = pd.read_csv(R + "all_rnaseq_sex.tsv", sep="\t")
d["rec"] = d.recorded.str.strip().str.lower().str[:1].map({"f": "F", "m": "M"}).fillna("?")
T = {"mouse": (10, 20), "human": (10, 5)}
def call(r):
    ty, tx = T[r.species]
    y = r.y_cpm >= ty; x = r.xist_cpm >= tx
    return "mixed" if (x and y) else "M" if y else "F" if x else "none"
d["call"] = d.apply(call, axis=1)
print(pd.crosstab([d.species, d.rec], d.call))
mm = d[(d.rec.isin(["F", "M"])) & (d.call != d.rec)]
print("n recorded F/M:", (d.rec != "?").sum(), "| discordant:", len(mm))
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
print(mm.assign(xist_cpm=mm.xist_cpm.round(1), y_cpm=mm.y_cpm.round(1))[["study", "sample", "species", "tissue", "rec", "call", "xist_cpm", "y_cpm", "y_det", "libsize"]].to_string())
d.to_csv(R + "all_rnaseq_sex_called.tsv", sep="\t", index=False)
# positive controls by tissue
tis = d.tissue.str.lower()
f_ctrl = d[tis.str.contains("ovar|uter|vagin|mammary|placent")]
m_ctrl = d[tis.str.contains("testis|testes|prostat|epididym|seminal")]
print("\nFemale-tissue controls:", len(f_ctrl)); print(pd.crosstab([f_ctrl.tissue], [f_ctrl.rec, f_ctrl.call]))
print("\nMale-tissue controls:", len(m_ctrl)); print(pd.crosstab([m_ctrl.tissue], [m_ctrl.rec, m_ctrl.call]))
