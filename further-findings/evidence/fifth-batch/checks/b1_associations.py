import pandas as pd, numpy as np, re
from scipy.stats import fisher_exact, chi2_contingency, mannwhitneyu
ROOT="."; CK=ROOT+"/fifth-batch/checks/"
sh=pd.read_csv(CK+"a1_shares_osd379.csv",index_col=0)
isa=ROOT+"/data/OSD-379/OSD-379_metadata_OSD-379-ISA/"
s=pd.read_csv(isa+"s_OSD-379.txt",sep="\t",dtype=str).set_index("Sample Name")
a=pd.read_csv(isa+"a_OSD-379_transcription-profiling_rna-sequencing-(rna-seq)_Illumina NovaSeq.txt",sep="\t",dtype=str).set_index("Sample Name")
d=pd.DataFrame(index=sh.index)
d["muscle"]=sh.muscle; d["flag"]=sh.flag_muscle
d["group"]=s["Factor Value[Spaceflight]"]; d["age"]=s["Factor Value[Age]"]
d["arm"]=[("LAR" if "_LAR_" in i else "ISS-T") for i in d.index]
d["dissection_cond"]=s["Factor Value[Dissection Condition]"]
d["euth_date"]=s["Comment[Euthanasia Dates]"]; d["diss_date"]=s["Comment[Dissection Dates]"]
d["source"]=s["Source Name"]
d["libprep"]=a["Comment[Library Prep Date]"]; d["spike"]=a["Parameter Value[Spike-in Mix Number]"]; d["qa_assay"]=a["Parameter Value[QA Assay]"]
for c,n in [("Parameter Value[QA Score]","rin"),("Parameter Value[Fragment Size]","frag"),("Parameter Value[Read Depth]","depth"),("Parameter Value[rRNA Contamination]","rrna")]:
    d[n]=pd.to_numeric(a[c],errors="coerce")
d["cohort"]=d.group+"|"+d.age+"|"+d.arm
d.to_csv(CK+"b1_sample_table_osd379.csv")
print("flagged",d.flag.sum(),"of",len(d))
flagged=d[d.flag].sort_values("muscle",ascending=False)
print(flagged[["muscle","group","age","arm","euth_date","diss_date","libprep","rin","depth"]].round(3).to_string())
print()
for v in ["group","age","arm","cohort","euth_date","diss_date","libprep","spike","qa_assay"]:
    t=pd.crosstab(d[v],d.flag); t["n"]=t.sum(1); t["frac"]=(t.get(True,0)/t.n).round(2)
    # chi-square with Monte-Carlo permutation p (small cells)
    obs=chi2_contingency(pd.crosstab(d[v],d.flag),correction=False)[0]
    rng=np.random.default_rng(1); cnt=0; fl=d.flag.values; cat=pd.factorize(d[v])[0]
    k=cat.max()+1
    def stat(f):
        T=np.zeros((k,2)); 
        np.add.at(T,(cat,f.astype(int)),1)
        E=T.sum(1,keepdims=True)*T.sum(0,keepdims=True)/T.sum()
        return (((T-E)**2)/np.where(E>0,E,1)).sum()
    ob=stat(fl)
    for _ in range(5000):
        if stat(rng.permutation(fl))>=ob-1e-9: cnt+=1
    print(f"== {v}: permutation p = {(cnt+1)/5001:.4f}"); print(t.to_string()); print()
for v in ["rin","frag","depth","rrna"]:
    x=d[d.flag][v]; y=d[~d.flag][v]
    print(v,"flagged median %.2f vs rest %.2f, MWU p=%.3f"%(x.median(),y.median(),mannwhitneyu(x,y).pvalue))
# severity strata
for thr in (0.5,1.0):
    f=d.muscle>thr; print("muscle >",thr,"%: n",f.sum(), list(d.index[f]))
