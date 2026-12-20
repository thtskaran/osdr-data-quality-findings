# OSD-295 strain test. C57BL/6J carries the Nnt deletion (exons 7-11; mRNA strongly reduced); C57BL/6N substrains have intact Nnt.
# Statistic: d = log2(Nnt+1) - median over 14 comparison genes (mitochondrial/TCA genes of similar abundance) of log2(count+1), per sample,
# from NASA's current-generation normalized counts (GLbulkRNAseq). Reference soleus studies with substrain recorded in NASA's sample table:
# C57BL/6J: OSD-274, 104(not in set if no file), 770, 935, 949; OSD-714 has both C57BL/6NCrl and C57BL/6J rows in one table.
# Threshold stated before the run: a sample is called "Nnt-deleted (6J-like)" if d is below the midpoint between the mean d of the reference
# 6J soleus samples and the mean d of the reference 6NCrl soleus samples (OSD-714).
import pandas as pd,numpy as np,glob,csv,re
R='data/'
sym=pd.read_csv(R+'OSD-295/GLDS-295_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('SYMBOL')['ENSEMBL']
comp=['Idh2','Sdha','Cs','Acadm','Mdh2','Got2','Cox4i1','Uqcrc1','Ndufs1','Sdhb','Aco2','Suclg1','Atp5f1a','Atp5f1b','Ndufv1','Hadha']
comp_ids=[sym[g] for g in comp if g in sym.index]; nnt='ENSMUSG00000025453'
print('comparators used',[g for g in comp if g in sym.index],'Nnt',nnt)
def sample_strain(osd):
    f=glob.glob(R+f'{osd}/*ISA*/s_*.txt')[0]; rows=list(csv.reader(open(f),delimiter='\t')); h=rows[0]
    si=h.index('Characteristics[Strain]'); ni=h.index('Sample Name'); mi=h.index('Characteristics[Material Type]')
    return {r[ni]:(r[si],r[mi]) for r in rows[1:]}
def d_values(osd):
    f=glob.glob(R+f'{osd}/*Normalized_Counts_GLbulkRNAseq.csv')[0]
    df=pd.read_csv(f,index_col=0)
    ss=sample_strain(osd)
    out=[]
    for c in df.columns:
        st=ss.get(c) or ss.get(c.replace('.','-'))
        d=np.log2(df.loc[nnt,c]+1)-np.median(np.log2(df.loc[[i for i in comp_ids if i in df.index],c]+1))
        out.append((osd,c,st[0] if st else '?',st[1] if st else '?',d))
    return pd.DataFrame(out,columns=['study','sample','strain','tissue','d'])
allr=[]
for osd in ['OSD-274','OSD-770','OSD-935','OSD-949','OSD-714','OSD-104','OSD-295']:
    try: allr.append(d_values(osd))
    except Exception as e: print(osd,'skipped',e)
D=pd.concat(allr)
D.to_csv('label-reading/verification_B/checks/lb_295_nnt_values.csv',index=False)
sol=D[D.tissue.str.lower().str.contains('soleus')]
print(sol.groupby(['study','strain']).d.agg(['count','mean','std','min','max']).round(2))
ref6j=sol[(sol.strain=='C57BL/6J')&(sol.study!='OSD-295')].d; ref6n=sol[(sol.strain=='C57BL/6NCrl')&(sol.study=='OSD-714')].d
print('reference 6J n=%d mean=%.2f sd=%.2f | reference 6NCrl n=%d mean=%.2f sd=%.2f'%(len(ref6j),ref6j.mean(),ref6j.std(),len(ref6n),ref6n.mean(),ref6n.std()))
mid=(ref6j.mean()+ref6n.mean())/2; print('midpoint',round(mid,2))
for name,g in [('ref 6J',ref6j),('ref 6NCrl',ref6n),('OSD-295',sol[sol.study=='OSD-295'].d)]:
    print(name,'called 6J-like (d < midpoint):',int((g<mid).sum()),'of',len(g))
