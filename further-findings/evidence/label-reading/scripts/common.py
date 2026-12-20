import sys, os, re, csv, glob, json, collections
sys.path.insert(0, "fourth-batch/checks")
from isalib import *
LR = "label_reading"
EXT = ROOT + "/downloads"
EXT2 = ROOT + "/downloads"
FAMILY = {"GSM":"geo","SAMN":"biosample","SAMD":"biosample","SAMEA":"biosample","SRS":"ena_sample","ERS":"ena_sample","DRS":"ena_sample","SRR":"ena_run","ERR":"ena_run","DRR":"ena_run","SRX":"ena_exp","ERX":"ena_exp"}
def sample_accessions(n):
    """sample name -> {acc: where}, from sample table rows and assay rows (joined by Sample Name), plus the name itself."""
    S, A = load_study(n)
    out = collections.OrderedDict()
    info = {}
    for f, h, b in S:
        sc = col(h, "Sample Name")
        if not sc: continue
        for r in b:
            sn = r[sc[0]]
            d = out.setdefault(sn, {})
            for a_ in accs(sn): d.setdefault(a_, "name")
            for k, c in enumerate(h):
                if c.startswith(("Term Source", "Term Accession")): continue
                for a_ in accs(r[k]): d.setdefault(a_, "sample_table")
    for f, h, b in A:
        sc = col(h, "Sample Name")
        if not sc: continue
        for r in b:
            sn = r[sc[0]]
            if sn not in out: continue
            for k, c in enumerate(h):
                if c.startswith(("Term Source", "Term Accession")): continue
                for a_ in accs(r[k]): out[sn].setdefault(a_, "assay_table")
    return out

UA = "research-client/1.0"
def local_gsm():
    gsm = {}
    for p in sorted(glob.glob(EXT+"/geo/GSE*.txt")) + sorted(glob.glob(EXT2+"/geo/GSM*.txt")):
        pass
    return gsm
def all_nasa_accessions():
    """study -> sample -> {acc: where}"""
    return {n: sample_accessions(n) for n in studies()}
