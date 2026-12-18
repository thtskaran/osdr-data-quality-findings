"""Lead's check of the thymus samples: thymus-cell genes as counts per million, per sample, against the study median."""
import pandas as pd, numpy as np, glob
G = {"Rag1": "ENSMUSG00000061311", "Dntt": "ENSMUSG00000025014", "Cd3e": "ENSMUSG00000032093", "Cd4": "ENSMUSG00000023274",
     "Adipoq": "ENSMUSG00000022878", "Myh6": "ENSMUSG00000040752", "Acta1": "ENSMUSG00000031972", "Sftpc": "ENSMUSG00000022097", "Alb": "ENSMUSG00000029368"}
for n in (244, 515):
    f = [x for x in glob.glob(f"data/OSD-{n}/*RSEM_Unnormalized_Counts*GLbulkRNAseq.csv") if "rRNArm" not in x][0]
    df = pd.read_csv(f, index_col=0)
    cpm = df.loc[list(G.values())] / df.sum() * 1e6
    cpm.index = list(G)
    t = cpm.T
    thy = (t[["Rag1", "Dntt", "Cd3e", "Cd4"]] / t[["Rag1", "Dntt", "Cd3e", "Cd4"]].median()).mean(axis=1)   # mean ratio to study median
    t["thymus_ratio"] = thy
    t = t.sort_values("thymus_ratio")
    print(f"\nOSD-{n}: {len(t)} samples; medians CPM:", t[list(G)].median().round(1).to_dict())
    print(t.head(16).round(2).to_string())
    t.to_csv(f"reports/osdr_record_report/thymus_markers_OSD-{n}.csv")
