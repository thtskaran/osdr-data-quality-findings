"""Reads the numbers used in the report's figures and key tables directly from NASA's files (17 Dec 2026 copy).
Independent of every checker's code. Output: figure_data.json beside this script."""
import json, re, glob, csv, os
import pandas as pd, numpy as np
OUT = {}
D = "data"

# --- OSD-217: one leaf gene and one root gene, raw counts, per NASA column
df = pd.read_csv(f"{D}/OSD-217/GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
OUT["osd217"] = {"columns": list(df.columns),
                 "RBCS1A_AT1G67090": [float(x) for x in df.loc["AT1G67090"]],
                 "PRP3_AT3G62680": [float(x) for x in df.loc["AT3G62680"]]}

# --- OSD-244: thymus marker Rag1, a heart gene and a fat gene, raw counts per sample
df = pd.read_csv(f"{D}/OSD-244/GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)
g = {"Rag1": "ENSMUSG00000061311", "Dntt": "ENSMUSG00000025014", "Cd3e": "ENSMUSG00000032093", "Adipoq": "ENSMUSG00000022878", "Myh6": "ENSMUSG00000040752"}
OUT["osd244"] = {"columns": list(df.columns), **{k: [float(x) for x in df.loc[v]] for k, v in g.items()},
                 "lib_size": [float(x) for x in df.sum()]}

# --- OSD-515: same thymus markers
f = [x for x in glob.glob(f"{D}/OSD-515/*RSEM_Unnormalized_Counts*GLbulkRNAseq.csv") if "rRNArm" not in x][0]
df = pd.read_csv(f, index_col=0)
OUT["osd515"] = {"columns": list(df.columns), **{k: [float(x) for x in df.loc[v]] for k, v in g.items() if v in df.index}}

# --- OSD-576: muscle genes and Xist per sample
df = pd.read_csv(f"{D}/OSD-576/GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)
g2 = {"Myh4": "ENSMUSG00000057003", "Acta1": "ENSMUSG00000031972", "Xist": "ENSMUSG00000086503", "Ttn": "ENSMUSG00000051747"}
OUT["osd576"] = {"columns": list(df.columns), **{k: [float(x) for x in df.loc[v]] for k, v in g2.items()}}

# --- OSD-418: are two columns identical?
df = pd.read_csv(f"{D}/OSD-418/GLDS-418_rna_seq_RSEM_Unnormalized_Counts.csv", index_col=0)
a = [c for c in df.columns if "571576" in c][0]; b = [c for c in df.columns if "571577" in c][0]
others = [c for c in df.columns if c not in (a, b)]
OUT["osd418"] = {"a": a, "b": b, "genes": int(len(df)), "cells_equal": int((df[a] == df[b]).sum()),
                 "sum_a": float(df[a].sum()), "sum_b": float(df[b].sum()),
                 "max_equal_fraction_any_other_pair": float(max((df[x] == df[y]).mean() for i, x in enumerate(others[:12]) for y in others[i+1:12]))}

# --- OSD-152: XIST and RPS4Y1 per array with recorded sex
f = f"{D}/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv"
h = pd.read_csv(f, nrows=0).columns
sym = [c for c in h if c.upper() == "SYMBOL"][0]
df = pd.read_csv(f)
samp = [c for c in df.columns if c.startswith("GSM")]
x = df[df[sym] == "XIST"][samp].astype(float); y = df[df[sym] == "RPS4Y1"][samp].astype(float)
probe_col = [c for c in df.columns if c.lower() in ("probeid", "probe_id", "id", "probename")]
OUT["osd152"] = {"samples": samp, "n_xist_probes": int(len(x)), "n_rps4y1_probes": int(len(y)),
                 "XIST": [float(v) for v in x.max()], "RPS4Y1": [float(v) for v in y.max()]}
s = glob.glob(f"{D}/OSD-152/*ISA*/s_OSD-152.txt")[0]
rows = list(csv.reader(open(s, encoding="utf-8", errors="replace"), delimiter="\t")); hh = rows[0]
si = [i for i, c in enumerate(hh) if re.search(r"\[sex\]", c, re.I)][0]; ni = hh.index("Sample Name")
sex = {}
for r in rows[1:]:
    m = re.search(r"GSM\d+", r[ni]) or re.search(r"GSM\d+", " ".join(r))
    if m: sex[m.group(0)] = r[si]
OUT["osd152"]["recorded_sex"] = [sex.get(re.search(r"GSM\d+", c).group(0), "?") for c in samp]
OUT["osd152"]["sample_name_example"] = rows[1][ni]

# --- OSD-771: Age factor against the YNG/OLD code in the sample name
s = glob.glob(f"{D}/OSD-771/*ISA*/s_OSD-771.txt")[0]
rows = list(csv.reader(open(s, encoding="utf-8", errors="replace"), delimiter="\t")); hh = rows[0]
ai = [i for i, c in enumerate(hh) if re.fullmatch(r"Factor Value\[Age\]", c.strip())][0]; ni = hh.index("Sample Name")
tab = [(r[ni], r[ai]) for r in rows[1:] if r]
bad = [(n, a) for n, a in tab if ("_OLD_" in n and str(a).startswith("12")) or ("_YNG_" in n and str(a).startswith("29"))]
OUT["osd771"] = {"n_samples": len(tab), "n_conflict": len(bad), "examples": bad[:6], "age_values": sorted({a for _, a in tab})}

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "figure_data.json"), "w"), indent=1)
o = OUT
print("217:", [(c[-12:], int(a), int(b)) for c, a, b in zip(o["osd217"]["columns"], o["osd217"]["RBCS1A_AT1G67090"], o["osd217"]["PRP3_AT3G62680"])])
r = np.array(o["osd244"]["Rag1"]); print("244 Rag1: n", len(r), "median", np.median(r), "min", r.min(), "lowest 10:", sorted(zip(r, o["osd244"]["columns"]))[:10])
r = np.array(o["osd515"]["Rag1"]); print("515 Rag1: n", len(r), "median", np.median(r), "lowest 5:", sorted(zip(r, o["osd515"]["columns"]))[:5])
print("576 Myh4:", sorted(zip(o["osd576"]["Myh4"], o["osd576"]["columns"]))[:3], "median", np.median(o["osd576"]["Myh4"]), "| Xist top:", sorted(zip(o["osd576"]["Xist"], o["osd576"]["columns"]))[-3:])
print("418:", o["osd418"])
xs, ys, sx = np.array(o["osd152"]["XIST"]), np.array(o["osd152"]["RPS4Y1"]), o["osd152"]["recorded_sex"]
call = ["Female" if a - b > 0 else "Male" for a, b in zip(xs, ys)]
print("152: probes", o["osd152"]["n_xist_probes"], o["osd152"]["n_rps4y1_probes"], "| recorded", pd.Series(sx).value_counts().to_dict(), "| by genes", pd.Series(call).value_counts().to_dict(), "| contradict:", sum(1 for a, b in zip(call, sx) if a.lower() != b.lower()), "of", len(sx))
print("   XIST range", xs.min().round(1), xs.max().round(1), "RPS4Y1 range", ys.min().round(1), ys.max().round(1), "| gap check: smallest |XIST-RPS4Y1|", np.abs(xs - ys).min().round(2))
print("771:", o["osd771"])
