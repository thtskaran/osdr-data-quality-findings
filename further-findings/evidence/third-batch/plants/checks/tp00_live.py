"""Summarise the live OSDR records fetched on 19 Dec 2026 (downloads):
file counts by category, processed files with dates, ISA archive date, and the publications in the metadata."""
import datetime
import json
import os
import sys

L = "downloads/"
print("fetched at (UTC):", open(L + "fetched_at.txt").read().strip())
studies = [38, 476, 510, 136, 134, 147, 205, 193, 218, 281, 223, 217]
for n in studies:
    fp, mp = L + "files_%d.json" % n, L + "meta_%d.json" % n
    if not os.path.exists(fp) or not os.path.exists(mp):
        print("\n== OSD-%d: not fetched" % n)
        continue
    f = json.load(open(fp))["studies"]["OSD-%d" % n]
    files = f["study_files"]
    cats = {}
    for x in files:
        cats[x["category"]] = cats.get(x["category"], 0) + 1
    print("\n== OSD-%d: %d files; by category: %s" % (n, len(files), cats))
    for x in sorted(files, key=lambda y: y["file_name"]):
        nm = x["file_name"]
        if any(k in nm for k in ["SampleTable", "contrasts", "differential_expression", "Normalized", "normalized",
                                 "Unnormalized", "runsheet", "metadata", "ISA"]) and "rRNArm" not in nm:
            du = x["date_updated"]
            try:
                d = datetime.datetime.fromtimestamp(float(du), datetime.UTC).strftime("%Y-%m-%d")
            except (TypeError, ValueError):
                d = str(du)
            print("   %s  updated %s  size %s" % (nm, d, x["file_size"]))
    m = json.load(open(mp))["study"]["OSD-%d" % n]
    st = m["studies"][0]
    pubs = st.get("publications", [])
    print("   publications in live metadata (%d):" % len(pubs))
    for p in pubs:
        print("     PMID=%s DOI=%s | %s" % (p.get("pubMedID", ""), p.get("doi", ""), (p.get("title", "") or "")[:110]))
    print("   title:", st.get("title", "")[:150])
