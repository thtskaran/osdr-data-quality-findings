"""TP02: OSD-476 (Apollo regolith). Which samples are NASA's extra JSC-1A controls and the fourth Apollo 11
plant; which did the authors use; does including them change NASA's result?
Mode 'authors': identify the authors' groups from their own GEO spreadsheet (FPKM columns v logFC columns).
Mode 'nasa': NASA's DE table, and DESeq2 recomputation with NASA's and the paper's groupings.
Mode 'jsc': are the four extra JSC-1A plants (plates 5-8) different from the four used (plates 1-4)?"""
import itertools
import os
import random
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_de import read_table, welch_bh, deseq, n_sig

MODE = sys.argv[1]
D = "data/OSD-476/"
GEO = {  # GSM -> (NASA group, authors' plant code from GEO Sample_description)
    "GSM5691011": ("JSC", "P1J4JSC1"), "GSM5691015": ("JSC", "P2J4JSC1"), "GSM5691019": ("JSC", "P3J4JSC1"),
    "GSM5691023": ("JSC", "P4J4JSC1"), "GSM5691027": ("JSC", "P5J4JSC2"), "GSM5691028": ("JSC", "P6J4JSC2"),
    "GSM5691029": ("JSC", "P7J4JSC2"), "GSM5691030": ("JSC", "P8J4JSC2"),
    "GSM5691012": ("A11", "P1L12075"), "GSM5691016": ("A11", "P2L12076"), "GSM5691020": ("A11", "P3L12077"),
    "GSM5691024": ("A11", "P4L12078"),
    "GSM5691013": ("A12", "P1L2105"), "GSM5691017": ("A12", "P2L299"), "GSM5691021": ("A12", "P3L2106"),
    "GSM5691025": ("A12", "P4L2109"),
    "GSM5691014": ("A17", "P1L3159"), "GSM5691018": ("A17", "P2L3160"), "GSM5691022": ("A17", "P3L3161"),
    "GSM5691026": ("A17", "P4L3162"),
}
code2gsm = {v[1]: k for k, v in GEO.items()}
JSC1 = ["GSM5691011", "GSM5691015", "GSM5691019", "GSM5691023"]
JSC2 = ["GSM5691027", "GSM5691028", "GSM5691029", "GSM5691030"]
A11 = ["GSM5691012", "GSM5691016", "GSM5691020", "GSM5691024"]
A12 = ["GSM5691013", "GSM5691017", "GSM5691021", "GSM5691025"]
A17 = ["GSM5691014", "GSM5691018", "GSM5691022", "GSM5691026"]

st = pd.read_csv(D + "GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv", index_col=0)
print("NASA SampleTable group sizes:", st["condition"].value_counts().to_dict())
assert sorted(st.index[st.condition == "JSC.1A.lunar.simulant"]) == sorted(JSC1 + JSC2)
assert sorted(st.index[st.condition == "Apollo.11.regolith"]) == sorted(A11)

