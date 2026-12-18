"""C15: are any archive runs duplicates of each other? Pairwise overlap of the first 2,000 mate-1 read sequences
(unique sequences) of the 36 OSD-217 runs, and of the full read-level marker profiles (per-gene counts).
Usage: scripts/pyrun.sh <this> <c09 out prefix> <c09 tsv>
"""
import sys, glob, os, json, itertools
import numpy as np, pandas as pd
pref = sys.argv[1]
fp = {}
for f in glob.glob(pref + ".SRR53*.first2000.txt"):
    run = os.path.basename(f).split(".")[2]
    fp[run] = set(open(f).read().split("\n"))
runs = sorted(fp)
ov = [(len(fp[a] & fp[b]), a, b) for a, b in itertools.combinations(runs, 2)]
ov.sort(reverse=True)
print("runs:", len(runs), " pairs:", len(ov))
print("largest overlaps (shared unique sequences among first 2,000):", ov[:5])
print("median overlap:", np.median([o[0] for o in ov]))
t = pd.read_csv(sys.argv[2], sep="\t")
t = t[t.file.str.startswith("SRR53")]
prof = pd.DataFrame({r.file.split(".")[0]: json.loads(r.genes) for _, r in t.iterrows()}).fillna(0)
prof = np.log2(prof / prof.sum() * 1e6 + 1)
c = prof.corr().to_numpy(copy=True)
np.fill_diagonal(c, np.nan)
print("\nmarker-profile correlation between runs: max", round(np.nanmax(c), 4), " (identical files would give 1.0)")
