"""Convert Bioconductor probe annotation .rda to csv (probeset, x, y). Usage: rda_to_csv.py in.rda out.csv"""
import sys; sys.path.append("<project>/external/verification/x1_sex_second_check/pylib")
import pyreadr
r = pyreadr.read_r(sys.argv[1])
k = list(r.keys())[0]; d = r[k]
print(k, d.shape, list(d.columns))
d[[c for c in d.columns if c in ("Probe.Set.Name","x","y")]].to_csv(sys.argv[2], index=False)
