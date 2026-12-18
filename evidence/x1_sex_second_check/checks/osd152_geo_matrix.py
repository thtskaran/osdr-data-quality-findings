"""OSD-152 / GSE8917: sample metadata (title, gender, age) from GEO and XIST/Y values from the AUTHORS' series matrix (original deposit),
compared with NASA's recorded sex. Probe->gene mapping from NASA's table (Agilent probe names)."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, gzip, io, glob
G = "<project>/external/verification/x1_sex_second_check/geo/GSE8917_series_matrix.txt.gz"
meta = {}; rows = []
for l in gzip.open(G, "rt"):
    k = l.split("\t")[0]
    if k in ("!Sample_title", "!Sample_geo_accession", "!Sample_source_name_ch1"): meta[k] = [x.strip('"') for x in l.rstrip("\n").split("\t")[1:]]
    if k == "!Sample_characteristics_ch1":
        v = [x.strip('"') for x in l.rstrip("\n").split("\t")[1:]]
        meta.setdefault("chars", []).append(v)
    if k == "!series_matrix_table_begin": break
M = pd.read_csv(io.StringIO("".join(l for l in gzip.open(G, "rt") if not l.startswith("!") ) ), sep="\t", index_col=0)
M.columns = [c.strip('"') for c in M.columns]
gm = pd.DataFrame({"title": meta["!Sample_title"], "src": meta["!Sample_source_name_ch1"]}, index=meta["!Sample_geo_accession"])
for v in meta["chars"]:
    key = v[0].split(":")[0]; gm[key] = [x.split(":", 1)[1].strip() if ":" in x else "" for x in v]
R = "<project>/data/OSD-152/"
n = pd.read_csv(R + "GLDS-152_array_normalized_expression_GLmicroarray.csv")
isa = pd.read_csv(glob.glob(R + "*ISA*/s_*.txt")[0], sep="\t", dtype=str); isa["gsm"] = isa["Source Name"].str.extract(r"(GSM\d+)")
gm["nasa_sex"] = isa.set_index("gsm")["Characteristics[Sex]"].reindex(gm.index)
Y = ["RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY", "ZFY", "USP9Y", "TXLNGY", "NLGN4Y", "PRKY"]
xp = n[n.SYMBOL == "XIST"].ProbeName.tolist(); yp = n[n.SYMBOL.isin(Y)].ProbeName.tolist()
print("GEO matrix probes found: XIST", [p for p in xp if p in M.index], " Y", len([p for p in yp if p in M.index]), "of", len(yp), "; matrix rows", len(M))
if not any(p in M.index for p in xp): print(M.index[:5].tolist())
gm["XIST_geo"] = M.loc[[p for p in xp if p in M.index]].mean(); gm["Y_geo"] = M.loc[[p for p in yp if p in M.index]].mean()
gm["gap"] = gm.Y_geo - gm.XIST_geo
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 100)
print(gm.sort_values("gap")[["title", "Gender" if "Gender" in gm else "nasa_sex", "Age", "nasa_sex", "XIST_geo", "Y_geo", "gap"]].round(2).to_string())
gm.round(3).to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd152_geo_matrix.tsv", sep="\t")
