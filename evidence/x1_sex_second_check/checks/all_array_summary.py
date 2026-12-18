import pandas as pd, numpy as np
R = "<project>/research_notes/NASA record verification/x1_sex_second_check/checks/"
r = pd.read_csv(R + "all_array_sex.tsv", sep="\t")
r["rec"] = r.recorded.fillna("").str.strip().str.lower().str[:1].map({"f": "F", "m": "M"}).fillna("?")
r["call"] = np.where(r.gap > 0, "M", "F")
g = r[r.rec != "?"]
print("arrays with recorded sex:", len(g), "of", len(r))
t = g.groupby("study").apply(lambda d: pd.Series(dict(n=len(d), nF=(d.rec == "F").sum(), nM=(d.rec == "M").sum(), mismatch=(d.rec != d.call).sum())))
print(t[t.n > 0].to_string())
print("overall mismatches:", (g.rec != g.call).sum(), "of", len(g))
pd.set_option("display.width", 200)
print(g[g.rec != g.call].drop(columns=["nx", "ny"]).round(2).to_string())
