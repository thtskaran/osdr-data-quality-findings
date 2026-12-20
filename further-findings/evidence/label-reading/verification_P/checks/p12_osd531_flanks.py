"""OSD-531 (GSE58417, two-colour Agilent arrays of gravistimulated inflorescence stems, upper against lower flank):
which channel of each array holds the lower flank? Label-free test, decided before looking at the data:

After a stem is laid horizontal, auxin accumulates in the lower flank and early auxin-responsive transcripts rise
there within minutes (Aux/IAA and SAUR genes). Markers: IAA5 AT1G15580, IAA19 AT3G15540, IAA2 AT3G23030,
IAA1 AT4G14560, SAUR15 (SAUR-AC1) AT4G38850, GH3.3 AT2G23170, IAA29 AT4G32280. Reference (should sit near 0):
ACT2 AT3G18780, UBQ10 AT4G05320, GAPC1 AT3G04120, EF1alpha AT5G60390, PP2A AT1G13320.
Statistic: per array, median over marker probes of log2(rProcessedSignal / gProcessedSignal) (r = Cy5, g = Cy3).
GEO's channel fields say Cy5 = lower flank on GSM1410577 and GSM1410579 (replicate 1) and Cy5 = upper flank on the
dye-swapped GSM1410578 and GSM1410580 (replicate 2). If GEO is right: marker median > 0 on 577 and 579, < 0 on 578
and 580, with the 30-min pair (579, 580) clearer than the 10-min pair. NASA's record gives both channels of every
array the same flank, so any consistent sign shows NASA's channel-2 labels cannot be right.
Reads the FEATURES block of the Agilent Feature Extraction text files (gzip) without executing anything.
python3 p12_osd531_flanks.py <dir with the four GLDS-531 files>"""
import sys, os, gzip
import numpy as np

markers = {"AT1G15580": "IAA5", "AT3G15540": "IAA19", "AT3G23030": "IAA2", "AT4G14560": "IAA1",
           "AT4G38850": "SAUR15", "AT2G23170": "GH3.3", "AT4G32280": "IAA29"}
refs = {"AT3G18780": "ACT2", "AT4G05320": "UBQ10", "AT3G04120": "GAPC1", "AT5G60390": "EF1a", "AT1G13320": "PP2A"}


def read_features(path):
    with gzip.open(path, "rt", errors="replace") as fh:
        cols = None
        rows = []
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if parts[0] == "FEATURES":
                cols = parts
                continue
            if cols is not None and parts[0] == "DATA":
                rows.append(parts)
    return cols, rows


d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".txt.gz"):
        continue
    cols, rows = read_features(os.path.join(d, f))
    ci = {c: i for i, c in enumerate(cols)}
    need = ["accessions", "GeneName", "Description", "gProcessedSignal", "rProcessedSignal", "ControlType"]
    miss = [c for c in need if c not in ci]
    if miss:
        print(f, "missing columns", miss, "available:", cols[:40])
        continue
    out = {}
    allr = []
    for p in rows:
        if p[ci["ControlType"]] != "0":
            continue
        try:
            g = float(p[ci["gProcessedSignal"]]); r = float(p[ci["rProcessedSignal"]])
        except ValueError:
            continue
        if g <= 0 or r <= 0:
            continue
        lr = np.log2(r / g)
        allr.append(lr)
        names = (p[ci["accessions"]] + " " + p[ci["GeneName"]] + " " + p[ci["Description"]]).upper()
        for agi in list(markers) + list(refs):
            if agi in names:
                out.setdefault(agi, []).append(lr)
    m = [v for a in markers for v in out.get(a, [])]
    rr = [v for a in refs for v in out.get(a, [])]
    print(f"== {f}: features {len(allr)}, all-probe median log2(Cy5/Cy3) {np.median(allr):+.3f}")
    for a, n in markers.items():
        v = out.get(a, [])
        print(f"   marker {n:6s} {a}: probes {len(v)}, median {np.median(v):+.3f}" if v else f"   marker {n} {a}: no probe")
    for a, n in refs.items():
        v = out.get(a, [])
        print(f"   ref    {n:6s} {a}: probes {len(v)}, median {np.median(v):+.3f}" if v else f"   ref {n} {a}: no probe")
    print(f"   MARKER median {np.median(m):+.3f} (n={len(m)}); REFERENCE median {np.median(rr):+.3f} (n={len(rr)})")
