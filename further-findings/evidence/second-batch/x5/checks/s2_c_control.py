# S2 control: a label-free signature from MHU-2 (all six flight vs GC) should rank MHU-1 microgravity above MHU-1 artificial-gravity samples (MHU-1 labels agree between NASA and DDBJ).
import pandas as pd, numpy as np, itertools, warnings
warnings.filterwarnings("ignore")
from scipy import stats
b="data/OSD-289/GLDS-289_rna_seq_"
v=pd.read_csv(b+"VST_Counts_GLbulkRNAseq.csv",index_col=0)
v.columns=[c.replace("Mmus_C57-6J_TMS_","").replace("Mmus_C57-6CR_TMS_","") for c in v.columns]
v=v[v.mean(axis=1)>v.mean(axis=1).quantile(0.4)]
M2gc=["MHU2_GC_1G_Rep%d"%i for i in (1,2,3)]
six=["MHU2_FLT_1G_Rep%d"%i for i in (1,2,3)]+["MHU2_FLT_uG_Rep%d"%i for i in (1,2,3)]
t=pd.Series(stats.ttest_ind(v[six],v[M2gc],axis=1).statistic,index=v.index)
sel=t.abs()>4
w=(v[six].mean(axis=1)-v[M2gc].mean(axis=1))
print("label-free MHU2 flight-vs-GC genes |t|>4:",int(sel.sum()))
gc1=["MHU1_GC_1G_Rep%d"%i for i in (1,2,3)]
def sc(c): return float(((v[c]-v[gc1].mean(axis=1))[sel]*w[sel]).sum()/np.sqrt((w[sel]**2).sum()))
ag=["MHU1_FLT_1G_Rep%d"%i for i in (1,2,3)]; mg=["MHU1_FLT_uG_Rep%d"%i for i in (1,2,3)]
for c in ag+mg+gc1: print(c, round(sc(c),2))
six1=ag+mg
res=sorted([(np.mean([sc(c) for c in comb])-np.mean([sc(c) for c in six1 if c not in comb]),comb) for comb in itertools.combinations(six1,3)],key=lambda x:-x[0])
print("MHU1: MG-minus-AG diff = %.2f ; rank of true MG|AG split among 20 = %d"%(np.mean([sc(c) for c in mg])-np.mean([sc(c) for c in ag]), [i for i,r in enumerate(res) if set(r[1])==set(mg)][0]+1))
