# S4/S5: what grouping NASA's processed DE used in OSD-561 (cerebellum) and OSD-562 (hippocampus); effect of correcting euthanasia location and of cohort-matching grounds
import sys, re, pandas as pd, numpy as np
sys.path.insert(0,"second-batch/x5/checks")
from gl import *
study=sys.argv[1]; ages=sys.argv[2].split(",")  # e.g. 561 "29 week"  or 562 "12 week,29 week"
pre={"561":"GLDS-556","562":"GLDS-557"}[study]; base=f"data/OSD-{study}/{pre}_rna_seq_"
st=pd.read_csv(base+"SampleTable_GLbulkRNAseq.csv",index_col=0)["condition"]
def pretty(c): return "("+c.replace("...", " & ").replace("."," ")+")"
nasa=pd.Series({s:pretty(c)[1:-1] for s,c in st.items()})
counts=load_counts(base+"RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",list(st.index))
print("samples",counts.shape, "genes")
def parse(s):
    m=re.search(r"_(FLT|GC)_(ISS-T|LAR)_(YNG|OLD)_",s); return m.group(1),m.group(2),m.group(3)
rows=[]
corr={}; matched={}
for s in counts.columns:
    g,c,a=parse(s); age="12 week" if a=="YNG" else "29 week"
    loc="On ISS" if (g=="FLT" and c=="ISS-T") else "On Earth"
    status="Space Flight" if g=="FLT" else "Ground Control"
    corr[s]=f"{age} & {status} & {loc}"
    matched[s]=f"{age} & {status} & {c}"
d=pd.DataFrame({"nasa":nasa,"corrected":pd.Series(corr),"cohort":pd.Series(matched)})
d["wrong_location"]=d["nasa"]!=d["corrected"]
print(d[d.wrong_location].to_string())
d.to_csv(f"second-batch/x5/checks/s4_{study}_groups.csv")
# NASA's published counts
de=pd.read_csv(base+"differential_expression_GLbulkRNAseq.csv",nrows=1)
cols=[c for c in de.columns if c.startswith("Adj.p.value_") or c.startswith("Log2fc_")]
de=pd.read_csv(base+"differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL"]+cols,index_col=0)
def nasa_n(name):
    c="Adj.p.value_("+name[0]+")v("+name[1]+")"
    return int((de[c]<0.05).sum()) if c in de.columns else None
def nasa_l2fc(name):
    return de["Log2fc_("+name[0]+")v("+name[1]+")"]
out=[]
def go(label, groups, a, b, nasa_pair=None):
    ng=int((groups==a).sum()), int((groups==b).sum())
    if min(ng)<1: out.append((label,a,b,ng,None,None,None)); return
    r=run_de(counts,groups,a,b)
    rec=(label,a,b,ng,ndeg(r),None,None)
    if nasa_pair:
        n=nasa_n(nasa_pair); 
        l=nasa_l2fc(nasa_pair).reindex(r.index)
        cc=np.corrcoef(l.fillna(0),r["log2FoldChange"].fillna(0))[0,1]
        rec=(label,a,b,ng,ndeg(r),n,round(abs(cc),3))
    out.append(rec); print(rec,flush=True)
    out.append(rec); print(rec,flush=True)
for age in ages:
    GCe=f"{age} & Ground Control & On Earth"
    FI=f"{age} & Space Flight & On ISS"; FE=f"{age} & Space Flight & On Earth"
    if study=="562": go(f"NASA groups, reproduce: {age} FLT On ISS vs GC Earth", d["nasa"], GCe, FI, (GCe,FI))
    go(f"CORRECTED location, pooled GC: {age} FLT ISS-T(On ISS) vs GC", d["corrected"], GCe, FI)
    go(f"COHORT-MATCHED: {age} FLT ISS-T vs GC ISS-T", d["cohort"], f"{age} & Ground Control & ISS-T", f"{age} & Space Flight & ISS-T")
    go(f"GC ISS-T vs GC LAR: {age}", d["cohort"], f"{age} & Ground Control & ISS-T", f"{age} & Ground Control & LAR")
    if study=="561":
        go(f"CORRECTED location, pooled GC: {age} FLT LAR(On Earth) vs GC", d["corrected"], GCe, FE)
        go(f"COHORT-MATCHED: {age} FLT LAR vs GC LAR", d["cohort"], f"{age} & Ground Control & LAR", f"{age} & Space Flight & LAR")
if study=="562" and "29 week" in ages:
    go("NASA groups: 29wk GC On ISS (GO20 alone) vs GC On Earth", d["nasa"], "29 week & Ground Control & On Earth","29 week & Ground Control & On ISS",("29 week & Ground Control & On Earth","29 week & Ground Control & On ISS"))
res=pd.DataFrame(out,columns=["label","ref","test","n_ref_test","my_padj<0.05","nasa_padj<0.05","abs_corr_log2fc_with_nasa"])
res.to_csv(f"second-batch/x5/checks/s4_{study}_results_part_{ages[0][:2]}.csv",index=False)
print(res.to_string())
