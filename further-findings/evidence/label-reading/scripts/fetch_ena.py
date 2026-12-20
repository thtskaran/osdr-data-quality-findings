# Fetch ENA records (runs, experiments, samples) that NASA lists but the earlier audit did not fetch. Batched search API; resumable; <=3 requests/s.
import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
import time, urllib.request, urllib.parse
OUT = EXT2 + "/ena"; os.makedirs(OUT, exist_ok=True)
have = set()
for p in glob.glob(EXT+"/ena/OSD-*.tsv"):
    if "srx" in p: continue
    for r in csv.DictReader(open(p), delimiter="\t"):
        for k in ("run_accession","experiment_accession","secondary_sample_accession"):
            if r.get(k): have.add(r[k])
want = {"run": set(), "exp": set(), "sample": set()}
for n in studies():
    for sn, d in sample_accessions(n).items():
        for a_ in d:
            t = acc_type(a_)
            if a_ in have: continue
            if t in ("SRR","ERR","DRR"): want["run"].add(a_)
            elif t in ("SRX","ERX"): want["exp"].add(a_)
            elif t in ("SRS","ERS","DRS"): want["sample"].add(a_)
print({k: len(v) for k, v in want.items()}, flush=True)
F_RUN = "run_accession,experiment_accession,sample_accession,secondary_sample_accession,study_accession,sample_title,experiment_title,sample_alias,experiment_alias,library_name,scientific_name,run_alias"
F_EXP = "experiment_accession,sample_accession,secondary_sample_accession,study_accession,sample_title,experiment_title,sample_alias,experiment_alias,library_name,scientific_name"
F_SAM = "sample_accession,secondary_sample_accession,sample_alias,sample_title,description,scientific_name,tax_id,center_name"
def get(result, field, ids, fields, tag):
    ids = sorted(ids)
    for i in range(0, len(ids), 50):
        ch = ids[i:i+50]
        p = f"{OUT}/{tag}_{ch[0]}_{len(ch)}.tsv"
        if os.path.exists(p): continue
        q = " OR ".join(f"{field}={x}" for x in ch)
        url = "https://www.ebi.ac.uk/ena/portal/api/search?" + urllib.parse.urlencode({"result": result, "query": q, "fields": fields, "format": "tsv", "limit": 0})
        time.sleep(0.4)
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180).read()
            open(p, "wb").write(d)
        except Exception as e:
            print("ERR", tag, ch[0], repr(e)[:100], flush=True)
    print("done", tag, len(ids), flush=True)
get("read_run", "run_accession", want["run"], F_RUN, "run")
get("read_experiment", "experiment_accession", want["exp"], F_EXP, "exp")
get("sample", "secondary_sample_accession", want["sample"], F_SAM, "sample")
# sample records for every sample accession found above or in the earlier audit's ENA tables
sams = set()
for p in glob.glob(OUT + "/*.tsv") + [x for x in glob.glob(EXT+"/ena/OSD-*.tsv") if "srx" not in x]:
    for r in csv.DictReader(open(p), delimiter="\t"):
        if r.get("sample_accession"): sams.add(r["sample_accession"])
sams -= {r["sample_accession"] for p in glob.glob(OUT+"/sample_*.tsv") for r in csv.DictReader(open(p), delimiter="\t")}
get("sample", "sample_accession", sams, F_SAM, "samplebyacc")
print("all done", flush=True)
