"""TP03: OSD-510 (gamma-irradiation time course). NASA's mock samples carry no time; NASA's contrasts compare
irradiated-at-time-t with all 12 mocks of the genotype. Paper: time-matched mocks.
Mode 'meta': is the mock time recoverable from NASA's own record and from GEO?
Mode 'de GENO': DESeq2 (pydeseq2) on NASA's RSEM counts, all 48 samples, two designs:
   pooled  = NASA's grouping (irradiated x time x genotype; mocks pooled per genotype)  -> validation against NASA's table
   matched = mocks split by their time (from Source Name / GEO)
 and count genes at padj < 0.05 for irradiated-at-t v mock, for every t, genotype GENO."""
import os
import re
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_de import read_table, n_sig

D = "data/OSD-510/"
rs = pd.read_csv(D + "GLDS-510_rna_seq_bulkRNASeq_v2_runsheet.csv")
TCODE = {"20min": 20, "1h30min": 90, "3h": 180, "6h": 360, "12h": 720, "24h": 1440}


def parse(src):
    m = re.match(r"gIR_vs_mock_DREMmodel_(wt|sog1-1)_rep(\d)_(\w+?)_([+-])y$", src)
    return m.group(1), int(m.group(2)), TCODE[m.group(3)], m.group(4)


rs["geno"], rs["rep"], rs["t_from_name"], rs["ir"] = zip(*rs["Source Name"].map(parse))
MODE = sys.argv[1]

if MODE == "meta":
    fv = "Factor Value[Time of Sample Collection After Treatment]"
    print("Runsheet rows:", len(rs))
    print(pd.crosstab([rs["Factor Value[Ionizing Radiation]"], rs["Factor Value[Genotype]"]], rs[fv]).to_string())
    irr = rs[rs.ir == "+"]
    ok = (irr[fv].str.replace(" minute", "").astype(int) == irr.t_from_name).all()
    print("\nIrradiated rows: time in Source Name equals NASA's time factor for all %d rows: %s" % (len(irr), ok))
    mock = rs[rs.ir == "-"]
    print("Mock rows: %d; NASA time factor values: %s" % (len(mock), sorted(mock[fv].unique())))
    print("Mock rows: times recoverable from NASA's own Source Name:", sorted(mock.t_from_name.value_counts().to_dict().items()))
    # GEO characteristics 'time after ir' for every sample
    geo = open("downloads/GSE112531_all.txt").read().split("^SAMPLE = ")[1:]
    g = {}
    for blk in geo:
        gsm = blk.split("\n", 1)[0].strip()
        t = re.search(r"time after ir: (\S+)", blk).group(1)
        tr = re.search(r"treatment: ([^\n]+)", blk).group(1)
        g[gsm] = (TCODE[t], tr)
    mock = mock.assign(geo_time=mock["Sample Name"].map(lambda s: g[s][0]), geo_treat=mock["Sample Name"].map(lambda s: g[s][1]))
    print("GEO 'time after ir' equals time in NASA's Source Name for all %d mock rows: %s" % (
        len(mock), bool((mock.geo_time == mock.t_from_name).all())))
    print("GEO treatment for these rows:", mock.geo_treat.unique())
    st = pd.read_csv(D + "GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv", index_col=0)
    print("\nNASA SampleTable groups and sizes:")
    print(st["condition"].value_counts().to_string())

