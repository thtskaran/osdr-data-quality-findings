"""D3 check 06: OSD-531. Pre-registered label-free test (../stated-before-running.md).
If both channels of an array held the same flank (NASA's channel-2 rows), each array is a self-self hybridisation and
two arrays share only dye bias: their per-gene log2(Cy5/Cy3) correlate positively (cov = var(dye bias) >= 0).
If GEO is right (lower v upper, dye-swapped in replicate 2), cov = var(dye bias) - var(flank effect): a negative
correlation is possible only if the arrays carry a real two-sample contrast. Decisive only if negative.
Input: NASA's four raw Agilent Feature Extraction files, downloaded live 20 Dec 2026 to downloads
"""
import gzip, io
import numpy as np, pandas as pd

D = "downloads/"
F = {"577": "GLDS-531_microarray_GSM1410577_up_vs_low-10_rep1.txt.gz",
     "578": "GLDS-531_microarray_GSM1410578_up_vs_low-10_rep2.txt.gz",
     "579": "GLDS-531_microarray_GSM1410579_up_vs_low-30_rep1.txt.gz",
     "580": "GLDS-531_microarray_GSM1410580_up_vs_low-30_rep2.txt.gz"}


def read_fe(path):
    lines = gzip.open(path, "rt", errors="replace").read().splitlines()
    start = [i for i, l in enumerate(lines) if l.startswith("FEATURES")][0]
    txt = "\n".join(lines[start:])
    df = pd.read_csv(io.StringIO(txt), sep="\t", low_memory=False)
    df = df[df["FEATURES"] == "DATA"] if "FEATURES" in df.columns else df
    return df


per = {}
for k, f in F.items():
    df = read_fe(D + f)
    for c in ("ControlType", "gIsFound", "rIsFound", "gProcessedSignal", "rProcessedSignal"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    ok = (df["ControlType"] == 0) & (df["gIsFound"] == 1) & (df["rIsFound"] == 1) & \
         (df["gProcessedSignal"] > 0) & (df["rProcessedSignal"] > 0)
    d = df[ok].copy()
    d["lr"] = np.log2(d["rProcessedSignal"] / d["gProcessedSignal"])
    d["lr"] -= d["lr"].median()
    g = d.groupby("GeneName")["lr"].mean()
    per[k] = g
    print(f"GSM1410{k}: {len(df)} features, {ok.sum()} usable, {len(g)} genes; SD of centred log2 ratio {g.std():.3f}")

for a, b, t in (("577", "578", "10 min"), ("579", "580", "30 min")):
    common = per[a].index.intersection(per[b].index)
    r = np.corrcoef(per[a].loc[common], per[b].loc[common])[0, 1]
    # strongly varying genes only (top 10% by mean absolute ratio), as a descriptive companion
    m = (per[a].loc[common].abs() + per[b].loc[common].abs()) / 2
    top = m.sort_values().index[-len(m) // 10:]
    r_top = np.corrcoef(per[a].loc[top], per[b].loc[top])[0, 1]
    print(f"{t}: genes {len(common)}; Pearson r of log2(Cy5/Cy3) between GSM1410{a} and GSM1410{b} = {r:.3f} "
          f"(top 10% most variable genes: {r_top:.3f})")
# same-dye-orientation pairs across time (both rep1 arrays: Cy5 = lower under GEO) as a reference
common = per["577"].index.intersection(per["579"].index)
print(f"reference, rep1 arrays at 10 and 30 min (same dye orientation under GEO): r = "
      f"{np.corrcoef(per['577'].loc[common], per['579'].loc[common])[0, 1]:.3f}")
common = per["578"].index.intersection(per["580"].index)
print(f"reference, rep2 arrays at 10 and 30 min: r = {np.corrcoef(per['578'].loc[common], per['580'].loc[common])[0, 1]:.3f}")
