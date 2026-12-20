"""G2 (OSD-531): which channel carries the lower flank? Follows checks/G2_preregistration.md.

Reads NASA's four raw Agilent Feature Extraction files (downloaded 2026-12-19 from the OSDR file service into
downloads; untrusted data, parsed as text only).
In Agilent FE output g = green = Cy3, r = red = Cy5.
"""
import gzip, io, sys
import numpy as np
import pandas as pd
from scipy import stats

RAW = "downloads/"
ARRAYS = {  # GEO channel records: ch1 = Cy5, ch2 = Cy3
    "GSM1410577": ("GLDS-531_microarray_GSM1410577_up_vs_low-10_rep1.txt.gz", "10 min", "Lower", "Upper"),
    "GSM1410578": ("GLDS-531_microarray_GSM1410578_up_vs_low-10_rep2.txt.gz", "10 min", "Upper", "Lower"),
    "GSM1410579": ("GLDS-531_microarray_GSM1410579_up_vs_low-30_rep1.txt.gz", "30 min", "Lower", "Upper"),
    "GSM1410580": ("GLDS-531_microarray_GSM1410580_up_vs_low-30_rep2.txt.gz", "30 min", "Upper", "Lower"),
}
AUX = {"IAA1": "AT4G14560", "IAA2": "AT3G23030", "IAA3": "AT1G04240", "IAA5": "AT1G15580", "IAA19": "AT3G15540",
       "IAA29": "AT4G32280", "SAUR9": "AT4G36110", "SAUR15": "AT4G38850", "SAUR19": "AT5G18010",
       "SAUR20": "AT5G18020", "SAUR21": "AT5G18030", "SAUR22": "AT5G18050", "SAUR23": "AT5G18060",
       "SAUR24": "AT5G18080", "GH3.1": "AT2G14960", "GH3.3": "AT2G23170", "GH3.5": "AT4G27260",
       "GH3.6": "AT5G54510", "LBD16": "AT2G42430", "LBD29": "AT3G58190", "ACS4": "AT2G22810"}
HK = {"ACT2": "AT3G18780", "ACT8": "AT1G49240", "UBQ10": "AT4G05320", "GAPC1": "AT3G04120", "EF1A": "AT5G60390",
      "PP2AA3": "AT1G13320", "TUB4": "AT5G44340", "PEX4": "AT5G25760"}


def read_fe(path):
    with gzip.open(path, "rt", errors="replace") as f:
        lines = f.read().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith("FEATURES"))
    hdr = lines[i].split("\t")
    rows = [l.split("\t") for l in lines[i + 1:] if l.startswith("DATA")]
    df = pd.DataFrame(rows, columns=hdr[:len(rows[0])])
    for c in ("ControlType", "gIsWellAboveBG", "rIsWellAboveBG", "gIsSaturated", "rIsSaturated"):
        df[c] = df[c].astype(int)
    for c in ("gProcessedSignal", "rProcessedSignal", "LogRatio"):
        df[c] = df[c].astype(float)
    df["AGI"] = df["GeneName"].str.upper().str.extract(r"^(AT[1-5CM]G\d{5})", expand=False)
    return df


per_array = {}
for gsm, (fn, tp, cy5, cy3) in ARRAYS.items():
    df = read_fe(RAW + fn)
    df = df[df.ControlType == 0].copy()
    ok = (df.gProcessedSignal > 0) & (df.rProcessedSignal > 0)
    df = df[ok]
    df["m"] = np.log2(df.rProcessedSignal / df.gProcessedSignal)          # log2(Cy5/Cy3)
    # FE's LogRatio is log10(r/g): confirm orientation
    agree = np.corrcoef(df["m"], df["LogRatio"] / np.log10(2))[0, 1]
    df["m"] -= df["m"].median()
    df["det"] = (df.gIsWellAboveBG == 1) & (df.rIsWellAboveBG == 1)
    per_array[gsm] = df
    print(f"{gsm} ({tp}; GEO Cy5={cy5}, Cy3={cy3}): non-control features {len(df)}, detected in both channels "
          f"{int(df.det.sum())}; corr(log2(r/g), FE LogRatio) = {agree:.4f}")


def gene_table(genes):
    out = {}
    for name, agi in genes.items():
        row = {}
        detected_any = False
        for gsm, df in per_array.items():
            sub = df[df.AGI == agi]
            row[gsm] = sub["m"].mean() if len(sub) else np.nan
            detected_any |= bool(sub.det.any())
            row["nprobe"] = len(sub)
        row["detected"] = detected_any
        out[name] = row
    return pd.DataFrame(out).T


print("\nlog2(Cy5/Cy3), median-centred, mean over probes; expected sign under GEO's records: "
      "+ on 577 and 579 (Cy5 = lower), - on 578 and 580 (Cy5 = upper)")
aux = gene_table(AUX)
hk = gene_table(HK)
pd.set_option("display.width", 200)
print("\nAuxin-responsive set:")
print(aux.to_string(float_format=lambda v: f"{v:+.2f}"))
print("\nHousekeeping set:")
print(hk.to_string(float_format=lambda v: f"{v:+.2f}"))

use = aux[(aux.detected == True) & aux[list(ARRAYS)].notna().all(axis=1)]
hk_use = hk[(hk.detected == True) & hk[list(ARRAYS)].notna().all(axis=1)]
print(f"\nGenes used (on all 4 arrays and detected in both channels on at least one array): auxin {len(use)}, "
      f"housekeeping {len(hk_use)}")
