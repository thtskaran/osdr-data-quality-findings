import sys, os, csv, time, urllib.request, re
ROOT = "."
OUT = ROOT + "/downloads"
os.makedirs(OUT, exist_ok=True)
UA = "research-client/1.0"
def get(url):
    time.sleep(0.4)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=180) as r: return r.read()
here = os.path.dirname(os.path.abspath(__file__))
gses = set()
for r in csv.DictReader(open(here + "/archive_ids.csv")):
    for g in r["gse"].split(";"):
        if g: gses.add(g)
print(len(gses), "series", flush=True)
for g in sorted(gses):
    p = f"{OUT}/{g}.txt"
    if os.path.exists(p) and os.path.getsize(p) > 0: continue
    try:
        d = get(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={g}&targ=gsm&form=text&view=brief")
        open(p, "wb").write(d)
    except Exception as e:
        print("ERR", g, repr(e)[:100], flush=True)
print("geo done", flush=True)
# BioSample via efetch for SAM* accessions in sample tables
sys.path.insert(0, here)
from isalib import *
for n in studies():
    S, A = load_study(n)
    ids = set()
    for f, h, b in S:
        for r in b:
            for c, v in ident_cells(h, r, "sample"):
                for a_ in accs(v):
                    if acc_type(a_) in ("SAMN", "SAMD", "SAMEA"): ids.add(a_)
            for a_ in accs(" ".join(r)):
                if acc_type(a_) in ("SAMN", "SAMD", "SAMEA"): ids.add(a_)
    if not ids: continue
    p = f"{OUT}/biosample_OSD-{n}.xml"
    if os.path.exists(p) and os.path.getsize(p) > 0: continue
    ids = sorted(ids)
    chunks = [ids[i:i+100] for i in range(0, len(ids), 100)]
    data = b""
    for ch in chunks:
        try:
            data += get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=biosample&retmode=xml&id=" + ",".join(ch) + "&tool=research-client&email=<contact address omitted>")
        except Exception as e:
            print("ERR biosample", n, repr(e)[:100], flush=True)
    open(p, "wb").write(data)
    print("biosample", n, len(ids), len(data), flush=True)
print("all done", flush=True)
