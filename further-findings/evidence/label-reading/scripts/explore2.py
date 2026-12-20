import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
gsm = set()
for p in glob.glob(EXT+"/geo/GSE*.txt"):
    for l in open(p, errors="replace"):
        if l.startswith("^SAMPLE"): gsm.add(l.split("=")[1].strip())
sam = set()
for p in glob.glob(EXT+"/geo/biosample_*.xml"):
    sam |= set(re.findall(r'<BioSample [^>]*accession="(SAM\w+)"', open(p, errors="replace").read()))
for p in glob.glob(EXT+"/ebi_biosamples/*.json"): sam.add(os.path.basename(p)[:-5])
ena = {}
for p in glob.glob(EXT+"/ena/OSD-*.tsv"):
    if "srx" in p: continue
    for r in csv.DictReader(open(p), delimiter="\t"):
        for k in ("run_accession","experiment_accession","sample_accession","secondary_sample_accession"):
            if r.get(k): ena[r[k]] = r
print(len(gsm), len(sam), len(ena))
miss = collections.defaultdict(lambda: collections.Counter()); have = collections.defaultdict(lambda: collections.Counter())
samples_no = {}
for n in studies():
    sa = sample_accessions(n)
    for sn, d in sa.items():
        for a_, w in d.items():
            t = acc_type(a_); fam = FAMILY[t]
            ok = (a_ in gsm) if fam=="geo" else (a_ in sam) if fam=="biosample" else (a_ in ena)
            (have if ok else miss)[n][fam] += 1
tot = collections.Counter()
for n in miss:
    for f, v in miss[n].items(): tot[f]+=v
print("missing accessions by fam", tot, "studies", len(miss))
for n in sorted(miss): print(n, dict(miss[n]), dict(have[n]))
