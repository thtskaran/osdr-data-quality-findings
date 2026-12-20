"""TP05, TP10, TP11: OSD-147 (ARG1, GSE81442) and OSD-205 (HSFA2, GSE95388), BRIC-17 cell cultures.
TP05: are the ten wild-type samples the same data in both studies (raw files, expression), and do NASA's records say so?
TP10: OSD-205's sample identifiers for the six HSFA2 samples against GEO and against NASA's own file names.
TP11: OSD-147 wild-type rows: canister, source and sample description fields against GEO."""
import glob
import hashlib
import os
import re
import numpy as np
import pandas as pd

D147 = "data/OSD-147/"
D205 = "data/OSD-205/"
G = "downloads/"
X = "downloads/"


def geo_samples(path):
    out = {}
    for blk in open(path).read().split("^SAMPLE = ")[1:]:
        gsm = blk.split("\n", 1)[0].strip()
        d = {"title": re.search(r"!Sample_title = ([^\n]*)", blk).group(1),
             "source": re.search(r"!Sample_source_name_ch1 = ([^\n]*)", blk).group(1),
             "tissue": (re.search(r"tissue source: ([^\n]*)", blk) or re.search(r"(x)", "x")).group(1),
             "files": re.findall(r"!Sample_supplementary_file_\d = (\S+)", blk)}
        out[gsm] = d
    return out


g147 = geo_samples(G + "GSE81442_all.txt")
g205 = geo_samples(G + "GSE95388_all.txt")
print("GEO GSE81442 samples: %d ; GSE95388 samples: %d ; GSM in both: %s" % (
    len(g147), len(g205), sorted(set(g147) & set(g205))))

# ---------- TP05: raw-file identity using NASA's own files and NASA's md5 list ----------
md5_147 = {}
for line in open(D147 + "GLDS-147_microarray_raw_md5sum.tsv"):
    h, f = line.split()
    md5_147[f] = h
def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()
print("\nTP05 raw CEL files: NASA OSD-205 copies (downloaded 19 Dec) against NASA's OSD-147 md5 list")
dl205 = sorted(glob.glob(X + "osd205_cel/*.CEL.gz"))
dl147 = sorted(glob.glob(X + "osd147_cel/*.CEL.gz"))
for p in dl147:  # control: our download of OSD-147 files reproduces NASA's OSD-147 md5 list
    f = os.path.basename(p).replace("GLDS-147_microarray_", "")
    print("  control OSD-147 download %s: md5 %s ; NASA list %s ; match %s" % (f, md5(p), md5_147.get(f), md5(p) == md5_147.get(f)))
same = 0
for p in dl205:
    f = os.path.basename(p).replace("GLDS-205_microarray_", "")
    h = md5(p)
    hit = [k for k, v in md5_147.items() if v == h]
    print("  OSD-205 %s  md5 %s  size %d  -> identical OSD-147 file: %s" % (f, h, os.path.getsize(p), hit[0] if hit else "none"))
    same += bool(hit)
print("  OSD-205 CEL files byte-identical to an OSD-147 file: %d of %d downloaded" % (same, len(dl205)))

# expression: NASA's normalised probeset tables (older-generation tables; no GLmicroarray table exists for either)
e147 = pd.read_csv(D147 + "GLDS-147_array_normalized_expression_probeset.csv", index_col="ProbesetID")
e205 = pd.read_csv(D205 + "GLDS-205_array_normalized_expression_probeset.csv", index_col="ProbesetID")
s147 = [c for c in e147.columns if c.startswith("Atha_")]
s205 = [c for c in e205.columns if c.startswith("Atha_")]
common = sorted(set(e147.index) & set(e205.index))
a, b = e147.loc[common, s147], e205.loc[common, s205]
print("\nTP05 expression: %d probesets in both tables; OSD-147 %d columns, OSD-205 %d columns" % (len(common), len(s147), len(s205)))
print("  same-named wild-type columns: identical? Pearson r, max |difference| (log2 units)")
for c in [c for c in s205 if "_WT_" in c]:
    x, y = a[c].values, b[c].values
    print("   %-40s identical=%s r=%.5f max|d|=%.3f median|d|=%.3f" % (c, np.array_equal(x, y), np.corrcoef(x, y)[0, 1],
                                                                       np.max(np.abs(x - y)), np.median(np.abs(x - y))))
print("  best match in OSD-147 for every OSD-205 column (Pearson r):")
for c in s205:
    r = {k: np.corrcoef(a[k].values, b[c].values)[0, 1] for k in s147}
    best = max(r, key=r.get)
    second = sorted(r.values())[-2]
    print("   %-44s -> %-44s r=%.5f (next best %.5f)" % (c, best, r[best], second))

