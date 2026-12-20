import sys, os, json, time, urllib.request, urllib.parse, zipfile, io, glob, hashlib, datetime, csv
ROOT = "."
OUTD = ROOT + "/downloads"
UA = "research-client/1.0"
studies = [int(x) for x in sys.argv[1:]]
def get(url):
    time.sleep(0.4)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r: return r.read()
rows = []
for n in studies:
    rec = dict(study=f"OSD-{n}", fetched_utc=datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M"), isa_zip_date_updated="", isa_files_compared=0, isa_files_identical=0, isa_files_different="", runsheets_compared=0, runsheets_identical=0, runsheets_different="", note="")
    try:
        fl = json.loads(get(f"https://osdr.nasa.gov/osdr/data/osd/files/{n}"))
        open(f"{OUTD}/files_{n}.json", "w").write(json.dumps(fl))
        sf = fl["studies"][f"OSD-{n}"]["study_files"]
        zips = [f for f in sf if f["file_name"].endswith("-ISA.zip")]
        rss = [f for f in sf if "runsheet" in f["file_name"].lower()]
        if zips:
            z = zips[0]
            rec["isa_zip_date_updated"] = datetime.datetime.utcfromtimestamp(z["date_updated"]).strftime("%Y-%m-%d")
            data = get("https://osdr.nasa.gov" + z["remote_url"])
            zf = zipfile.ZipFile(io.BytesIO(data))
            diff = []
            for name in zf.namelist():
                b = os.path.basename(name)
                if b.startswith(("s_", "a_", "i_")) and b.endswith(".txt"):
                    loc = glob.glob(f"{ROOT}/data/OSD-{n}/*ISA*/{b}")
                    rec["isa_files_compared"] += 1
                    if loc and open(loc[0], "rb").read() == zf.read(name): rec["isa_files_identical"] += 1
                    else: diff.append(b + ("(no local copy)" if not loc else ""))
            rec["isa_files_different"] = ";".join(diff)
        diff = []
        for f in rss:
            data = get("https://osdr.nasa.gov" + f["remote_url"])
            loc = f"{ROOT}/data/OSD-{n}/{f['file_name']}"
            rec["runsheets_compared"] += 1
            if os.path.exists(loc) and open(loc, "rb").read() == data: rec["runsheets_identical"] += 1
            else: diff.append(f["file_name"] + ("(no local copy)" if not os.path.exists(loc) else ""))
        rec["runsheets_different"] = ";".join(diff)
        names = {f["file_name"] for f in sf}
        rec["note"] = "files listed: %d" % len(sf)
    except Exception as e:
        rec["note"] = "ERROR " + repr(e)[:150]
    rows.append(rec); print(rec, flush=True)
with open(os.path.dirname(os.path.abspath(__file__)) + "/live_check_%s.csv" % "_".join(map(str, studies[:3])), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
