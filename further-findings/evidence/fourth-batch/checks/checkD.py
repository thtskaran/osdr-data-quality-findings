import sys, csv, collections, re, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
NONSAMPLE = re.compile(r"^(ProbeID|ProbeName|ProbeUID|F|T\.stat_.*|gene_id|GO|LOCUS|count_.*_mappings|Gene|ID|id)$")
def first_line(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return next(csv.reader([f.readline()]))
META = ("ENSEMBL","SYMBOL","GENENAME","REFSEQ","ENTREZID","STRING_id","GOSLIM_IDS","ProbesetID","count_ENSEMBL_mappings","TAIR","ENTREZID","PROBEID","Probe","")
DEPREF = re.compile(r"^(Log2fc|Stat|P\.value|Adj\.p\.value|Updown|Group\.Mean|Group\.Stdev|All\.mean|All\.stdev|LRT\.p\.value|F|Significant|P\.value\.adj)[_.]", re.I)
rows = []; hits = []
for n in studies():
    d = f"{DATA}/OSD-{n}"
    sts = sorted(glob.glob(d + "/*SampleTable*GL*.csv"))
    if not sts: continue
    S, A = load_study(n)
    idx = sample_index(S)
    isa_names = set(idx) | {r[col(h,"Sample Name")[0]] for f,h,b in A if col(h,"Sample Name") for r in b}
    rsn = {}
    for rp in runsheets(n):
        h, b = read_csv(rp); hd = {c:k for k,c in enumerate(h)}
        for r in b: rsn[r[hd["Sample Name"]]] = (h, r)
    for stp in sts:
        h, b = read_csv(stp)
        names = [r[0] for r in b]
        gcol = 1 if len(h) > 1 else None
        groups = {r[0]: r[1] for r in b if len(r) > 1}
        rec = dict(study=f"OSD-{n}", sampletable=os.path.basename(stp), n_samples=len(names), not_in_isa=len([x for x in names if x not in isa_names]),
                   isa_not_in_table=len([x for x in isa_names if x not in set(names)]), not_in_runsheet=len([x for x in names if rsn and x not in rsn]),
                   tables_checked=0, tables_colset_diff=0, tables_order_diff=0, groups_n=len(set(groups.values())), factor_cmp=0, factor_missing_in_group=0,
                   partition_conflicts=0, contrast_groups_unknown=0, contrast_files=0, dup_names=len(names)-len(set(names)))
        kind = "array" if "array" in os.path.basename(stp) else "rna_seq"
        # processed table header sets
        pat = ["*Normalized_Counts*", "*VST_Counts*", "*RSEM_Unnormalized*", "*STAR_Unnormalized*", "*normalized_expression_probeset*", "*normalized_intensities_probe*", "*differential_expression*"]
        for pp in pat:
            for tp in sorted(glob.glob(d + "/" + pp + "GL*.csv")):
                if ("rRNArm" in tp) != ("rRNArm" in stp) and "rRNArm" in tp: continue
                hdr = first_line(tp)
                if "differential" in tp:
                    sc = [c for c in hdr if c not in META and not DEPREF.match(c) and not c.startswith(("Log2fc","Stat_","P.value","Adj.p","Updown","Group.","All.","Significant","LRT","F_"))]
                else:
                    sc = [c for c in hdr if c not in META]
                sc = [c for c in sc if not NONSAMPLE.match(c)]
                rec["tables_checked"] += 1
                if set(sc) != set(names):
                    rec["tables_colset_diff"] += 1
                    hits.append(dict(study=f"OSD-{n}", kind="processed_columns", file=os.path.basename(tp), detail=f"only in table: {sorted(set(sc)-set(names))[:4]}; only in SampleTable: {sorted(set(names)-set(sc))[:4]}"))
                elif sc != names and "differential" not in tp:
                    rec["tables_order_diff"] += 1
        # factor check
        facs_by_cnt = collections.Counter()
        tuples = {}
        for nm in names:
            g = norm(groups.get(nm, ""))
            vals = []
            if nm in idx:
                f_, hh, rr = idx[nm][0]
                for k, c in enumerate(hh):
                    if c.startswith("Factor Value"):
                        v = rr[k]
                        if k + 1 < len(hh) and hh[k+1] == "Unit": v = (v + " " + rr[k+1]).strip()
                        vals.append((c, rr[k], v))
            elif nm in rsn:
                hh, rr = rsn[nm]
                for k, c in enumerate(hh):
                    if c.startswith("Factor Value"): vals.append((c, rr[k], rr[k]))
            tuples[nm] = tuple(v[2] for v in vals)
            for c, v0, v in vals:
                if not norm(v0) or norm(v0) in ("notapplicable", "na", "nan"): continue
                rec["factor_cmp"] += 1
                if not (norm(v) in g or norm(v0) in g or any(norm(x) in g for x in re.split(r"\s*(?:&|,)\s*", v0) if len(norm(x)) > 2)):
                    rec["factor_missing_in_group"] += 1
                    hits.append(dict(study=f"OSD-{n}", kind="group_vs_factor", file=os.path.basename(stp), detail=f"{nm}: group='{groups.get(nm,'')}' lacks {c}='{v0}'"))
        # partition conflicts
        by_tuple = collections.defaultdict(set); by_group = collections.defaultdict(set)
        for nm in names:
            by_tuple[tuples[nm]].add(groups.get(nm, "")); by_group[groups.get(nm, "")].add(tuples[nm])
        rec["partition_conflicts"] = sum(len(v) > 1 for v in by_tuple.values()) + sum(len(v) > 1 for v in by_group.values())
        # contrasts
        for cp in glob.glob(d + "/*contrasts*GL*.csv"):
            if ("rRNArm" in cp) != ("rRNArm" in stp): continue
            hdr, brows = read_csv(cp)
            rec["contrast_files"] += 1
            gset = {norm(g) for g in groups.values()}
            for c in hdr[1:]:
                for side in re.findall(r"\((.*?)\)(?:v|$)", c) or []:
                    pass
                m = re.fullmatch(r"\((.*)\)v\((.*)\)", c)
                if m:
                    for side in m.groups():
                        if norm("(" + side + ")") not in gset and norm(side) not in gset:
                            rec["contrast_groups_unknown"] += 1
                            hits.append(dict(study=f"OSD-{n}", kind="contrast_group", file=os.path.basename(cp), detail=f"'{side}' not a SampleTable group"))
        rows.append(rec)
with open(OUT + "/D_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open(OUT + "/D_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","kind","file","detail"]); w.writeheader(); w.writerows(hits)
print("sampletables", len(rows), "studies", len({r["study"] for r in rows}))
for k in ["not_in_isa","isa_not_in_table","not_in_runsheet","tables_colset_diff","tables_order_diff","factor_missing_in_group","partition_conflicts","contrast_groups_unknown","dup_names"]:
    print(k, sum(r[k]>0 for r in rows), sum(r[k] for r in rows))
