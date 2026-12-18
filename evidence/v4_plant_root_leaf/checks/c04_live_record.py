"""C04: NASA's live record for OSD-217 (file list with dates; RNA-seq sample labels in live metadata).
Usage: scripts/pyrun.sh <this> <files_217.json> <meta_217.json> <local data dir>
"""
import sys, json, datetime, hashlib, os, re
fl = json.load(open(sys.argv[1]))["studies"]["OSD-217"]["study_files"]
print("Files listed live:", len(fl))
ts = lambda t: datetime.datetime.fromtimestamp(t, datetime.UTC).strftime("%Y-%m-%d")
rel = [f for f in fl if re.search(r"(Counts|differential|SampleTable|contrasts|VST|vst|PCA|visualization|GSE95586|md5sum|raw\.fastq\.gz$|_raw_multiqc|runsheet|ISA)", f["file_name"])]
for f in sorted(rel, key=lambda f: f["file_name"]):
    print(f"  {f['file_name']:95s} {f['file_size']:>12d}  created {ts(f['date_created'])} updated {ts(f['date_updated'])}")
# local files: compare size
loc = sys.argv[3]
print("\nLocal vs live size:")
for f in fl:
    p = os.path.join(loc, f["file_name"])
    if os.path.exists(p):
        print(f"  {f['file_name']:90s} local {os.path.getsize(p):>10d} live {f['file_size']:>10d} {'SAME' if os.path.getsize(p)==f['file_size'] else 'DIFFERENT'}")
cats = {}
for f in fl:
    cats.setdefault((f["category"], f.get("subcategory", "")), 0); cats[(f["category"], f.get("subcategory", ""))] += 1
print("\nCategories:"); [print("  ", k, v) for k, v in sorted(cats.items())]

m = json.load(open(sys.argv[2]))
s = json.dumps(m)
print("\nLive metadata size", len(s))
# find RNA-seq sample rows with organism part
for key in ["Atha_Ws_root_FLT_Rep1", "Atha_Ws_leaf_GC_Rep1"]:
    idx = [mm.start() for mm in re.finditer(key, s)]
    print(key, "occurrences:", len(idx))
for g in ["GSM2516797", "GSM2516800"]:
    i = s.find(g)
    print("\nContext of", g, ":", s[max(0, i-600):i+200].replace("\\t", " | ")[:900])
