"""TP04 context: among Arabidopsis DNA-microarray studies in the catalogue (snapshot of 17 Dec 2026),
which have a NASA differential-expression table and which do not? Places OSD-134's lack of a processed table."""
import pandas as pd

s = pd.read_csv("catalogue/studies.csv", usecols=["study", "title", "organism", "technologies", "n_samples",
                                                    "has_diff_expr", "released"])
a = s[s.organism.fillna("").str.contains("Arabidopsis") & s.technologies.fillna("").str.contains("microarray", case=False)]
a = a.assign(num=a.study.str.replace("OSD-", "").astype(int)).sort_values("num")
print("Arabidopsis studies with a DNA-microarray assay: %d; with NASA DE table: %d; without: %d" % (
    len(a), int(a.has_diff_expr.sum()), int((~a.has_diff_expr.astype(bool)).sum())))
print(a[["study", "n_samples", "has_diff_expr", "released", "title"]].to_string(index=False, max_colwidth=90))
