"""D3 check 03: OSD-510. Pre-registered before running (../stated-before-running.md).
(1) Are the mocks structured by collection time? True time pairing of the 12 mocks of a genotype against all
10,395 perfect pairings (mean within-pair 1-r, 2,000 most variable genes of the 12 mocks).
(2) Is each irradiated pair nearest to the mocks of its own time? (rank of matched mock pair among 6.)
(3) Irradiated at t v pooled mocks (12) v matched mocks (2) v each other-time mock pair (2; power control), M1.
(4) M2 at 20 min and 24 h. NASA's published counts beside. Times from NASA's own Source Names.
"""
import sys, itertools, re
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

D = "data/OSD-510/"
cnt = d_lib.read_counts(D + "GLDS-510_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
rs = pd.read_csv(D + "GLDS-510_rna_seq_bulkRNASeq_v2_runsheet.csv")
TMAP = {"20min": 20, "1h30min": 90, "3h": 180, "6h": 360, "12h": 720, "24h": 1440}
info = {}
for _, r in rs.iterrows():
    m = re.search(r"DREMmodel_(wt|sog1-1)_rep(\d)_(\w+?)_([+-])y", r["Source Name"])
    info[r["Sample Name"]] = (m.group(1), int(m.group(2)), TMAP[m.group(3)], "IR" if m.group(4) == "+" else "mock",
                              r["Factor Value[Time of Sample Collection After Treatment]"], r["Factor Value[Ionizing Radiation]"])
# consistency: irradiated rows' factor time equals Source Name time; mocks' factor
bad = [s for s, v in info.items() if v[3] == "IR" and str(v[2]) not in str(v[4])]
print("irradiated rows whose factor time disagrees with Source Name:", bad)
print("mock rows' time factor values:", sorted(set(str(v[4]) for v in info.values() if v[3] == "mock")))
print("mock rows' radiation factor values:", sorted(set(str(v[5]) for v in info.values() if v[3] == "mock")))

de = pd.read_csv(D + "GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv",
                 usecols=lambda c: c.startswith("Adj.p.value_"))
ctr = pd.read_csv(D + "GLDS-510_rna_seq_contrasts_GLbulkRNAseq.csv", index_col=0)
inv = [c for c in ctr.columns if "non-irradiated" in c]
print(f"\nNASA contrasts: {ctr.shape[1]} columns; {len(inv)} involve a pooled mock group "
      f"({len([c for c in inv if c.count('non-irradiated') == 2])} of them mock v mock)")

times = sorted(TMAP.values())
for geno in ("wt", "sog1-1"):
    mocks = {t: sorted(s for s, v in info.items() if v[0] == geno and v[3] == "mock" and v[2] == t) for t in times}
    irr = {t: sorted(s for s, v in info.items() if v[0] == geno and v[3] == "IR" and v[2] == t) for t in times}
    allm = sum(mocks.values(), [])
    print(f"\n===== genotype {geno}: mocks {len(allm)}, irradiated {sum(len(v) for v in irr.values())}")
    # (1) pairing test
    lc = d_lib.top_var_logcpm(cnt, allm, 2000)
    d = 1 - np.corrcoef(lc.to_numpy().T)
    idx = {s: i for i, s in enumerate(allm)}
    true_pairs = [(idx[mocks[t][0]], idx[mocks[t][1]]) for t in times]
    true_stat = np.mean([d[a, b] for a, b in true_pairs])

    def matchings(items):
        if not items:
            yield []
            return
        a = items[0]
        for i in range(1, len(items)):
            b = items[i]
            rest = items[1:i] + items[i + 1:]
            for m in matchings(rest):
                yield [(a, b)] + m
    stats_all = [np.mean([d[a, b] for a, b in m]) for m in matchings(list(range(12)))]
    rank = 1 + sum(s < true_stat - 1e-15 for s in stats_all)
    print(f"(1) true time pairing: mean within-pair distance {true_stat:.5f}; rank {rank} of {len(stats_all)} "
          f"(p = {rank / len(stats_all):.5f}); median over all pairings {np.median(stats_all):.5f}")
    # (2) nearest mock pair for each irradiated pair (centroid distance on the 2,000 genes of all 24 samples)
    both = allm + sum(irr.values(), [])
    lc2 = d_lib.top_var_logcpm(cnt, both, 2000)
    cen = {("mock", t): lc2[mocks[t]].mean(axis=1) for t in times}
    print("(2) irradiated pair: rank of its own-time mock pair among the 6 mock pairs (1 = nearest)")
    for t in times:
        ci = lc2[irr[t]].mean(axis=1)
        dist = {tt: float(np.sqrt(((ci - cen[("mock", tt)]) ** 2).sum())) for tt in times}
        order = sorted(times, key=lambda tt: dist[tt])
        print(f"    IR {t:5d} min: own-time rank {order.index(t) + 1}; nearest mock time {order[0]}; distances "
              + ", ".join(f"{tt}:{dist[tt]:.1f}" for tt in times))
    # (3) M1 effects
    print("(3) IR at t v mocks, M1 genes FDR<0.05 (|lfc|>=1); r = log2FC correlation with the pooled result")
    for t in times:
        pooled = d_lib.m1(cnt, allm, irr[t], return_table=True)
        matched = d_lib.m1(cnt, mocks[t], irr[t], return_table=True)
        def rr(x):
            c = pooled["table"].index.intersection(x["table"].index)
            return np.corrcoef(pooled["table"].loc[c, "lfc"], x["table"].loc[c, "lfc"])[0, 1]
        others = []
        for tt in times:
            if tt == t:
                continue
            o = d_lib.m1(cnt, mocks[tt], irr[t], return_table=True)
            others.append((tt, o["fdr05"], rr(o)))
        G = "Wild Type" if geno == "wt" else "sog1-1"
        name = f"Adj.p.value_(Cobalt-60 gamma radiation & {t} minute & {G})v(non-irradiated & Not Applicable & {G})"
        nasa_n = [int((de[name] < 0.05).sum())] if name in de.columns else ["missing"]
        print(f"    t={t:5d}: NASA {nasa_n[:1]}  pooled {pooled['fdr05']} ({pooled['fdr05_lfc1']})  "
              f"matched {matched['fdr05']} ({matched['fdr05_lfc1']}) r {rr(matched):.3f}  "
              f"other-time pairs {min(o[1] for o in others)}-{max(o[1] for o in others)} "
              f"(r {min(o[2] for o in others):.3f}-{max(o[2] for o in others):.3f}): "
              + ", ".join(f"{o[0]}:{o[1]}" for o in others), flush=True)
    # mock v mock across time
    m20 = d_lib.m1(cnt, mocks[20], mocks[180]); m24 = d_lib.m1(cnt, mocks[20], mocks[1440])
    print(f"    mock 180 v mock 20: {m20['fdr05']}; mock 1440 v mock 20: {m24['fdr05']}")
    # (4) M2 (run separately: argument 'm2')
    if "m2" not in sys.argv:
        continue
    print("(4) M2 two-group: IR at t v pooled 12 mocks / v matched 2 mocks")
    for t in (20, 1440):
        a = d_lib.m2(cnt, allm, irr[t]); b = d_lib.m2(cnt, mocks[t], irr[t])
        print(f"    t={t}: pooled {a['fdr05']} ({a['fdr05_lfc1']}); matched {b['fdr05']} ({b['fdr05_lfc1']})", flush=True)
