"""OSD-432 / GSE71975 (mouse thymic lymphomas, Agilent two-colour): sex markers per array from the authors' series matrix
(log2 ratios), probes from the platform annotation file shipped with NASA's record. Also searches every GEO sample header and NASA ISA file for any sex field."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, gzip, io, glob, re
G = "<project>/external/verification/x1_sex_second_check/geo/GSE71975_series_matrix.txt.gz"
txt = gzip.open(G, "rt").read().split("\n")
hdr = [l for l in txt if l.startswith("!Sample_")]
sexlines = [l[:100] for l in hdr if re.search(r"\b(sex|gender|male|female)\b", l, re.I)]
print("GEO sample-header lines mentioning sex/gender/male/female:", sexlines)
titles = [x.strip('"') for x in next(l for l in hdr if l.startswith("!Sample_title")).split("\t")[1:]]
gsm = [x.strip('"') for x in next(l for l in hdr if l.startswith("!Sample_geo_accession")).split("\t")[1:]]
M = pd.read_csv(io.StringIO("\n".join(l for l in txt if not l.startswith("!") and l.strip())), sep="\t", index_col=0); M.columns = [c.strip('"') for c in M.columns]; M.index = [i.strip('"') for i in M.index]
ann = pd.read_csv("<project>/data/OSD-432/GLDS-432_microarray_GPL10787-9758.txt", sep="\t", comment="#", dtype=str).set_index("ID")
sym = ann.GENE_SYMBOL.reindex(M.index)
Y = ["Zfy2", "Ddx3y", "Zfy1", "Uty", "Eif2s3y", "Kdm5d"]
t = pd.DataFrame({"title": titles}, index=gsm)
t["Xist"] = M[sym == "Xist"].mean().reindex(t.index); t["Y"] = M[sym.isin(Y)].mean().reindex(t.index)
for g in ["Xist"] + Y:
    t[g] = M[sym == g].mean().reindex(t.index)
t["gap"] = t.Y - t.Xist; t["call"] = np.where(t.gap > 0, "male-like", "female-like")
pd.set_option("display.width", 220); pd.set_option("display.max_rows", 100)
print(t.sort_values("gap")[["title", "Xist", "Y", "gap", "call", "Ddx3y", "Eif2s3y", "Kdm5d", "Uty", "Zfy1", "Zfy2"]].round(2).assign(title=lambda d: d.title.str[:30]).to_string())
print(t.call.value_counts())
# NASA ISA: any sex field?
isa = glob.glob("<project>/data/OSD-432/*/s_*.txt") + glob.glob("<project>/data/OSD-432/*/a_*.txt") + glob.glob("<project>/data/OSD-432/*/i_*.txt")
for f in isa:
    s = open(f).read()
    print(f.split("/")[-1], "mentions sex/gender/female/male:", bool(re.search(r"\b(sex|gender|female|male)\b", s, re.I)))
t.round(3).to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd432_calls.tsv", sep="\t")
