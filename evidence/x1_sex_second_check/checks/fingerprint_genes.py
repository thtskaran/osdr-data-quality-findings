"""Pick N highly expressed, between-sample-variable autosomal genes from a processed count table, fetch their CDS from Ensembl,
write json {gene_id: {seq}} for the fingerprint scan. Usage: fingerprint_genes.py counts.csv out.json N"""
import sys, json, time, urllib.request, pandas as pd, numpy as np
UA = {"User-Agent": "research-client/1.0 (research@example.org)", "Accept": "application/json"}
def get(u):
    time.sleep(0.35); return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read().decode())
c = pd.read_csv(sys.argv[1], index_col=0); c.index = c.index.astype(str).str.replace(r"\..*$", "", regex=True)
cpm = c / c.sum() * 1e6
m = cpm.mean(axis=1); cv = cpm.std(axis=1) / (m + 1e-9)
cand = cpm[(m > 400)].assign(cv=cv).sort_values("cv", ascending=False).index[:int(sys.argv[3])]
out = {}
for g in cand:
    try:
        j = get(f"https://rest.ensembl.org/lookup/id/{g}?expand=1")
        if j.get("seq_region_name") in ("X", "Y", "MT"): continue
        tr = j["Transcript"]; t = ([x for x in tr if x.get("is_canonical")] or tr)[0]
        s = get(f"https://rest.ensembl.org/sequence/id/{t['id']}?type=cdna;content-type=application/json")["seq"]
        out[g] = {"seq": s, "name": j.get("display_name")}
    except Exception as e:
        print("skip", g, e)
json.dump(out, open(sys.argv[2], "w")); print(len(out), "genes", [v["name"] for v in out.values()][:40])
