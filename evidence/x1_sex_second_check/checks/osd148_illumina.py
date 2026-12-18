"""OSD-148 (GSE42233, Illumina MouseWG-6 v2 / GPL6887): sex markers from the authors' NON-NORMALISED probe summary
(GSE42233_non-normalized.txt.gz) and sex labels from the GEO series matrix and from NASA's ISA sample table."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, gzip, re, glob, io
G = "<project>/external/verification/x1_sex_second_check/geo/"
ROOT = "<project>/"
# series matrix: titles, accessions, sex
meta = {}
for l in gzip.open(G + "GSE42233_series_matrix.txt.gz", "rt"):
    if l.startswith("!Sample_title"): t = [x.strip('"') for x in l.rstrip("\n").split("\t")[1:]]
    if l.startswith("!Sample_geo_accession"): a = [x.strip('"') for x in l.rstrip("\n").split("\t")[1:]]
    if l.startswith("!Sample_characteristics_ch1") and "Sex" in l: sx = [x.strip('"').replace("Sex: ", "") for x in l.rstrip("\n").split("\t")[1:]]
    if l.startswith("!Sample_source_name_ch1"): src = [x.strip('"') for x in l.rstrip("\n").split("\t")[1:]]
gm = pd.DataFrame({"gsm": a, "title": t, "geo_sex": sx, "group": src}).set_index("title")
isa = pd.read_csv(glob.glob(ROOT + "data/OSD-148/*ISA*/s_*.txt")[0], sep="\t", dtype=str)
isa["gsm"] = isa["Sample Name"].str.extract(r"(GSM\d+)")
nasa = isa.set_index("gsm")["Factor Value[Sex]"]
gm["nasa_sex"] = gm.gsm.map(nasa)
ann = pd.read_csv(G + "gpl6887_id_symbol.tsv", sep="\t", header=None, names=["id", "sym"]).set_index("id").sym
d = pd.read_csv(G + "GSE42233_non-normalized.txt.gz", sep="\t", index_col=0)
sig = d[[c for c in d.columns if c.endswith("AVG_Signal")]]; sig.columns = [c.split(".")[0] for c in sig.columns]
det = d[[c for c in d.columns if c.endswith("Detection Pval")]]; det.columns = [c.split(".")[0] for c in det.columns]
sym = ann.reindex(d.index)
Y = ["Eif2s3y", "Kdm5d", "Ddx3y", "Uty", "Zfy1", "Zfy2"]
ly = np.log2(sig.clip(lower=1))
# background reference: median log2 signal of all probes per array, to put arrays on a common footing
med = ly.median()
out = pd.DataFrame(index=sig.columns)
out["Xist_log2"] = ly[sym == "Xist"].mean() - med
out["Y_log2"] = ly[sym.isin(Y)].mean() - med
out["Y_detected_probes(p<0.05)"] = (det[sym.isin(Y)] < 0.05).sum()
out["Xist_detected_probes"] = (det[sym == "Xist"] < 0.05).sum()
out = out.join(gm)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
out["gap"] = out.Y_log2 - out.Xist_log2
out["call"] = np.where(out.gap > 0, "M", "F")
print(out.sort_values("gap").round(2)[["gsm", "geo_sex", "nasa_sex", "Xist_log2", "Y_log2", "gap", "Y_detected_probes(p<0.05)", "Xist_detected_probes", "call"]].to_string())
print("\nGEO vs NASA label disagreements:", (out.geo_sex.str[0] != out.nasa_sex.str[0]).sum())
bad = out[out.geo_sex.str[0] != out.call]
print("call vs label disagreements:\n", bad[["gsm", "geo_sex", "nasa_sex", "gap", "call"]])
out.round(3).to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd148_calls.tsv", sep="\t")
