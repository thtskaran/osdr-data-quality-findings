"""Calibrate a two-marker sex call on all NASA RNA-seq samples. Prints distributions of log10 CPM for recorded F and M."""
import pandas as pd, numpy as np
d = pd.read_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/all_rnaseq_sex.tsv", sep="\t")
d["rec"] = d.recorded.str.strip().str.lower().str[:1].map({"f": "F", "m": "M"}).fillna("?")
print(d.groupby(["species", "rec"]).size())
for sp in ("mouse", "human"):
    s = d[d.species == sp]
    for rec in ("F", "M", "?"):
        t = s[s.rec == rec]
        print(sp, rec, len(t), "xist cpm quantiles", np.percentile(t.xist_cpm, [1, 5, 25, 50, 75, 95, 99]).round(2), "| Y cpm quantiles", np.percentile(t.y_cpm, [1, 5, 25, 50, 75, 95, 99]).round(2))
# log-ratio score
d["score"] = np.log2((d.xist_cpm + 1) / (d.y_cpm + 1))
for sp in ("mouse", "human"):
    s = d[(d.species == sp) & (d.rec != "?")]
    print(sp, "score quantiles F", np.percentile(s[s.rec=="F"].score, [0,1, 5, 50]).round(1), "M", np.percentile(s[s.rec=="M"].score, [50, 95, 99,100]).round(1))
