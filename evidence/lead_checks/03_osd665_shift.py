"""Lead's own check: tag number (RFID) and body weight per animal in OSD-665 against the other RR-23 studies.
Uses NASA's ISA sample tables (s_OSD-<n>.txt) from the 17 Dec 2026 download; pure text comparison."""
import csv, glob, re
studies = [463, 464, 506, 512, 513, 515, 525, 576, 665, 666, 770]
T = {}
for n in studies:
    f = glob.glob(f"data/OSD-{n}/*ISA*/s_OSD-{n}.txt")
    if not f: print(n, "no sample table"); continue
    rows = list(csv.reader(open(f[0], encoding="utf-8", errors="replace"), delimiter="\t"))
    h = rows[0]
    ix = {k: [i for i, c in enumerate(h) if re.search(p, c, re.I)] for k, p in
          {"src": r"^Source Name", "rfid": r"rfid|animal id|tag", "bw": r"weight"}.items()}
    if n == 665: print("OSD-665 columns found:", {k: [h[i] for i in v] for k, v in ix.items()})
    d = {}
    for r in rows[1:]:
        if not r or not ix["src"]: continue
        d[r[ix["src"][0]]] = (r[ix["rfid"][0]] if ix["rfid"] else None, r[ix["bw"][0]] if ix["bw"] else None)
    T[n] = d
ref = 463
animals = sorted(T[ref], key=lambda s: (re.sub(r"\d+$", "", s), int(re.search(r"(\d+)$", s).group(1))))
print("\nagreement with OSD-463, per study (animals with the same tag number / same body weight):")
for n in studies:
    if n not in T: continue
    a = sum(1 for k in animals if k in T[n] and T[n][k][0] == T[ref][k][0]); b = sum(1 for k in animals if k in T[n] and T[n][k][1] == T[ref][k][1])
    print(f"  OSD-{n}: tag {a} of {len(animals)}, weight {b} of {len(animals)}")
print("\nanimal      tag 463      tag 665      weight 463  weight 665")
for k in animals: print(f"  {k:10s} {str(T[463][k][0]):12s} {str(T[665].get(k,('',''))[0]):12s} {str(T[463][k][1]):11s} {str(T[665].get(k,('',''))[1])}")
for sh in (-2, -1, 1, 2):
    hit = sum(1 for i, k in enumerate(animals) if 0 <= i + sh < len(animals) and T[665].get(k, (None,))[0] == T[463][animals[i + sh]][0])
    print(f"OSD-665's tag for an animal equals OSD-463's tag for the animal {sh:+d} rows away (in name order): {hit} of {len(animals)}")
