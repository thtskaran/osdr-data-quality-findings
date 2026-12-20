import sys, csv, collections, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
OUT = os.path.dirname(os.path.abspath(__file__))
def base(u):
    u = u.split("file=")[-1] if "file=" in u else u
    u = u.split("/")[-1]
    return u
def nf(u):
    u = base(u).lower()
    u = re.sub(r"^(glds|osd)-\d+_(rna[-_]seq_|microarray_|array_)?", "", u)
    return u
rows_out = []; hits = []
for n in studies():
    rs = runsheets(n)
    if not rs: continue
    S, A = load_study(n)
    idx = sample_index(S)
    # assay rows by sample name
    arows = collections.defaultdict(list)
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for r in ab:
            files = []; layout = ""; spike = ""
            for k, c in enumerate(ah):
                if c in RAW_COLS:
                    files += [p for p in re.split(r"\s*,\s*", r[k]) if p and p.lower() not in ("n/a","not available")]
                if c.lower() == "parameter value[library layout]": layout = r[k]
                if c.lower().startswith("parameter value[spike-in mix"): spike = r[k]
            arows[r[sc[0]]].append(dict(files=files, layout=layout, spike=spike))
    for rp in rs:
        h, b = read_csv(rp)
        hd = {c: k for k, c in enumerate(h)}
        rec = dict(study=f"OSD-{n}", runsheet=os.path.basename(rp), rows=len(b), in_isa=0, not_in_isa=0, isa_not_in_runsheet=0,
                   source_name_cmp=0, source_name_diff=0, file_cmp=0, file_diff=0, factor_cmp=0, factor_diff=0, organism_cmp=0, organism_diff=0,
                   layout_cmp=0, layout_diff=0, ercc_cmp=0, ercc_diff=0, dup_sample_names=0, orig_name_diff=0, file_name_convention=0)
        names = [r[hd["Sample Name"]] for r in b]
        rec["dup_sample_names"] = len(names) - len(set(names))
        rec["isa_not_in_runsheet"] = len(set(arows) - set(names)) if arows else 0
        for ri, r in enumerate(b):
            sn = r[hd["Sample Name"]]
            def hit(kind, a, bb):
                hits.append(dict(study=f"OSD-{n}", runsheet=os.path.basename(rp), row=ri+2, sample_name=sn, kind=kind, runsheet_value=a[:200], isa_value=bb[:200]))
            if "Original Sample Name" in hd and r[hd["Original Sample Name"]] and r[hd["Original Sample Name"]] != sn:
                rec["orig_name_diff"] += 1
            if sn not in idx and sn not in arows:
                rec["not_in_isa"] += 1; continue
            rec["in_isa"] += 1
            if "Source Name" in hd and sn in idx:
                srcs = {rr[col(hh, "Source Name")[0]] for f, hh, rr in idx[sn] if col(hh, "Source Name")}
                rec["source_name_cmp"] += 1
                if r[hd["Source Name"]] not in srcs:
                    rec["source_name_diff"] += 1; hit("source_name", r[hd["Source Name"]], "|".join(sorted(srcs)))
            # files
            rf = []
            for c in ("read1_path", "read2_path", "Array Data File Name", "Comment[Array Data File Name]"):
                if c in hd and r[hd[c]]: rf.append(nf(r[hd[c]]))
            af = [nf(x) for ar in arows.get(sn, []) for x in ar["files"]]
            if rf and af:
                rec["file_cmp"] += 1
                ok = all(any(x == y or x.endswith(y) or y.endswith(x) or x in y for y in af) for x in rf)
                if not ok:
                    other = [sn2 for sn2, ars in arows.items() if sn2 != sn and any(all(any(x == y or x.endswith(y) or y.endswith(x) or x in y for y in [nf(z) for z in ar2["files"]]) for x in rf) for ar2 in ars)]
                    if other:
                        rec["file_diff"] += 1; hit("file_other_sample", ";".join(rf), ";".join(af) + " ## file belongs to assay row of: " + "|".join(other[:3]))
                    else:
                        rec["file_name_convention"] = rec.get("file_name_convention", 0) + 1
            # factors
            if idx.get(sn):
                for c, k in hd.items():
                    if c.startswith("Factor Value"):
                        vals = set()
                        for f, hh, rr in idx[sn]:
                            for kk in col(hh, c):
                                vals.add(rr[kk])
                                if kk + 1 < len(hh) and hh[kk + 1] == "Unit": vals.add((rr[kk] + " " + rr[kk + 1]).strip())
                        if vals:
                            rec["factor_cmp"] += 1
                            rv = norm(r[k]); okf = False
                            for v in vals:
                                nv = norm(v)
                                if rv == nv or (nv and rv.startswith(nv)) or (not nv and rv in ("nannotapplicable", "notapplicable", "")): okf = True
                            if not okf:
                                rec["factor_diff"] += 1; hit("factor:" + c, r[k], "|".join(sorted(vals)))
                if "organism" in hd:
                    vals = set()
                    for f, hh, rr in idx[sn]:
                        for kk in col(hh, "Characteristics[Organism]"): vals.add(rr[kk])
                    if vals:
                        rec["organism_cmp"] += 1
                        if norm(r[hd["organism"]]) not in {norm(v) for v in vals}:
                            rec["organism_diff"] += 1; hit("organism", r[hd["organism"]], "|".join(sorted(vals)))
            if "paired_end" in hd and arows.get(sn):
                lay = {ar["layout"].upper() for ar in arows[sn] if ar["layout"]}
                if lay:
                    rec["layout_cmp"] += 1
                    p = r[hd["paired_end"]].strip().lower() == "true"
                    if (p and "PAIRED" not in lay) or ((not p) and "SINGLE" not in lay and "PAIRED" in lay):
                        rec["layout_diff"] += 1; hit("paired_end", r[hd["paired_end"]], "|".join(lay))
            if "has_ERCC" in hd and arows.get(sn):
                sp = {ar["spike"] for ar in arows[sn]}
                if any(sp) or ("" in sp):
                    pass
        rows_out.append(rec)
with open(OUT + "/C_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys())); w.writeheader(); w.writerows(rows_out)
with open(OUT + "/C_row_hits.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","runsheet","row","sample_name","kind","runsheet_value","isa_value"]); w.writeheader(); w.writerows(hits)
print("runsheets", len(rows_out), "studies", len({r["study"] for r in rows_out}))
for k in ["not_in_isa","isa_not_in_runsheet","source_name_diff","file_diff","factor_diff","organism_diff","layout_diff","dup_sample_names","orig_name_diff"]:
    print(k, sum(r[k]>0 for r in rows_out), sum(r[k] for r in rows_out))
