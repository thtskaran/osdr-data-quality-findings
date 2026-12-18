"""Lead's own check of four simple claims against NASA's live records fetched 2026-12-18 10:56 UTC.
Reads only the JSON the live service returned; no earlier reader's code or results are used."""
import json, re, sys, glob, os
L = sys.argv[1]
def meta(n):
    j = json.load(open(f"{L}/meta_{n}.json")); return j["study"][f"OSD-{n}"]
def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, path + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from walk(v, path + f"[{i}]")
    else: yield path, x
def study0(m): return m["studies"][0]

print("=== OSD-26: dates")
m = meta(26); s = study0(m)
for k in ("title", "publicReleaseDate", "submissionDate"): print(" ", k, "=", s.get(k))
for p, v in walk(m):
    if isinstance(v, str) and re.search(r"(Mission|Start Date|End Date|Release|Space ?X|SpaceX)", p + " " + v, re.I) and len(v) < 90 and re.search(r"\d{4}|SpaceX", v):
        print("   ", p[-70:], "=", v)

print("\n=== OSD-46 vs OSD-320")
a, b = study0(meta(46)), study0(meta(320))
for k in ("title", "publicReleaseDate", "submissionDate"): print(f"  {k}: 46={a.get(k)!r}\n  {' '*len(k)}  320={b.get(k)!r}")
print("  descriptions identical:", a.get("description") == b.get("description"), "| length", len(a.get("description") or ""))
def comments(m):
    return {c.get("name"): c.get("value") for c in study0(m).get("comments", []) if c.get("value")}
ca, cb = comments(meta(46)), comments(meta(320))
for k in sorted(set(ca) | set(cb)):
    if ca.get(k) != cb.get(k) or re.search(r"accession|source|doi|identifier", k, re.I): print(f"  comment {k!r}: 46={str(ca.get(k))[:70]!r} | 320={str(cb.get(k))[:70]!r}")
def samples(m): 
    s = study0(m); return sorted({x.get("name") for x in s.get("materials", {}).get("samples", [])})
sa, sb = samples(meta(46)), samples(meta(320))
print("  sample names: 46 has", len(sa), "| 320 has", len(sb), "| identical sets:", sa == sb, "| first:", sa[:2], sb[:2])
gsm = lambda m: sorted(set(re.findall(r"GSM\d+", json.dumps(m))))
ga, gb = gsm(meta(46)), gsm(meta(320))
print("  GSM ids mentioned: 46:", len(ga), ga[:1], ga[-1:], "| 320:", len(gb), gb[:1], gb[-1:], "| identical:", ga == gb)
print("  publications 46:", [p.get("doi") for p in a.get("publications", [])], "| 320:", [p.get("doi") for p in b.get("publications", [])])
def flist(n): 
    j = json.load(open(f"{L}/files_{n}.json")); return j["studies"][f"OSD-{n}"]["study_files"]
fa, fb = flist(46), flist(320)
print("  files: 46 has", len(fa), "| 320 has", len(fb))
sz = lambda fl: sorted((f["file_size"], re.sub(r"^(GLDS|OSD)-\d+_", "", f["file_name"])) for f in fl)
sa2 = {s for s, _ in sz(fa)}; sb2 = {s for s, _ in sz(fb)}
print("  file sizes in common:", len(sa2 & sb2), "of", len(sa2), "and", len(sb2))
for f in fa[:3] + fb[:3]: print("    ", f["file_name"], f["file_size"], f["category"])

print("\n=== OSD-714: is one-sixth gravity written as 1.6G?")
m = meta(714)
vals = sorted({v for p, v in walk(m) if isinstance(v, str) and re.search(r"\dG\b|1/6|uG|centrifug", v) and len(v) < 80})
print("  live metadata values mentioning gravity:", vals)
for f in flist(714):
    if re.search(r"SampleTable|contrasts|runsheet", f["file_name"], re.I): print("   file:", f["file_name"], f["file_size"], "updated", f["date_updated"])
for f in sorted(glob.glob("data/OSD-714/*SampleTable*") + glob.glob("data/OSD-714/*contrasts*") + glob.glob("data/OSD-714/*runsheet*") + glob.glob("data/OSD-714/**/*runsheet*", recursive=True)):
    t = open(f, errors="replace").read()
    hits = sorted(set(re.findall(r"[^,\n\"]*(?:1\.6G|1/6G|1\.6 ?G|1/6 ?G)[^,\n\"]*", t)))
    print("  local", os.path.basename(f), "->", hits[:6])
