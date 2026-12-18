"""C06: list Arabidopsis studies in the local catalogue whose samples span more than one organ (material),
and which processed tables exist on disk under data/OSD-<n>/.
Usage: scripts/pyrun.sh <this> <project root>
"""
import sys, os, glob
import pandas as pd
root = sys.argv[1]
st = pd.read_csv(f"{root}/catalogue/studies.csv")
sa = pd.read_csv(f"{root}/catalogue/samples.csv")
ath = st[st.organism.fillna("").str.contains("Arabidopsis")]
print("Arabidopsis studies in catalogue:", len(ath))
sa = sa[sa.study.isin(ath.study)]
rows = []
for s, g in sa.groupby("study"):
    mats = sorted(g.material.fillna("NA").unique())
    files = glob.glob(f"{root}/data/{s}/*")
    tabs = [os.path.basename(f) for f in files if any(k in f for k in ["Unnormalized_Counts", "Normalized_Counts", "RSEM_Counts", "differential_expression", "normalized_expression", "Normalized_expression", "_VST", "rma", "RMA"])]
    rows.append((s, len(g), " / ".join(mats), ath.set_index("study").loc[s, "technologies"], len(tabs), "; ".join(tabs)[:300]))
df = pd.DataFrame(rows, columns=["study", "n_samples", "materials", "technology", "n_tables", "tables"])
pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 200); pd.set_option("display.max_rows", 500)
print(df.to_string())
multi = df[df.materials.str.contains("/")]
print("\nMulti-material Arabidopsis studies:", len(multi))
print(multi[["study", "n_samples", "materials", "technology", "n_tables"]].to_string())
