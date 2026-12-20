import importlib.util, pandas as pd, numpy as np, glob, os
P='third-batch/x6/checks/'
sp=importlib.util.spec_from_file_location('m',P+'c34_markers.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
# negative controls: other mouse liver/colon RNA-seq studies, same rule; positive controls: muscle studies
rows=[]
for osd in [47,48,49,137,168,173,235,242,273,294,322,379,463,686,667,104,274,295,236]:
    try: r,f=m.run(osd,'x')
    except Exception as e: print(osd,'ERR',e); continue
    med=r.drop(columns='total_counts').median().round(4).to_dict()
    mx=r.drop(columns='total_counts').max().round(3).to_dict()
    print(osd,'n=',len(r),'median%',med,'max%',mx,'flagged',[(s[-25:],k,round(a,3)) for (s,k),(a,b) in f.items()])
    rows.append((osd,len(r),len(f),med,mx))
# per-gene detail of flagged samples in 245/247
def detail(osd,sample,setname):
    d=f'data/OSD-{osd}/GLDS-{osd}_rna_seq_'
    de=pd.read_csv(d+'differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    c=pd.read_csv(d+'RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0); c['sym']=de.reindex(c.index).values
    s=c[c.sym.isin(m.SETS[setname])].set_index('sym')
    tot=c.drop(columns='sym').sum()
    t=(s.drop(columns=[x for x in s.columns if x not in c.columns]).div(tot,axis=1)*100)
    print(osd,sample,setname,'per-gene % of counts (flagged vs median of others):')
    print(pd.DataFrame({'flagged':t[sample],'median_others':t.drop(columns=sample).median(axis=1)}).sort_values('flagged',ascending=False).head(8).round(4).to_string())
detail(245,'Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8','skeletal_muscle')
detail(245,'Mmus_C57-6T_LVR_FLT_ISS-T_Rep1_F5','skeletal_muscle')
for s in ['Mmus_C57-6T_CLN_FLT_LAR_Rep10_F10','Mmus_C57-6T_CLN_BSL_LAR_Rep7_B8','Mmus_C57-6T_CLN_BSL_LAR_Rep8_B9']:
    detail(247,s,'pancreas')
