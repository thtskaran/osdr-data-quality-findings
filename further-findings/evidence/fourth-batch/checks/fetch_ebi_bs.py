import sys, os, json, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = ROOT + "/downloads"
os.makedirs(OUT, exist_ok=True)
UA = "research-client/1.0"
want = {}
for n in studies():
    S, A = load_study(n)
    for f, h, b in S:
        for r in b:
            for a_ in accs(" ".join(r)):
                if acc_type(a_) in ("SAMD", "SAMEA"): want.setdefault(a_, set()).add(n)
print(len(want), "accessions", flush=True)
for a_ in sorted(want):
    p = f"{OUT}/{a_}.json"
    if os.path.exists(p): continue
    time.sleep(0.4)
    try:
        req = urllib.request.Request(f"https://www.ebi.ac.uk/biosamples/samples/{a_}", headers={"User-Agent": UA, "Accept": "application/json"})
        d = urllib.request.urlopen(req, timeout=60).read()
        open(p, "wb").write(d)
    except Exception as e:
        print("ERR", a_, repr(e)[:80], flush=True)
print("done", flush=True)
