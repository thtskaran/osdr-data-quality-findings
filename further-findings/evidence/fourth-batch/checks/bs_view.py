import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive_compare_lib import *
n = int(sys.argv[1])
d = parse_bs(f"{GEO}/biosample_OSD-{n}.xml")
S, A = load_study(n); idx = sample_index(S)
sacc = {}
for sn, lst in idx.items():
    for f, h, r in lst:
        for c, v in ident_cells(h, r, "sample"):
            for a_ in accs(v): sacc.setdefault(a_, set()).add(sn)
aacc = {}
for af, ah, ab in A:
    sc = col(ah, "Sample Name")
    for r in ab:
        for c, v in ident_cells(ah, r, "assay"):
            for a_ in accs(v): aacc.setdefault(a_, set()).add(r[sc[0]])
for a_ in sorted(d):
    print(a_, "| sample table:", ";".join(sorted(sacc.get(a_, [])))[:48], "| assay table:", ";".join(sorted(aacc.get(a_, [])))[:48], "| archive:", " ; ".join(d[a_])[:int(sys.argv[2]) if len(sys.argv)>2 else 150])
