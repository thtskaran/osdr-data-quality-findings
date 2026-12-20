# S5: are the two ground-control cohorts (killed with the on-orbit group = ISS-T; killed with the returned group = LAR) different, and what does pooling them do?
import sys, re, itertools, pandas as pd, numpy as np
from scipy import stats
sys.path.insert(0,"second-batch/x5/checks")
from gl import *
tissue=sys.argv[1]   # heart | kidney
osd,pre,cf,de_f={"heart":("580","GLDS-573","GLDS-573_rna_seq_RSEM_Unnormalized_Counts.csv","GLDS-573_rna_seq_differential_expression_GLbulkRNAseq.csv"),
                 "kidney":("771","GLDS-674","GLDS-674_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv","GLDS-674_rna_seq_differential_expression_GLbulkRNAseq.csv")}[tissue]
b=f"data/OSD-{osd}/"
st=pd.read_csv(b+f"{pre}_rna_seq_SampleTable_GLbulkRNAseq.csv",index_col=0)["condition"]
counts=load_counts(b+cf,list(st.index))
def parse(s):
    m=re.search(r"_(BSL|FLT|GC|VIV)_(ISS-T|LAR)_(YNG|OLD)_",s); return m.group(1),m.group(2),m.group(3)
meta=pd.DataFrame([parse(s) for s in counts.columns],index=counts.columns,columns=["grp","cohort","age"])
meta["nasa"]=st
print(tissue,"samples:",counts.shape)
print("\n== NASA sample table: group -> cohort composition (who is in each group)")
print(pd.crosstab(meta["nasa"],meta["cohort"]).to_string())
print("\n== NASA group vs name-derived age (YNG=12 wk, OLD=29 wk)")
print(pd.crosstab(meta["nasa"],meta["age"]).to_string())
# ---- GC ISS-T vs GC LAR
size=None
def norm(c):
    lg=np.log(c.replace(0,np.nan)); ref=lg.mean(axis=1); ok=ref.notna()
    sf=np.exp((lg[ok].sub(ref[ok],axis=0)).median(axis=0)); return c.div(sf,axis=1)
nc=norm(counts)
keepg=(counts>=10).sum(axis=1)>=5
L=np.log2(nc[keepg]+1)
rows=[]
for age in ("YNG","OLD"):
    gc=meta[(meta.grp=="GC")&(meta.age==age)]
    a=gc[gc.cohort=="ISS-T"].index.tolist(); c_=gc[gc.cohort=="LAR"].index.tolist()
    ids=a+c_
    X=L[ids].values
    def nsig(lab):
        t=stats.ttest_ind(X[:,lab],X[:,~lab],axis=1,equal_var=False); p=np.nan_to_num(t.pvalue,nan=1.0)
        return int((p<0.001).sum()), int((p<0.01).sum())
    real=np.zeros(len(ids),bool); real[:len(a)]=True
    r001,r01=nsig(real)
    nulls=[]
    for comb in itertools.combinations(range(len(ids)),len(a)):
        lab=np.zeros(len(ids),bool); lab[list(comb)]=True
        if (lab==real).all() or (~lab==real).all(): continue
        nulls.append(nsig(lab))
    nulls=np.array(nulls)
    # DESeq2
    g=pd.Series({s:("ISS" if s in a else "LAR") for s in ids})
    res=run_de(counts,g,"LAR","ISS")
    p_perm=float((np.sum(nulls[:,0]>=r001)+1)/(len(nulls)+1))
    row=dict(tissue=tissue,age=age,n_ISS_T_GC=len(a),n_LAR_GC=len(c_),deseq2_padj05=ndeg(res),deseq2_padj01=ndeg(res,0.01),welch_p001=r001,null_p001_median=float(np.median(nulls[:,0])),null_p001_95pct=float(np.percentile(nulls[:,0],95)),perm_p_count=p_perm,n_perm=len(nulls))
    rows.append(row); print(row,flush=True)
    res.to_csv(f"second-batch/x5/checks/s5_{tissue}_{age}_GC_ISST_vs_LAR.csv")
pd.DataFrame(rows).to_csv(f"second-batch/x5/checks/s5_{tissue}_gc_cohorts.csv",index=False)
# ---- flight vs ground: pooled (NASA) vs cohort-matched
de=pd.read_csv(b+de_f,nrows=1)
need=[c for c in de.columns if c.startswith("Adj.p.value_")]
de=pd.read_csv(b+de_f,usecols=["ENSEMBL"]+need,index_col=0)
rows2=[]
for age,agelab in (("YNG","12 week"),("OLD","29 week")):
    for fc,loc in (("ISS-T","On ISS"),("LAR","On Earth")):
        fl=meta[(meta.grp=="FLT")&(meta.age==age)&(meta.cohort==fc)].index.tolist()
        gm=meta[(meta.grp=="GC")&(meta.age==age)&(meta.cohort==fc)].index.tolist()
        gp=meta[(meta.grp=="GC")&(meta.age==age)].index.tolist()
        go_=meta[(meta.grp=="GC")&(meta.age==age)&(meta.cohort!=fc)].index.tolist()
        out=dict(tissue=tissue,age=age,flight_cohort=fc,n_flight=len(fl))
        for lab,gs in (("matched",gm),("pooled",gp),("other_cohort_only",go_)):
            g=pd.Series({**{s:"F" for s in fl},**{s:"G" for s in gs}})
            r=run_de(counts,g,"F","G"); out[f"n_GC_{lab}"]=len(gs); out[f"deseq2_padj05_{lab}"]=ndeg(r)
            if lab=="matched": rm=set(r.index[r.padj<0.05])
            if lab=="pooled": rp=set(r.index[r.padj<0.05])
        out["overlap_matched_pooled"]=len(rm&rp); out["only_matched"]=len(rm-rp); out["only_pooled"]=len(rp-rm)
        nasa_c=f"Adj.p.value_({agelab} & Ground Control & On Earth)v({agelab} & Space Flight & {loc})"
        out["nasa_published_padj05_nasa_groups"]=int((de[nasa_c]<0.05).sum()) if nasa_c in de.columns else None
        rows2.append(out); print(out,flush=True)
pd.DataFrame(rows2).to_csv(f"second-batch/x5/checks/s5_{tissue}_flight_pooling.csv",index=False)
