"""D3 check 00: live OSDR file lists against the 17 December local copy.

For each study: every file NASA lists today, its date_updated (UTC) and size, and whether the local copy under
data/OSD-<n>/ has the same size. Also flags whether any current-generation processed file exists.
Input: downloads/files_<n>.json (fetched 2026-12-19 18:20-18:26 UTC).
"""
import json, os, sys, datetime

ROOT = "."
LIVE = f"{ROOT}/downloads"
STUDIES = [38, 476, 510, 301, 531, 565, 217, 416, 205, 147, 210, 120, 193, 625, 321, 44, 436]


def local_sizes(n):
    out = {}
    base = f"{ROOT}/data/OSD-{n}"
    for dp, dn, fn in os.walk(base):
        for f in fn:
            out[f] = os.path.getsize(os.path.join(dp, f))
    return out


for n in STUDIES:
    d = json.load(open(f"{LIVE}/files_{n}.json"))
    files = d["studies"][f"OSD-{n}"]["study_files"]
    loc = local_sizes(n)
    cats = {}
    newest = None
    rows = []
    for f in files:
        du = datetime.datetime.fromtimestamp(float(f.get("date_updated") or f.get("date_created") or 0), datetime.UTC)
        cats.setdefault(f["category"], 0)
        cats[f["category"]] += 1
        if newest is None or du > newest[0]:
            newest = (du, f["file_name"])
        rows.append((f["file_name"], f["file_size"], du.strftime("%Y-%m-%d"), f["category"]))
    gl = [r for r in rows if "GLbulkRNAseq" in r[0] or "GLmicroarray" in r[0]]
    proc = [r for r in rows if r[3].startswith("GeneLab Processed")]
    print(f"=== OSD-{n}: {len(rows)} files; newest date_updated {newest[0]:%Y-%m-%d %H:%M} UTC ({newest[1]})")
    for c, k in sorted(cats.items()):
        print(f"    category {c}: {k}")
    print(f"    current-generation (GLbulkRNAseq/GLmicroarray) files: {len(gl)}; GeneLab processed files: {len(proc)}")
    # compare tables, ISA zip and small text files present locally
    same = diff = missing = 0
    for name, size, date, cat in rows:
        if name.endswith((".fastq.gz", ".bam", ".bai", ".bw", ".jpg", ".CEL", ".cel.gz", ".tar", ".txt.gz")):
            continue
        if name in loc:
            if loc[name] == size:
                same += 1
            else:
                diff += 1
                print(f"    SIZE DIFFERS: {name} live {size} local {loc[name]} (live date {date})")
        else:
            missing += 1
    print(f"    non-raw files: same size {same}, different {diff}, not in local copy {missing}")
    for name, size, date, cat in rows:
        if "ISA" in name or "SampleTable" in name or "contrasts" in name or "runsheet" in name:
            print(f"    {date}  {size:>10}  {name}")
