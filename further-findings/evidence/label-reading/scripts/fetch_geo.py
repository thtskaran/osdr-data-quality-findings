# Fetch GEO sample records (GSM) that NASA lists but the earlier audit did not fetch. Resumable; <=3 requests/s.
import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
import time, urllib.request
OUT = EXT2 + "/geo"; os.makedirs(OUT, exist_ok=True)
have = set()
for p in glob.glob(EXT+"/geo/GSE*.txt"):
    for l in open(p, errors="replace"):
        if l.startswith("^SAMPLE"): have.add(l.split("=")[1].strip())
want = {}
for n in studies():
    for sn, d in sample_accessions(n).items():
        for a_ in d:
            if acc_type(a_) == "GSM" and a_ not in have: want.setdefault(a_, set()).add(n)
print(len(want), "GSM to fetch", flush=True)
import threading
from concurrent.futures import ThreadPoolExecutor
lock = threading.Lock(); last = [0.0]; cnt = collections.Counter()
def one(g):
    p = f"{OUT}/{g}.txt"
    if os.path.exists(p): return
    with lock:   # global throttle: at most 3 requests per second
        w = last[0] + 0.36 - time.time()
        if w > 0: time.sleep(w)
        last[0] = time.time()
    try:
        req = urllib.request.Request(f"https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={g}&targ=self&form=text&view=brief", headers={"User-Agent": UA})
        d = urllib.request.urlopen(req, timeout=120).read()
        open(p, "wb").write(d); cnt["done"] += 1
    except Exception as e:
        cnt["err"] += 1; print("ERR", g, repr(e)[:100], flush=True)
        if "404" in repr(e): open(p, "wb").write(b"")
    if cnt["done"] % 200 == 0: print("progress", dict(cnt), flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(one, sorted(want)))
print("geo done", dict(cnt), flush=True)
