"""Fetch canonical cDNA of sex-marker genes (and their X-linked gametologs) from Ensembl REST and
build k-mer sets. Usage: fetch_markers.py <species: mouse|human> <outdir>
Writes markers_<species>.json: {gene: {"role": "X"|"Y"|"Xhom", "seq": cdna}}"""
import sys, json, time, urllib.request, os
UA = {"User-Agent": "research-client/1.0 (research@example.org)", "Accept": "application/json"}
SP = {"mouse": ("mus_musculus", {"X": ["Xist"], "Y": ["Ddx3y", "Kdm5d", "Eif2s3y", "Uty", "Zfy1", "Zfy2"],
                                  "Xhom": ["Ddx3x", "Kdm5c", "Eif2s3x", "Kdm6a", "Zfx"]}),
      "human": ("homo_sapiens", {"X": ["XIST"], "Y": ["DDX3Y", "KDM5D", "UTY", "EIF1AY", "RPS4Y1", "USP9Y", "ZFY"],
                                  "Xhom": ["DDX3X", "KDM5C", "KDM6A", "EIF1AX", "RPS4X", "USP9X", "ZFX"]})}
def get(url):
    time.sleep(0.4)
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode()
sp, groups = SP[sys.argv[1]]
out = {}
for role, genes in groups.items():
    for g in genes:
        j = json.loads(get(f"https://rest.ensembl.org/lookup/symbol/{sp}/{g}?expand=1"))
        tr = j["Transcript"]
        can = [t for t in tr if t.get("is_canonical")] or sorted(tr, key=lambda t: -t.get("length", 0))[:1]
        t = can[0]
        seq = json.loads(get(f"https://rest.ensembl.org/sequence/id/{t['id']}?type=cdna;content-type=application/json"))["seq"]
        cds = ""
        if role != "X":   # coding genes: also keep the coding sequence (3'UTRs carry repeats that give false k-mer hits)
            try: cds = json.loads(get(f"https://rest.ensembl.org/sequence/id/{t['id']}?type=cds;content-type=application/json"))["seq"]
            except Exception as e: print("no cds", g, e)
        out[g] = {"role": role, "gene_id": j["id"], "transcript": t["id"], "chrom": j["seq_region_name"], "seq": seq, "cds": cds}
        print(g, role, j["id"], t["id"], j["seq_region_name"], len(seq), flush=True)
json.dump(out, open(os.path.join(sys.argv[2], f"markers_{sys.argv[1]}.json"), "w"))
