import pandas as pd, numpy as np, os
S='downloads/'
out=[]
for osd,g,samples in [(245,'GLDS-245',['Mmus_C57-6T_LVR_BSL_LAR_Rep10_B3','Mmus_C57-6T_LVR_FLT_ISS-T_Rep7_F2','Mmus_C57-6T_LVR_GC_LAR_Rep4_G5']),
                      (511,'GLDS-511',['RRRM1_MG_GC_LAR_OLD_GL16','RRRM1_MG_GC_LAR_YNG_GL17','RRRM1_MG_GC_LAR_YNG_GL2'])]:
    t=pd.read_csv(f'downloads/{g}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)  # live download
    for s in samples:
        gr=pd.read_csv(S+f'{g}_rna_seq_{s}_GLbulkRNAseq.genes.results',sep='\t',index_col=0)
        ec=gr['expected_count'].reindex(t.index)
        col=t[s]
        d=(col-ec).abs()
        out.append((osd,s,len(t),int((d>0.01).sum()),float(d.max()),float(col.sum()),float(ec.sum())))
        print(osd,s,'genes',len(t),'rows differing >0.01:',int((d>0.01).sum()),'max abs diff',round(float(d.max()),4),'table sum',round(float(col.sum())),'genes.results sum',round(float(ec.sum())))