for gsm in ARRAYS:
    a = use[gsm].astype(float)
    h = hk_use[gsm].astype(float)
    print(f"  {gsm}: auxin median {a.median():+.2f} (positive {int((a > 0).sum())}/{len(a)}); "
          f"housekeeping median {h.median():+.2f} (positive {int((h > 0).sum())}/{len(h)})")

print("\nDye-swap-corrected flank effect, (rep1 - rep2)/2 = log2(lower/upper) under GEO's records:")
for tp, (r1, r2) in {"10 min": ("GSM1410577", "GSM1410578"), "30 min": ("GSM1410579", "GSM1410580")}.items():
    fa = (use[r1].astype(float) - use[r2].astype(float)) / 2
    fh = (hk_use[r1].astype(float) - hk_use[r2].astype(float)) / 2
    k = int((fa > 0).sum())
    sp = stats.binomtest(k, len(fa), 0.5, alternative="greater").pvalue
    print(f"  {tp}: auxin set median {fa.median():+.2f}, {k}/{len(fa)} positive, one-sided sign test p = {sp:.2g}; "
          f"housekeeping median {fh.median():+.2f}, {int((fh > 0).sum())}/{len(fh)} positive")
    print("     per gene:", ", ".join(f"{g} {v:+.2f}" for g, v in fa.sort_values(ascending=False).items()))
    # rep1 and rep2 opposite in sign?
    opp = int((np.sign(use[r1].astype(float)) == -np.sign(use[r2].astype(float))).sum())
    print(f"     genes whose sign flips between the two dye orientations: {opp}/{len(use)}")

# Genome-wide: correlation between the two dye orientations. A true two-flank contrast plus dye swap gives a
# negative component; gene-specific dye bias gives a positive one. Restrict to features detected on both arrays.
print("\nGenome-wide correlation of log2(Cy5/Cy3) between dye-swapped arrays (features detected on both):")
for tp, (r1, r2) in {"10 min": ("GSM1410577", "GSM1410578"), "30 min": ("GSM1410579", "GSM1410580")}.items():
    a = per_array[r1].set_index("FeatureNum")
    b = per_array[r2].set_index("FeatureNum")
    idx = a.index[a.det].intersection(b.index[b.det])
    r = np.corrcoef(a.loc[idx, "m"], b.loc[idx, "m"])[0, 1]
    print(f"  {tp}: n = {len(idx)}, Pearson r = {r:+.3f}")
    # top features by dye-swap-corrected flank effect
    f = (a.loc[idx, "m"] - b.loc[idx, "m"]) / 2
    top = f.sort_values(ascending=False).head(15)
    print("   top 15 features higher on GEO's lower flank:",
          ", ".join(f"{a.loc[i, 'GeneName']}({a.loc[i, 'Description'][:30].strip()}) {v:+.2f}" for i, v in top.items()))
    bot = f.sort_values().head(8)
    print("   top 8 features higher on GEO's upper flank:",
          ", ".join(f"{a.loc[i, 'GeneName']}({a.loc[i, 'Description'][:30].strip()}) {v:+.2f}" for i, v in bot.items()))

# ---- Consequence: treat the eight channels as eight samples (as a user of NASA's sample table would) and
# compare "lower" with "upper" by single-channel log2 signal, under NASA's labels and under GEO's labels.
print("\nSingle-channel analysis (each channel's log2 processed signal, median-centred per channel):")
NASA_LAB = {("GSM1410577", "r"): "Lower", ("GSM1410577", "g"): "Lower", ("GSM1410578", "r"): "Upper",
            ("GSM1410578", "g"): "Upper", ("GSM1410579", "r"): "Lower", ("GSM1410579", "g"): "Lower",
            ("GSM1410580", "r"): "Upper", ("GSM1410580", "g"): "Upper"}
GEO_LAB = {(g, "r"): v[2] for g, v in ARRAYS.items()}
GEO_LAB.update({(g, "g"): v[3] for g, v in ARRAYS.items()})
chan = {}
for gsm, df in per_array.items():
    for ch, col in (("r", "rProcessedSignal"), ("g", "gProcessedSignal")):
        s = np.log2(df.groupby("AGI")[col].mean())
        chan[(gsm, ch)] = s - s.median()
C = pd.DataFrame(chan)
for tp, arrs in {"30 min": ("GSM1410579", "GSM1410580"), "10 min": ("GSM1410577", "GSM1410578")}.items():
    cols = [c for c in C.columns if c[0] in arrs]
    for name, lab in (("NASA labels", NASA_LAB), ("GEO labels", GEO_LAB)):
        low = [c for c in cols if lab[c] == "Lower"]
        up = [c for c in cols if lab[c] == "Upper"]
        eff = C.loc[list(use.index.map(lambda g: AUX[g])), low].mean(axis=1) - \
              C.loc[list(use.index.map(lambda g: AUX[g])), up].mean(axis=1)
        print(f"  {tp}, {name}: 'Lower' = {low}, 'Upper' = {up}")
        print(f"      auxin set lower-minus-upper: median {eff.median():+.2f}, positive {int((eff > 0).sum())}/{len(eff)}; "
              f"IAA5 {eff[AUX['IAA5']]:+.2f}, SAUR15 {eff[AUX['SAUR15']]:+.2f}")
