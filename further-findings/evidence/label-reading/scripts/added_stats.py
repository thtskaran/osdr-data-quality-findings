import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
def gsm_in(paths):
    s = set()
    for p in paths:
        if not os.path.getsize(p): continue
        for l in open(p, errors="replace"):
            if l.startswith("^SAMPLE"): s.add(l.split("=")[1].strip())
    return s
old_gsm = gsm_in(glob.glob(EXT+"/geo/GSE*.txt")); new_gsm = gsm_in(glob.glob(EXT2+"/geo/GSM*.txt"))
old_bs = set(os.path.basename(p)[:-5] for p in glob.glob(EXT+"/ebi_biosamples/*.json"))
for p in glob.glob(EXT+"/geo/biosample_OSD-*.xml"): old_bs |= set(re.findall(r'<BioSample [^>]*accession="(SAMN\w+)"', open(p, errors="replace").read()))
new_bs = set(os.path.basename(p)[:-5] for p in glob.glob(EXT2+"/biosample/*.json"))
for p in glob.glob(EXT2+"/biosample_ncbi/*.xml"): new_bs |= set(re.findall(r'<BioSample [^>]*accession="(SAMN\w+)"', open(p, errors="replace").read()))
def ena_keys(paths, skipsample):
    s = set()
    for p in paths:
        if "srx" in p: continue
        for r in csv.DictReader(open(p, errors="replace"), delimiter="\t"):
            for k in ("run_accession","experiment_accession","sample_accession","secondary_sample_accession"):
                if r.get(k): s.add(r[k])
    return s
old_ena = ena_keys(glob.glob(EXT+"/ena/OSD-*.tsv"), False)
new_ena = ena_keys([p for p in glob.glob(EXT2+"/ena/*.tsv") if not os.path.basename(p).startswith("sample")], False)
acc_new = collections.defaultdict(set); acc_all = collections.defaultdict(set)
for n in studies():
    for sn, d in sample_accessions(n).items():
        for a_ in d:
            f = FAMILY[acc_type(a_)]
            acc_all[f].add(a_)
            if f == "geo" and a_ in new_gsm and a_ not in old_gsm: acc_new[f].add((n, a_))
            if f == "biosample" and a_ in new_bs and a_ not in old_bs: acc_new[f].add((n, a_))
            if f.startswith("ena") and a_ in new_ena and a_ not in old_ena: acc_new[f].add((n, a_))
for f, v in acc_new.items(): print(f, "NASA-listed accessions added:", len({a for _, a in v}), "in studies:", len({n for n, _ in v}))
print("all studies with any added NASA-listed record:", len({n for v in acc_new.values() for n, _ in v}))
print("requested files: GSM", len(glob.glob(EXT2+"/geo/GSM*.txt")), "got records", len(new_gsm), "; ENA batch files", len(glob.glob(EXT2+"/ena/*.tsv")), "; biosample records", len(new_bs), "(of which NCBI SAMN", len([a for a in new_bs if a.startswith("SAMN")]), ")")
print("ENA new keys", len(new_ena))
