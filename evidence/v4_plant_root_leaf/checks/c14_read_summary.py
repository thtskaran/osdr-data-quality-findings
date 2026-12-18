"""C14: combine read-level organ calls (C09) with labels, and test which archive run each NASA merged R1 file
starts with (exact identity of the first 2000 read sequences).
Usage: scripts/pyrun.sh <this> <c09 tsv> <c09 out prefix> <ENA run tsv> <GEO dir>
"""
import sys, glob, os, re
import pandas as pd
t = pd.read_csv(sys.argv[1], sep="\t")
pref = sys.argv[2]
ena = pd.read_csv(sys.argv[3], sep="\t").set_index("run_accession")
geo = sys.argv[4]
def geo_fields(gsm):
    txt = open(f"{geo}/{gsm}.txt").read()
    title = re.search(r"!Sample_title = (.*)", txt).group(1)
    mat = re.search(r"material type: (.*)", txt).group(1)
    src = "ISS" if "grown on the ISS" in txt else "ground"
    return title, mat, src
fp = {}
for f in glob.glob(pref + ".*.first2000.txt"):
    key = os.path.basename(f)[len(os.path.basename(pref)) + 1:].replace(".first2000.txt", "")
    fp[key] = open(f).read().split("\n")
t["source"] = t.file.map(lambda f: "NASA" if f.startswith("GLDS") else "SRA")
t["run"] = t.file.str.extract(r"^(SRR\d+)")
t["gsm"] = t.apply(lambda r: re.search(r"GSM\d+", r.file).group(0) if r.source == "NASA" else ena.sample_alias.get(r.run, ""), axis=1)
rows = []
for _, r in t.iterrows():
    if r.gsm and r.gsm.startswith("GSM25"):
        title, mat, src = geo_fields(r.gsm)
    else:
        title, mat, src = ("control (OSD-427) " + str(r.gsm), "", "")
    rows.append(dict(source=r.source, file=r.file, gsm=r.gsm, reads=r.reads, leaf_per_M=r.leaf_per_M,
                     root_per_M=r.root_per_M, hk_per_M=r.hk_per_M, read_call=r["call"],
                     geo_title=title, geo_material=mat, geo_source=src))
d = pd.DataFrame(rows)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 60); pd.set_option("display.max_rows", 200)
print(d.to_string(index=False))
# agreement
s = d[d.gsm.str.startswith("GSM25", na=False)].copy()
s["title_organ"] = s.geo_title.str.extract(r"(Root|Leaf)")[0].str.upper()
s["material_organ"] = s.geo_material.str.upper().str.replace("ROOTS", "ROOT").str.replace("LEAVES", "LEAF")
for col in ["title_organ", "material_organ"]:
    agree = (s[col] == s.read_call).sum()
    print(f"\nRead call agrees with GEO {col}: {agree}/{len(s)} files")
print("\nPer GSM: calls of all files (3 SRA lanes + NASA head)")
print(s.groupby("gsm").agg(title=("geo_title", "first"), material=("geo_material", "first"),
                           calls=("read_call", lambda x: ",".join(sorted(set(x)))), n=("file", "count")).to_string())
# identity of NASA heads vs SRA run heads
print("\nNASA merged R1 head: number of its first 2000 sequences found among the first 2000 mate-1 sequences of each run (best 2 shown)")
nasa = [k for k in fp if k.startswith("GLDS")]; sra = [k for k in fp if k.startswith("SRR")]
for n in sorted(nasa):
    a = set(fp[n])
    sc = sorted(((len(a & set(fp[s])), s.split(".")[0]) for s in sra), reverse=True)[:2]
    gsm = re.search(r"GSM\d+", n).group(0)
    runs = sorted(ena[ena.sample_alias == gsm].index)
    print(f"  {n[:60]:60s} best {sc[0][1]} ({sc[0][0]}/2000), next {sc[1][1]} ({sc[1][0]}); archive runs of {gsm}: {','.join(runs)}")
