# Fetch BioSample records (EBI BioSamples, JSON) for (a) SAM* accessions NASA lists but the audit did not fetch,
# (b) the BioSample that ENA maps to NASA-listed runs/experiments/samples where no GEO sample record exists. Resumable; <=3 requests/s.
import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
import time, urllib.request
OUT = EXT2 + "/biosample"; os.makedirs(OUT, exist_ok=True)
gsm = set()
for p in glob.glob(EXT+"/geo/GSE*.txt") + glob.glob(EXT2+"/geo/GSM*.txt"):
    for l in open(p, errors="replace"):
        if l.startswith("^SAMPLE"): gsm.add(l.split("=")[1].strip())
sam = set(os.path.basename(p)[:-5] for p in glob.glob(EXT+"/ebi_biosamples/*.json") + glob.glob(OUT+"/*.json"))
for p in glob.glob(EXT+"/geo/biosample_OSD-*.xml"):
    sam |= set(re.findall(r'<BioSample [^>]*accession="(SAMN\w+)"', open(p, errors="replace").read()))
ena = {}
for p in glob.glob(EXT+"/ena/OSD-*.tsv") + glob.glob(EXT2+"/ena/*.tsv"):
    if "srx" in p or os.path.basename(p).startswith("sample"): continue
    for r in csv.DictReader(open(p), delimiter="\t"):
        for k in ("run_accession","experiment_accession","secondary_sample_accession","sample_accession"):
            if r.get(k): ena.setdefault(r[k], set()).add(r["sample_accession"])
want = set()
for n in studies():
    for sn, d in sample_accessions(n).items():
        fams = {FAMILY[acc_type(a_)] for a_ in d}
        for a_ in d:
            if FAMILY[acc_type(a_)] == "biosample" and a_ not in sam: want.add(a_)
        if not (d.keys() & gsm) and "biosample" not in fams:
            for a_ in d:
                for s in ena.get(a_, ()):
                    if s and s.startswith("SAM") and s not in sam: want.add(s)
print(len(want), "BioSample records to fetch", flush=True)
import threading, hashlib
from concurrent.futures import ThreadPoolExecutor
NC = EXT2 + "/biosample_ncbi"; os.makedirs(NC, exist_ok=True)
lock = threading.Lock(); last = [0.0]; cnt = collections.Counter()
def throttle():
    with lock:
        w = last[0] + 0.36 - time.time()
        if w > 0: time.sleep(w)
        last[0] = time.time()
# SAMN: NCBI efetch in chunks of 100 (records are correct for SAMN; the earlier audit found them wrong for SAMD, so SAMD/SAMEA go to EBI)
samn = sorted(a for a in want if a.startswith("SAMN") and not os.path.exists(f"{OUT}/{a}.json"))
for i in range(0, len(samn), 100):
    ch = samn[i:i+100]; p = f"{NC}/chunk_{ch[0]}_{len(ch)}.xml"
    if os.path.exists(p): continue
    throttle()
    try:
        d = urllib.request.urlopen(urllib.request.Request("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=biosample&retmode=xml&id=" + ",".join(ch) + "&tool=research-client&email=<contact address omitted>", headers={"User-Agent": UA}), timeout=180).read()
        open(p, "wb").write(d); cnt["ncbi_chunks"] += 1
    except Exception as e:
        cnt["err"] += 1; print("ERR chunk", ch[0], repr(e)[:80], flush=True)
print("ncbi done", dict(cnt), flush=True)
def one(a_):
    p = f"{OUT}/{a_}.json"
    if os.path.exists(p): return
    throttle()
    try:
        d = urllib.request.urlopen(urllib.request.Request(f"https://www.ebi.ac.uk/biosamples/samples/{a_}", headers={"User-Agent": UA, "Accept": "application/json"}), timeout=60).read()
        open(p, "wb").write(d); cnt["ebi"] += 1
    except Exception as e:
        cnt["err"] += 1; print("ERR", a_, repr(e)[:80], flush=True)
with ThreadPoolExecutor(12) as ex: list(ex.map(one, sorted(a for a in want if not a.startswith("SAMN"))))
print("done", dict(cnt), flush=True)
