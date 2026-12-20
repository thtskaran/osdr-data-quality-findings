import sys, os, re, csv, time, json, urllib.request, urllib.parse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = ROOT + "/downloads"
os.makedirs(OUT, exist_ok=True)
UA = "research-client/1.0"
def get(url):
    time.sleep(0.4)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=180) as r: return r.read().decode("utf-8", "replace")
EXPS = ("SRX", "ERX", "DRX"); SAMS = ("SRS", "ERS", "DRS", "SAMN", "SAMD", "SAMEA"); RUNS = ("SRR", "ERR", "DRR")
rows = []; flags = []
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    sside = collections.defaultdict(set)
    for sn, lst in idx.items():
        for f, h, r in lst:
            for c, v in ident_cells(h, r, "sample"):
                for a_ in accs(v): sside[sn].add(a_)
            for a_ in accs(sn): sside[sn].add(a_)
    aside = collections.defaultdict(set)
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for r in ab:
            for c, v in ident_cells(ah, r, "assay"):
                for a_ in accs(v): aside[r[sc[0]]].add(a_)
    runs = {a_ for s in aside.values() for a_ in s if acc_type(a_) in RUNS}
    ex = {a_ for s in sside.values() for a_ in s if acc_type(a_) in EXPS + SAMS}
    if not runs or not ex: continue
    p = f"{OUT}/OSD-{n}.tsv"
    if not os.path.exists(p):
        rl = sorted(runs); data = ""
        try:
            for i in range(0, len(rl), 100):
                # accession list via POST-free GET: query by run accession OR
                q = "run_accession=" + "%20OR%20run_accession=".join(rl[i:i+100])
                url = "https://www.ebi.ac.uk/ena/portal/api/search?result=read_run&fields=run_accession,experiment_accession,sample_accession,secondary_sample_accession,sample_title,experiment_title&format=tsv&query=" + urllib.parse.quote(q.replace("%20OR%20", " OR "))
                t = get(url)
                data += t if i == 0 else "\n".join(t.split("\n")[1:])
        except Exception as e:
            print("ERR", n, repr(e)[:120]); continue
        open(p, "w").write(data)
    m = {}
    for line in open(p).read().splitlines()[1:]:
        c = line.split("\t")
        if len(c) >= 5: m[c[0]] = dict(exp=c[1], sam=c[2], sec=c[3], title=c[4] if len(c) > 4 else "")
    rec = dict(study=f"OSD-{n}", samples=len(sside), rows_compared=0, rows_agree=0, rows_disagree=0, runs_not_in_ena=len(runs - set(m)))
    for sn in sside:
        if sn not in aside: continue
        sacc = {a_ for a_ in sside[sn] if acc_type(a_) in EXPS + SAMS}
        aruns = [a_ for a_ in aside[sn] if acc_type(a_) in RUNS and a_ in m]
        if not sacc or not aruns: continue
        rec["rows_compared"] += 1
        ena_acc = set()
        for r_ in aruns: ena_acc |= {m[r_]["exp"], m[r_]["sam"], m[r_]["sec"]}
        # families comparable: if any sample-side acc is among ENA's (exp/sample/secondary) -> agree; need same family present
        if sacc & ena_acc: rec["rows_agree"] += 1
        else:
            rec["rows_disagree"] += 1
            flags.append(dict(study=f"OSD-{n}", sample_name=sn, sample_side=";".join(sorted(sacc)), assay_runs=";".join(sorted(aruns)), ena_experiment_sample=";".join(sorted(ena_acc))))
    rows.append(rec)
with open("ena_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open("ena_flags.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","sample_name","sample_side","assay_runs","ena_experiment_sample"]); w.writeheader(); w.writerows(flags)
print("studies", len(rows), "compared rows", sum(r["rows_compared"] for r in rows), "disagree", sum(r["rows_disagree"] for r in rows), "studies disagree", sum(r["rows_disagree"]>0 for r in rows))
