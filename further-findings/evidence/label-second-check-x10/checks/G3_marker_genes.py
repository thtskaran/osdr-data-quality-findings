"""G3: genes that most cleanly separate the time-course root samples from the reproducibility-set root samples,
for the curator's five-minute check (NASA normalized counts)."""
import numpy as np
import pandas as pd
n = pd.read_csv("data/OSD-565/GLDS-558_rna_seq_Normalized_Counts.csv", index_col=0)
TCSET = {"Q1": ["GSM6604838", "GSM6604839", "GSM6604840"], "Q2": ["GSM6604844", "GSM6604845", "GSM6604846"],
         "Q3": ["GSM6604850", "GSM6604851", "GSM6604852"], "Q4": ["GSM6604856", "GSM6604857", "GSM6604858"]}
REP = [f"GSM66048{i}" for i in range(65, 80)]          # Q1A-D and Q1P
tc = sum(TCSET.values(), [])
L = np.log2(n + 1)
expr = n[tc + REP].mean(axis=1) >= 100
gap_up = L.loc[expr, tc].min(axis=1) - L.loc[expr, REP].max(axis=1)     # every TC sample above every REP sample
gap_dn = L.loc[expr, REP].min(axis=1) - L.loc[expr, tc].max(axis=1)
print("genes where every time-course root sample (Q1-Q4) exceeds every reproducibility-set root sample (Q1A-D, Q1P):",
      int((gap_up > 0).sum()), "; the reverse:", int((gap_dn > 0).sum()))
for name, gap in (("higher in time course", gap_up), ("higher in reproducibility set", gap_dn)):
    top = gap.sort_values(ascending=False).head(5).index
    print(f"\nTop 5 {name} (normalized counts):")
    for g in top:
        print(f"  {g}: Q1(time course) {', '.join(f'{v:.0f}' for v in n.loc[g, TCSET['Q1']])}; "
              f"Q2-Q4 mean {n.loc[g, tc[3:]].mean():.0f}; Q1A-D range {n.loc[g, REP[:12]].min():.0f}-{n.loc[g, REP[:12]].max():.0f}; "
              f"Q1P {', '.join(f'{v:.0f}' for v in n.loc[g, REP[12:]])}")