if MODE == "authors":
    import openpyxl
    f = "downloads/GSE188852_Ferl_Paul_Lunar-DiffExp-by-Apollo-Site_20211030.xlsx"
    ws = openpyxl.load_workbook(f, read_only=True, data_only=True)["Sheet1"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = list(rows[0])
    df = pd.DataFrame(rows[1:], columns=hdr)
    print("authors' by-site sheet: %d gene rows; per-sample columns:" % len(df), [h for h in hdr if h and h.startswith("P")])
    num = lambda c: pd.to_numeric(df[c], errors="coerce")
    fp = {c: num(c) for c in hdr if c and c.startswith("P") and c[1].isdigit()}
    eps = 0.5
    def score(subset_codes, ctrl_codes, target):
        a = np.mean([fp[c] for c in subset_codes], axis=0)
        b = np.mean([fp[c] for c in ctrl_codes], axis=0)
        x = np.log2((a + eps) / (b + eps))
        y = num(target).values
        ok = ~np.isnan(x) & ~np.isnan(y)
        return np.corrcoef(x[ok], y[ok])[0, 1], np.median(np.abs(x[ok] - y[ok])), ok.sum()
    jsc1 = [GEO[g][1] for g in JSC1]
    jsc8 = jsc1 + [GEO[g][1] for g in JSC2]
    for site, grp, col in [("Apollo 11", A11, "L1vsJSC1_logFC"), ("Apollo 12", A12, "L2vsJSC1_logFC"),
                           ("Apollo 17", A17, "L3vsJSC1_logFC")]:
        codes = [GEO[g][1] for g in grp]
        print("\n%s: authors' column %s; candidate sample sets (control = JSC plates 1-4 unless stated)" % (site, col))
        cands = [("all 4", codes)] + [("without " + c, [x for x in codes if x != c]) for c in codes]
        for name, sub in cands:
            r, mad, n = score(sub, jsc1, col)
            r8, mad8, _ = score(sub, jsc8, col)
            print("   %-22s r=%.4f  median|diff|=%.3f   | with all 8 JSC as control: r=%.4f median|diff|=%.3f  (n=%d genes)" % (
                name, r, mad, r8, mad8, n))
    # how many rows have a non-empty L1 q-value < 0.05 and |logFC| >= 1 (the paper's 465 for Apollo 11)
    for col, nm in [("L1vsJSC1", "A11"), ("L2vsJSC1", "A12"), ("L3vsJSC1", "A17")]:
        q = num(col + "_Qval"); lf = num(col + "_logFC")
        print("authors' sheet %s: rows with Q<0.05 and |logFC|>=1: %d" % (nm, int(((q < 0.05) & (lf.abs() >= 1)).sum())))

if MODE == "nasa":
    raw = read_table(D + "GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
    names = {"A11": "Apollo 11 regolith", "A12": "Apollo 12 regolith", "A17": "Apollo 17 regolith"}
    cols = []
    for s in names.values():
        c = "(%s)v(JSC-1A lunar simulant)" % s
        cols += ["Log2fc_" + c, "Adj.p.value_" + c]
    de = pd.read_csv(D + "GLDS-476_rna_seq_differential_expression_GLbulkRNAseq.csv", index_col=0,
                     usecols=["TAIR"] + cols)
    excl = sys.argv[2] if len(sys.argv) > 2 else None  # the A11 sample the authors left out (from mode 'authors')
    for k, s in names.items():
        c = "(%s)v(JSC-1A lunar simulant)" % s
        lf, pa = de["Log2fc_" + c], de["Adj.p.value_" + c]
        print("NASA DE table %s v JSC-1A (NASA groups, 4 v 8): Adj.p<0.05: %d ; and |log2FC|>=1: %d" % (
            k, int((pa < 0.05).sum()), int(((pa < 0.05) & (lf.abs() >= 1)).sum())))
    grp = {"A11": A11, "A12": A12, "A17": A17}
    sites = [sys.argv[3]] if len(sys.argv) > 3 else ["A11", "A12", "A17"]
    for k in sites:
        c = "(%s)v(JSC-1A lunar simulant)" % names[k]
        nasa = de[["Log2fc_" + c, "Adj.p.value_" + c]].copy()
        nasa.columns = ["nasa_lfc", "nasa_padj"]
        variants = [("NASA grouping: %s(4) v JSC(8)" % k, grp[k], JSC1 + JSC2),
                    ("%s(4) v JSC plates 1-4 only" % k, grp[k], JSC1)]
        if k == "A11" and excl:
            a3 = [g for g in A11 if g != excl]
            variants += [("paper grouping: A11(3, without %s) v JSC plates 1-4" % excl, a3, JSC1),
                         ("A11(3, without %s) v JSC(8)" % excl, a3, JSC1 + JSC2)]
        for name, a, b in variants:
            r = deseq(raw, a, b, "T", "C")
            line = "  %-58s padj<0.05: %5d ; and |log2FC|>=1: %5d" % (name, n_sig(r), n_sig(r, lfc_col="log2FoldChange", lfc_min=1))
            if name.startswith("NASA grouping"):
                j = r.join(nasa, how="inner")[["log2FoldChange", "nasa_lfc"]].dropna()
                both = len(set(r.index[r.padj < 0.05]) & set(nasa.index[nasa.nasa_padj < 0.05]))
                line += "   VALIDATION r(log2FC, NASA)=%.4f; significant in both=%d" % (
                    np.corrcoef(j.iloc[:, 0], j.iloc[:, 1])[0, 1], both)
            print(line)

if MODE == "jsc":
    raw = read_table(D + "GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
    norm = read_table(D + "GLDS-476_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")
    eight = JSC1 + JSC2
    L = np.log2(norm[eight][norm[eight].mean(axis=1) >= 10] + 1)
    cor = pd.DataFrame(np.corrcoef(L.T.values), index=eight, columns=eight)
    lab = {g: GEO[g][1] for g in eight}
    print("Pearson r between the eight JSC-1A plants, log2(norm+1), %d genes mean>=10:" % len(L))
    print(cor.rename(index=lab, columns=lab).round(4).to_string())
    w = lambda a, b: [cor.loc[x, y] for x in a for y in b if x != y]
    print("mean r within plates 1-4: %.4f ; within plates 5-8: %.4f ; between: %.4f" % (
        np.mean(w(JSC1, JSC1)), np.mean(w(JSC2, JSC2)), np.mean(w(JSC1, JSC2))))
    # every 4 v 4 split of the eight (35), Welch; plates 1-4 v 5-8 is one of them
    seen, res = set(), []
    for a in itertools.combinations(eight, 4):
        b = tuple(x for x in eight if x not in a)
        key = frozenset([frozenset(a), frozenset(b)])
        if key in seen:
            continue
        seen.add(key)
        res.append((sorted(a) == sorted(JSC1) or sorted(b) == sorted(JSC1), n_sig(welch_bh(norm, list(a), list(b)))))
    obs = [n for t, n in res if t][0]
    others = sorted(n for t, n in res if not t)
    print("Welch FDR<0.05, plates 1-4 v plates 5-8: %d genes; the other 34 splits: median %d, max %d" % (
        obs, int(np.median(others)), max(others)))
    r = deseq(raw, JSC2, JSC1, "P58", "P14")
    print("DESeq2 plates 5-8 v plates 1-4: padj<0.05: %d ; and |log2FC|>=1: %d" % (
        n_sig(r), n_sig(r, lfc_col="log2FoldChange", lfc_min=1)))
    random.seed(1)
    mixed = [k for k in seen if not any(sorted(x) == sorted(JSC1) for x in k)]
    for k in random.sample(mixed, 5):
        a, b = [list(x) for x in k]
        r = deseq(raw, a, b, "A", "B")
        print("DESeq2 mixed split %s | %s: padj<0.05: %d" % (
            " ".join(lab[x] for x in sorted(a)), " ".join(lab[x] for x in sorted(b)), n_sig(r)))
