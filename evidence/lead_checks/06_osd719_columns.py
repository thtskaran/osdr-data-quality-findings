"""Lead's own check of OSD-719. Question: do NASA's processed columns hold the data of the raw file that the run sheet
lists for that sample? Evidence used: NASA's own trimming reports (reads per processed sample) and NASA's own file
listing (bytes of each raw file). If each column came from its listed file, bytes per read would be about constant."""
import csv, glob, json, re
import numpy as np
rs = list(csv.DictReader(open(glob.glob("data/OSD-719/*runsheet*.csv")[0])))
print("run sheet columns:", [k for k in rs[0] if re.search("sample|read", k, re.I)][:6])
name_col = [k for k in rs[0] if k.lower().startswith("sample name")][0]
r1_col = [k for k in rs[0] if re.search("read1|read_1|R1", k)][0]
listed = {r[name_col]: re.search(r"(D\d+_S\d+)", r[r1_col]).group(1) for r in rs}
print("run sheet, sample -> raw file:", listed)
size = {}
for l in open("manifest/files.jsonl"):
    if '"OSD-719"' in l:
        r = json.loads(l); m = re.search(r"(D\d+_S\d+)_L001_R1_raw\.fastq\.gz$", r["file_name"])
        if m: size[m.group(1)] = r["file_size"]
reads = {}
for f in glob.glob("data/OSD-719/GLDS-641_rna_seq_*_R1_GLbulkRNAseq_trimming_report.txt"):
    s = re.search(r"rna_seq_(\d+)_R1", f).group(1)
    reads[s] = int(re.search(r"Total reads processed:\s+([\d,]+)", open(f).read()).group(1).replace(",", ""))
cols = sorted(reads, key=int)
def spread(mapping):
    v = np.array([size[mapping[c]] / reads[c] for c in cols]); return v, v.std() / v.mean()
v, cv = spread(listed)
print("\nIf each column came from its listed file: bytes per read =", np.round(v, 1), "| spread (CV) = %.3f" % cv)
# mapping proposed by the second check: column -> sample whose file it really holds
prop = {"10": "10", "11": "11", "12": "12", "15": "15", "16": "18", "17": "19", "18": "20", "19": "23", "20": "24", "22": "16", "23": "17", "24": "22"}
v2, cv2 = spread({c: listed[prop[c]] for c in cols})
print("Under the proposed re-association:             bytes per read =", np.round(v2, 1), "| spread (CV) = %.3f" % cv2)
# what does a mapping by rank alone give (no knowledge of the proposal)?
by_reads = sorted(cols, key=lambda c: reads[c]); by_size = sorted(size, key=lambda k: size[k])
inv = {v: k for k, v in listed.items()}
rank = {c: inv[f] for c, f in zip(by_reads, by_size)}
print("Rank-only matching (largest file to largest read count): column -> sample =", {c: rank[c] for c in cols})
print("Rank-only matching equals the proposal:", rank == prop, "| equals the run sheet:", all(rank[c] == c for c in cols))
print("\ncolumn  reads(trim report)  listed file   bytes      proposed file  bytes")
for c in cols: print(f"  {c:4s} {reads[c]:>12,}       {listed[c]:8s} {size[listed[c]]:>13,}  {listed[prop[c]]:8s} {size[listed[prop[c]]]:>13,}")
