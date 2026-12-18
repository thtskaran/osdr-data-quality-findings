"""C11: corroborate the flight/ground identity of the OSD-217 sample blocks with an external spaceflight study
from the same laboratory and hardware generation: OSD-427 (wild-type Col-0 leaves and roots, flight vs ground;
its organ labels pass the organ test in C07). Compare per-gene log2 fold changes (flight - ground).
OSD-217 blocks (by GSM): A=794-796 (root), B=797-799 (leaf), C=800-802 (root), D=803-805 (leaf).
Corrected identity (from C03): A=GC root, B=GC leaf, C=FT root, D=FT leaf.
Usage: scripts/pyrun.sh <this> <project root>
"""
import sys
import numpy as np, pandas as pd
from scipy.stats import spearmanr
r = sys.argv[1]
a = pd.read_csv(f"{r}/data/OSD-217/GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
b = pd.read_csv(f"{r}/data/OSD-427/GLDS-427_rna_seq_RSEM_Unnormalized_Counts.csv", index_col=0)
b.index = b.index.str.upper()
lc = lambda t: np.log2(t / t.sum() * 1e6 + 1)
A, B = lc(a), lc(b)
blk = {k: [c for c in a.columns if any(g in c for g in v)] for k, v in
       {"A": ["GSM2516794", "GSM2516795", "GSM2516796"], "B": ["GSM2516797", "GSM2516798", "GSM2516799"],
        "C": ["GSM2516800", "GSM2516801", "GSM2516802"], "D": ["GSM2516803", "GSM2516804", "GSM2516805"]}.items()}
if not blk["A"]:  # NASA column names carry labels, not GSMs: map by position (verified in C01/C10)
    cols = list(a.columns); blk = {"A": cols[0:3], "B": cols[3:6], "C": cols[6:9], "D": cols[9:12]}
print("Blocks:", blk)
ext = {"leaf": (["GSM3331071", "GSM3331072", "GSM3331073", "GSM3331074"], ["GSM3331079", "GSM3331080", "GSM3331081", "GSM3331082"]),
       "root": (["GSM3331075", "GSM3331076", "GSM3331077", "GSM3331078"], ["GSM3331083", "GSM3331084", "GSM3331085", "GSM3331086"])}
for organ, (blkFT, blkGC, ) in {"leaf": ("D", "B"), "root": ("C", "A")}.items():
    fl, gc = ext[organ]
    e = B[fl].mean(axis=1) - B[gc].mean(axis=1)
    o = A[blk[blkFT]].mean(axis=1) - A[blk[blkGC]].mean(axis=1)
    genes = e.index.intersection(o.index)
    expr = genes[((A.loc[genes, blk[blkFT] + blk[blkGC]].mean(axis=1) > 3) & (B.loc[genes, fl + gc].mean(axis=1) > 3)).values]
    e, o = e[expr], o[expr]
    top = e.abs().sort_values(ascending=False).index[:300]
    print(f"\n{organ}: OSD-217 (block {blkFT} - block {blkGC}) vs OSD-427 WT {organ} (flight - ground); {len(expr)} expressed genes")
    print(f"  Spearman all genes: {spearmanr(o, e)[0]:+.3f};  top 300 OSD-427 responders: {spearmanr(o[top], e[top])[0]:+.3f}; "
          f"sign agreement on top 300: {(np.sign(o[top]) == np.sign(e[top])).mean()*100:.1f}%")
# the alternative orientations within the organ-consistent pairing
print("\nIf the flight labels inside an organ pair were the other way round, every coefficient above changes sign.")

# null: replicate-versus-replicate differences inside one block should not correlate with the external flight effect
print("\nNull (within-block replicate differences vs OSD-427 flight effect, same genes rule):")
for organ, blocks in {"leaf": ("D", "B"), "root": ("C", "A")}.items():
    fl, gc = ext[organ]; e_all = B[fl].mean(axis=1) - B[gc].mean(axis=1)
    for bk in blocks:
        c = blk[bk]
        for i, j in [(0, 1), (0, 2), (1, 2)]:
            o = A[c[i]] - A[c[j]]
            g = e_all.index.intersection(o.index)
            g = g[((A.loc[g, c].mean(axis=1) > 3) & (B.loc[g, fl + gc].mean(axis=1) > 3)).values]
            top = e_all[g].abs().sort_values(ascending=False).index[:300]
            print(f"  {organ} block {bk} rep{i+1}-rep{j+1}: Spearman all {spearmanr(o[g], e_all[g])[0]:+.3f}, top300 {spearmanr(o[top], e_all[top])[0]:+.3f}")