if MODE == "de":
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    import lib_de
    GENO = sys.argv[2]  # 'wt' or 'sog1-1'
    raw = read_table(D + "GLDS-510_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
    s = rs.set_index("Sample Name")
    raw = raw[s.index].round().astype(int)
    raw = raw[raw.sum(axis=1) > 0]
    g = s.geno.str.replace("-", "")
    pooled = np.where(s.ir == "+", "IR" + s.t_from_name.astype(str) + g, "mock" + g)
    matched = np.where(s.ir == "+", "IR" + s.t_from_name.astype(str) + g, "mock" + s.t_from_name.astype(str) + g)
    gname = {"wt": "Wild Type", "sog1-1": "sog1-1"}[GENO]
    gk = GENO.replace("-", "")
    cols = ["TAIR"]
    for t in TCODE.values():
        c = "(Cobalt-60 gamma radiation & %d minute & %s)v(non-irradiated & Not Applicable & %s)" % (t, gname, gname)
        cols += ["Log2fc_" + c, "Adj.p.value_" + c]
    nasa = pd.read_csv(D + "GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv", index_col=0, usecols=cols)
    res = {}
    for design, lab in [("pooled", pooled), ("matched", matched)]:
        meta = pd.DataFrame({"condition": lab}, index=raw.columns)
        dds = DeseqDataSet(counts=raw.T, metadata=meta, design="~condition", quiet=True, n_cpus=lib_de.NCPU)
        dds.deseq2()
        for t in TCODE.values():
            ref = "mock" + gk if design == "pooled" else "mock%d%s" % (t, gk)
            stt = DeseqStats(dds, contrast=["condition", "IR%d%s" % (t, gk), ref], quiet=True, n_cpus=lib_de.NCPU)
            stt.summary()
            res[(design, t)] = stt.results_df
        print("fitted design:", design, flush=True)
    print("\nGenotype %s: irradiated at time t against mock; genes with padj < 0.05 (and with |log2FC| >= 1)" % GENO)
    print("%6s | %22s | %26s | %26s | %9s | %s" % ("t(min)", "NASA's table (pooled)", "ours, pooled (validation)",
                                                   "ours, time-matched mocks", "r(lfc)", "sig pooled-only / matched-only / both"))
    for t in TCODE.values():
        c = "(Cobalt-60 gamma radiation & %d minute & %s)v(non-irradiated & Not Applicable & %s)" % (t, gname, gname)
        nl, npj = nasa["Log2fc_" + c], nasa["Adj.p.value_" + c]
        p, m = res[("pooled", t)], res[("matched", t)]
        j = p[["log2FoldChange"]].join(nl.rename("nasa"), how="inner").dropna()
        rv = np.corrcoef(j.iloc[:, 0], j.iloc[:, 1])[0, 1]
        jm = p[["log2FoldChange"]].join(m[["log2FoldChange"]], lsuffix="_p", rsuffix="_m").dropna()
        rpm = np.corrcoef(jm.iloc[:, 0], jm.iloc[:, 1])[0, 1]
        sp, sm = set(p.index[p.padj < 0.05]), set(m.index[m.padj < 0.05])
        print("%6d | %10d (%9d) | %8d (%6d) r=%.3f | %12d (%11d) | %9.3f | %d / %d / %d" % (
            t, int((npj < 0.05).sum()), int(((npj < 0.05) & (nl.abs() >= 1)).sum()),
            n_sig(p), n_sig(p, lfc_col="log2FoldChange", lfc_min=1), rv,
            n_sig(m), n_sig(m, lfc_col="log2FoldChange", lfc_min=1), rpm, len(sp - sm), len(sm - sp), len(sp & sm)))
    # how much do mocks differ by time? mocks at 24 h v mocks at 20 min, from the matched fit
    meta = pd.DataFrame({"condition": matched}, index=raw.columns)
    dds = DeseqDataSet(counts=raw.T, metadata=meta, design="~condition", quiet=True, n_cpus=lib_de.NCPU)
    dds.deseq2()
    print("\nMock against mock (same genotype %s), matched fit:" % GENO)
    for a, b in [(1440, 20), (720, 20), (180, 20), (90, 20), (1440, 180)]:
        stt = DeseqStats(dds, contrast=["condition", "mock%d%s" % (a, gk), "mock%d%s" % (b, gk)], quiet=True, n_cpus=lib_de.NCPU)
        stt.summary()
        r = stt.results_df
        print("  mock %4d min v mock %3d min: padj<0.05: %d ; and |log2FC|>=1: %d" % (
            a, b, n_sig(r), n_sig(r, lfc_col="log2FoldChange", lfc_min=1)))
