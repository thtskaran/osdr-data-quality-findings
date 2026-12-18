"""Fetch NASA's LIVE metadata (osdr.nasa.gov/osdr/data/osd/meta/<n>) and file list (…/files/<n>), extract per-sample sex from the JSON ISA,
compare with the local copy of 17 Dec 2026 (data/OSD-<n>/ISA s_ file), and record file date_updated for the ISA zip and processed tables."""
import warnings; warnings.filterwarnings("ignore")
import json, time, glob, re, urllib.request, datetime, pandas as pd, os
ROOT = "<project>/"; L = ROOT + "external/verification/x1_sex_second_check/live/"
UA = {"User-Agent": "research-client/1.0 (research@example.org)"}
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read().decode()
        except Exception as e: time.sleep(5)
    return None
studies = [719, 539, 516, 160, 148, 566, 949, 432, 202, 720, 881, 152]
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
print("looked at", now)
for n in studies:
    meta = get(f"https://osdr.nasa.gov/osdr/data/osd/meta/{n}"); time.sleep(1)
    files = get(f"https://osdr.nasa.gov/osdr/data/osd/files/{n}"); time.sleep(1)
    if not meta: print(n, "no live metadata"); continue
    open(L + f"meta_{n}.json", "w").write(meta)
    j = json.loads(meta)["study"][f"OSD-{n}"]["studies"][0]
    samples = j.get("materials", {}).get("samples", [])
    live = {}
    cat_names = {}
    for f in j.get("factors", []): cat_names[f["@id"]] = f.get("factorName", "")
    for c in j.get("characteristicCategories", []):
        t = c.get("characteristicType", {}); cat_names[c["@id"]] = t.get("annotationValue", "") if isinstance(t, dict) else str(t)
    for s in samples:
        v = None
        for key in ("characteristics", "factorValues"):
            for c in s.get(key, []):
                cid = c.get("category", {}).get("@id") if isinstance(c.get("category"), dict) else c.get("category")
                if re.search(r"\b(sex|gender)\b", cat_names.get(cid, ""), re.I):
                    val = c.get("value"); v = val.get("annotationValue") if isinstance(val, dict) else val
        live[s.get("name")] = v
    # local
    isa = glob.glob(ROOT + f"data/OSD-{n}/*ISA*/s_*.txt")
    loc = {}
    if isa:
        t = pd.read_csv(isa[0], sep="\t", dtype=str).fillna("")
        sc = [c for c in t.columns if re.match(r"(Characteristics|Factor Value)\[(Sex|Gender)\]", c)]
        for _, r in t.iterrows(): loc[r["Sample Name"]] = next((r[c] for c in sc if r[c]), "")
    diff = [(k, loc.get(k), live.get(k)) for k in set(loc) | set(live) if (loc.get(k) or None) != (live.get(k) or None)]
    upd = ""
    if files:
        fj = json.loads(files)["studies"][f"OSD-{n}"]["study_files"]
        z = [f for f in fj if f["file_name"].endswith("-ISA.zip")]
        cnt = [f for f in fj if "Unnormalized_Counts" in f["file_name"] or "normalized_expression" in f["file_name"]]
        fmt = lambda f: f["file_name"][:40] + " " + datetime.datetime.fromtimestamp(f["date_updated"], datetime.timezone.utc).strftime("%Y-%m-%d")
        upd = "; ".join(fmt(f) for f in (z[:1] + cnt[:1]))
    print(f"OSD-{n}: live samples {len(live)}, local {len(loc)}, sex fields differing live vs local: {len(diff)} {diff[:3]} | {upd}")