# does either NASA record mention the other study?
for d in [D147 + "OSD-147_metadata_GLDS-147-ISA/", D205 + "OSD-205_metadata_GSE95388-ISA/"]:
    txt = " ".join(open(f, errors="replace").read() for f in glob.glob(d + "*.txt"))
    print("\n%s: mentions of OSD-147/GLDS-147/GSE81442: %d ; OSD-205/GLDS-205/GSE95388: %d ; 'shared'/'same samples': %d" % (
        d, len(re.findall(r"OSD-147|GLDS-147|GSE81442", txt)), len(re.findall(r"OSD-205|GLDS-205|GSE95388", txt)),
        len(re.findall(r"shared|same samples|reused|re-used", txt, re.I))))

# ---------- TP10: OSD-205 identifiers for the HSFA2 rows ----------
s205t = pd.read_csv(D205 + "OSD-205_metadata_GSE95388-ISA/s_OSD-205.txt", sep="\t")
a205 = pd.read_csv(D205 + "OSD-205_metadata_GSE95388-ISA/a_OSD-205_transcription-profiling_dna-microarray_Affymetrix.txt", sep="\t")
rs205 = pd.read_csv(D205 + "GLDS-205_array_microarray_v0_runsheet.csv")
m = s205t[["Source Name", "Sample Name", "Comment[Original Submitted Sample Name]"]].merge(
    a205[["Sample Name", "Array Data File"]], on="Sample Name").merge(rs205[["Sample Name", "Source Name"]].rename(
        columns={"Source Name": "runsheet Source Name"}), on="Sample Name")
m["GSM in NASA's own file name"] = m["Array Data File"].str.extract(r"(GSM\d+)")
print("\nTP10: OSD-205 rows whose cited accession differs from the accession in NASA's own raw-file name:")
bad = m[m["Comment[Original Submitted Sample Name]"] != m["GSM in NASA's own file name"]]
for _, r in bad.iterrows():
    cited = r["Comment[Original Submitted Sample Name]"]
    what = g147.get(cited, g205.get(cited))
    print("  %-42s cited %s (Source Name %s; runsheet %s) | file %s | GEO record of the cited accession: %s" % (
        r["Sample Name"], cited, r["Source Name"], r["runsheet Source Name"], r["GSM in NASA's own file name"],
        (what["title"] + " [GSE81442]" if cited in g147 else what["title"]) if what else "not in GSE81442 or GSE95388"))
print("  %d of %d OSD-205 rows affected" % (len(bad), len(m)))
for _, r in bad.iterrows():
    f = r["GSM in NASA's own file name"]
    print("    GEO record for the file's accession %s: %s" % (f, g205[f]["title"] if f in g205 else "not in GSE95388"))

# ---------- TP11: OSD-147 wild-type rows, text fields against GEO ----------
s147t = pd.read_csv(D147 + "OSD-147_metadata_GLDS-147-ISA/s_OSD-147.txt", sep="\t")
a147 = pd.read_csv(D147 + "OSD-147_metadata_GLDS-147-ISA/a_OSD-147_transcription-profiling_dna-microarray_Affymetrix.txt", sep="\t")
fcol = [c for c in a147.columns if "Array Data File" in c][0]
t = s147t.merge(a147[["Sample Name", fcol]], on="Sample Name")
t["gsm"] = t[fcol].str.extract(r"(GSM\d+)")
print("\nTP11: OSD-147 rows: NASA field against GEO record of the same GSM")
n_can = n_src = n_tis = 0
for _, r in t.iterrows():
    gg = g147[r.gsm]
    pdfu = re.search(r"BRIC[- ]([AB])\s*PDFU-(\d)", gg["title"])
    can_geo = pdfu.group(1) + pdfu.group(2)
    can = str(r["Parameter Value[Canister and Position]"])
    src_ok = r["Comment[Source description]"].strip() == gg["source"].strip()
    tis_ok = r["Comment[Sample description]"].replace("tissue source: ", "").strip() == gg["tissue"].strip()
    n_can += can != can_geo; n_src += not src_ok; n_tis += not tis_ok
    print("  %-6s %-40s geno=%-6s canister NASA %-3s GEO-title %-3s | source desc same as GEO: %-5s | tissue source same as GEO: %s" % (
        r["Source Name"], r["Sample Name"], r["Factor Value[Genotype]"], can, can_geo, src_ok, tis_ok))
print("  rows with canister/position differing from the GEO title: %d of %d" % (n_can, len(t)))
print("  rows with source description differing from GEO: %d of %d" % (n_src, len(t)))
print("  rows with tissue source differing from GEO: %d of %d" % (n_tis, len(t)))
