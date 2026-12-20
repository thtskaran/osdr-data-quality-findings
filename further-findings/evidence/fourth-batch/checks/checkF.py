import sys, csv, collections, re, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
SKIPF = re.compile(r"multiqc|\.html$|report|^not available$|^n/a$|^na$|^$", re.I)
rows = []; hits = []
def tag_of(s):
    t = re.split(r"[_ ]", s)[-1]
    return t if re.fullmatch(r"[A-Za-z]{1,3}\d{1,4}", t) else None
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    rec = dict(study=f"OSD-{n}", raw_files_checked=0, files_on_multi_samples=0, acc_on_multi_samples_assay=0, acc_on_multi_samples_sample=0,
               tag_across_groups=0, md5_files=0, md5_dup_groups=0, md5_dup_distinct_samples=0)
    f2s = collections.defaultdict(set); a2s = collections.defaultdict(set); s2s = collections.defaultdict(set)
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for ri, r in enumerate(ab):
            sn = r[sc[0]]
            for k, c in enumerate(ah):
                if c in RAW_COLS:
                    for p in re.split(r"\s*,\s*", r[k]):
                        if not SKIPF.search(p): f2s[p].add(sn)
            for c, v in ident_cells(ah, r, "assay"):
                for a_ in accs(v): a2s[a_].add(sn)
    for f_, h, b in S:
        sc = col(h, "Sample Name")
        if not sc: continue
        for r in b:
            sn = r[sc[0]]
            for c, v in ident_cells(h, r, "sample"):
                for a_ in accs(v): s2s[a_].add(sn)
            for a_ in accs(sn): s2s[a_].add(sn)
    rec["raw_files_checked"] = len(f2s)
    for p, ss in f2s.items():
        if len(ss) > 1:
            rec["files_on_multi_samples"] += 1
            hits.append(dict(study=f"OSD-{n}", kind="raw_file_on_several_samples", key=p, samples=" | ".join(sorted(ss))[:300]))
    for a_, ss in a2s.items():
        if len(ss) > 1:
            rec["acc_on_multi_samples_assay"] += 1
            hits.append(dict(study=f"OSD-{n}", kind="accession_on_several_samples_assay", key=a_, samples=" | ".join(sorted(ss))[:300]))
    for a_, ss in s2s.items():
        if len(ss) > 1:
            rec["acc_on_multi_samples_sample"] += 1
            hits.append(dict(study=f"OSD-{n}", kind="accession_on_several_samples_sampletable", key=a_, samples=" | ".join(sorted(ss))[:300]))
    # animal tags across groups
    names = list(idx)
    bytag = collections.defaultdict(list)
    for s in names:
        t = tag_of(s)
        if t: bytag[t].append(s)
    for t, ss in bytag.items():
        grp = set()
        for s in ss:
            m = re.search(r"_(FLT|GC|BSL|VIV|CC|AEM|SYN|HLU|LAR|ISS-T)_", s)
            grp.add(m.group(1) if m else "?")
        if len(ss) > 1 and len(grp - {"?"}) > 1:
            rec["tag_across_groups"] += 1
            hits.append(dict(study=f"OSD-{n}", kind="animal_tag_in_several_groups", key=t, samples=" | ".join(ss)[:300]))
    # md5 lists
    for mp in glob.glob(f"{DATA}/OSD-{n}/*raw_md5sum*") + glob.glob(f"{DATA}/OSD-{n}/*raw*md5*"):
        pass
    seenm = set()
    for mp in sorted(set(glob.glob(f"{DATA}/OSD-{n}/*md5*"))):
        rec["md5_files"] += 1
        bym = collections.defaultdict(set)
        with open(mp, errors="replace") as fh:
            for line in fh:
                p = line.rstrip("\n").split("\t")
                if len(p) >= 2 and re.fullmatch(r"[0-9a-f]{32}", p[1].strip()):
                    if not SKIPF.search(p[0]) and not p[0].endswith(".zip"):
                        bym[p[1].strip()].add(p[0].strip())
        for m_, fs in bym.items():
            if len(fs) > 1:
                rec["md5_dup_groups"] += 1
                # distinct samples: strip read suffixes
                core = {re.sub(r"(_R[12]|_[12])?(_raw|_trimmed|_GLbulkRNAseq)*\.(fastq|fq)\.gz$", "", f) for f in fs}
                core = {re.sub(r"^GLDS-\d+_(rna_seq_|rna-seq_)?", "", c) for c in core}
                if len(core) > 1:
                    rec["md5_dup_distinct_samples"] += 1
                    hits.append(dict(study=f"OSD-{n}", kind="identical_md5_different_files", key=os.path.basename(mp) + ":" + m_, samples=" | ".join(sorted(fs))[:300]))
    rows.append(rec)
with open(OUT + "/F_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open(OUT + "/F_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","kind","key","samples"]); w.writeheader(); w.writerows(hits)
for k in ["raw_files_checked","files_on_multi_samples","acc_on_multi_samples_assay","acc_on_multi_samples_sample","tag_across_groups","md5_files","md5_dup_groups","md5_dup_distinct_samples"]:
    print(k, sum(r[k]>0 for r in rows), sum(r[k] for r in rows))
