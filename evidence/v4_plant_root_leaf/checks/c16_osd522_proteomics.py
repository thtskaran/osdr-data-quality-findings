"""C16: organ test for OSD-522, the only other Arabidopsis study on disk whose tables span two organs (as separate
proteomics reports for roots and shoots; its RNA-seq table holds shoots only).
Within each report: abundance percentile rank of photosynthesis proteins (Rubisco small chain, LHC chlorophyll a-b
binding proteins, Rubisco activase, PsbO) and of root markers present (by gene name). Shoots should rank
photosynthesis proteins near the top; roots much lower.
Also prints the RNA-seq run sheet's organ field.
Usage: scripts/pyrun.sh <this> <data/OSD-522 dir>
"""
import sys, glob, os, re
import numpy as np, pandas as pd
d = sys.argv[1]
pat = {"Rubisco small chain": r"Ribulose bisphosphate carboxylase small", "LHC a-b binding": r"Chlorophyll a-b binding",
       "Rubisco activase": r"Ribulose bisphosphate carboxylase/oxygenase activase", "PsbO": r"Oxygen-evolving enhancer protein 1",
       "Rubisco large chain": r"Ribulose bisphosphate carboxylase large"}
root_gn = ["PRP3", "COBL9", "EXPA7", "LRX1", "CASP1", "PHT1-1", "RHD2", "IRT1", "PER", "PIP2-7"]
for f in sorted(glob.glob(f"{d}/GLDS-522_proteomics_GO_*_Report_*_Proteins.csv")):
    t = pd.read_csv(f, usecols=lambda c: c in ("Description",) or c.startswith("Normalized_abundance"))
    ab = t.filter(like="Normalized_abundance").mean(axis=1)
    pct = ab.rank(pct=True) * 100
    print(f"\n{os.path.basename(f)}: {len(t)} proteins")
    for k, p in pat.items():
        m = t.Description.str.contains(p, regex=True, na=False)
        if m.any():
            print(f"  {k:22s} n={m.sum():3d}  median abundance percentile {np.median(pct[m]):5.1f}  max {pct[m].max():5.1f}")
        else:
            print(f"  {k:22s} not detected")
    gn = t.Description.str.extract(r"GN=(\S+)")[0]
    for g in root_gn:
        m = gn.str.upper() == g
        if m.any(): print(f"  root marker {g:8s} percentile {pct[m].max():5.1f}")
rs = glob.glob(f"{d}/*runsheet*.csv")
if rs:
    r = pd.read_csv(rs[0])
    cols = [c for c in r.columns if re.search(r"organ|tissue|Organism Part|Sample Name", c, re.I)]
    print("\nRNA-seq run sheet organ-related columns:", cols)
    print(r[cols].drop_duplicates().to_string())

# share of total normalised abundance from photosynthesis proteins (Rubisco ~ up to half of soluble leaf protein)
print("\nShare of summed normalised abundance (all channels) from photosynthesis proteins:")
ph = r"Ribulose bisphosphate carboxylase|Chlorophyll a-b binding|Photosystem I|Photosystem II|Oxygen-evolving enhancer|Cytochrome b6-f|ATP synthase subunit (alpha|beta), chloroplastic|Plastocyanin|Ferredoxin--NADP"
for f in sorted(glob.glob(f"{d}/GLDS-522_proteomics_GO_*_Report_*_Proteins.csv")):
    t = pd.read_csv(f, usecols=lambda c: c in ("Description",) or c.startswith("Normalized_abundance"))
    ab = t.filter(like="Normalized_abundance")
    m = t.Description.str.contains(ph, regex=True, na=False)
    share = ab[m].sum() / ab.sum() * 100
    print(f"  {os.path.basename(f):60s} photosynthesis proteins n={m.sum():3d}; share per channel: {', '.join(f'{x:.1f}%' for x in share)}")
