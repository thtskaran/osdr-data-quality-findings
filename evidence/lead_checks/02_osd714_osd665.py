"""Lead's own check. (1) Where exactly does '1.6G' appear in NASA's OSD-714 files? (2) Are tag numbers and
body weights in OSD-665 shifted relative to other studies of the same mission? Live metadata fetched today
is used for (2), so the comparison is against NASA's current record."""
import json, re, sys, glob, os, csv
L = sys.argv[1]
print("=== OSD-714: every file on disk, count of '1.6G' and '1/6G'")
for f in sorted(glob.glob("data/OSD-714/**/*", recursive=True)):
    if os.path.isdir(f) or os.path.getsize(f) > 400e6: continue
    try:
        with open(f, errors="replace") as fh:
            head = fh.readline() if f.endswith(".csv") and os.path.getsize(f) > 5e6 else fh.read()
    except Exception as e: continue
    a, b = len(re.findall(r"1\.6G", head)), len(re.findall(r"1/6G", head))
    if a or b: print(f"  {os.path.relpath(f, 'data/OSD-714')[:70]:70s} '1.6G' x{a:<4d} '1/6G' x{b:<4d}", "(header line only)" if os.path.getsize(f) > 5e6 else "")
f = glob.glob("data/OSD-714/*SampleTable*")[0]
print("  SampleTable rows:"); [print("   ", l.strip()[:150]) for l in open(f).read().splitlines()[:4]]

print("\n=== OSD-665 vs OSD-463 (same mission): tag number and body weight per animal, live records")
def table(n):
    m = json.load(open(f"{L}/meta_{n}.json"))["study"][f"OSD-{n}"]["studies"][0]
    cats = {c["@id"]: c["characteristicType"]["annotationValue"] for c in m.get("characteristicCategories", [])}
    out = {}
    for src in m["materials"]["sources"]:
        d = {}
        for ch in src.get("characteristics", []):
            k = cats.get(ch["category"]["@id"], ch["category"]["@id"]); v = ch["value"]
            d[k] = v.get("annotationValue") if isinstance(v, dict) else v
        out[src["name"]] = d
    return out
a, b = table(665), table(463)
keys = sorted({k for d in list(a.values()) + list(b.values()) for k in d})
print("  fields:", [k for k in keys if re.search(r"rfid|weight|tag|animal|id", k, re.I)])
print("  source names 665:", sorted(a)[:4], "... n =", len(a), "| 463:", sorted(b)[:4], "... n =", len(b))
def norm(s): return re.sub(r"\s+", " ", s).strip().lower()
bn = {norm(k): v for k, v in b.items()}
fk = [k for k in keys if re.search(r"rfid|weight", k, re.I)]
agree = {k: 0 for k in fk}; n = 0; rows = []
for name in sorted(a, key=lambda s: (re.sub(r"\d+", "", s), int(re.findall(r"\d+", s)[-1]) if re.findall(r"\d+", s) else 0)):
    if norm(name) not in bn: continue
    n += 1; r = [name]
    for k in fk:
        x, y = a[name].get(k), bn[norm(name)].get(k); agree[k] += (str(x) == str(y)); r += [x, y]
    rows.append(r)
print("  animals matched by source name:", n)
for k in fk: print(f"  {k!r}: identical in {agree[k]} of {n}")
print("  animal | " + " | ".join(f"{k[:14]} 665 / 463" for k in fk))
for r in rows: print("   ", " | ".join(str(x) for x in r))
# is 665's value for animal i equal to 463's value for the neighbouring animal?
if fk:
    k = [x for x in fk if re.search("rfid", x, re.I)] or fk; k = k[0]
    for g in sorted({re.sub(r"\d+$", "", r[0]) for r in rows}):
        names = [r[0] for r in rows if re.sub(r"\d+$", "", r[0]) == g]
        for sh in (-1, 1):
            hit = sum(1 for i, nm in enumerate(names) if 0 <= i + sh < len(names) and str(a[nm].get(k)) == str(bn[norm(names[i + sh])].get(k)))
            print(f"  group {g!r}: 665's {k!r} equals 463's value for the animal {sh:+d} places away in {hit} of {len(names)}")
