import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
rows = []
for n in studies():
    s, a, i = isa_files(n)
    txt = ""
    for p in i: txt += open(p, errors="replace").read() + "\n"
    for p in s: 
        h, b = read_tab(p); txt += " ".join(" ".join(r) for r in b[:3])
    gse = sorted(set(re.findall(r"\bGSE\d{3,}\b", txt)))
    emtab = sorted(set(re.findall(r"\bE-[A-Z]{4}-\d+\b", txt)))
    prj = sorted(set(re.findall(r"\b(?:PRJ[NED][A-Z]\d+)\b", txt)))
    # also from sample/assay tables
    gsm = 0
    S, A = load_study(n)
    for f, h, b in S + A:
        for r in b[:400]:
            gsm += len(re.findall(r"GSM\d+", " ".join(r)))
    rows.append(dict(study=f"OSD-{n}", gse=";".join(gse), arrayexpress=";".join(emtab), bioproject=";".join(prj), gsm_mentions=gsm))
with open("archive_ids.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("with GSE", sum(1 for r in rows if r["gse"]), "with GSM mentions", sum(1 for r in rows if r["gsm_mentions"]), "with EMTAB", sum(1 for r in rows if r["arrayexpress"]), "with PRJ", sum(1 for r in rows if r["bioproject"]))
