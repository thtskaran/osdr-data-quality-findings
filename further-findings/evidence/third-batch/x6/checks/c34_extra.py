import pandas as pd
P='third-batch/x6/checks/'
for osd,smp in [(245,['Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8','Mmus_C57-6T_LVR_FLT_ISS-T_Rep1_F5','Mmus_C57-6T_LVR_FLT_ISS-T_Rep3_F9']),(247,None)]:
    st=pd.read_csv(f'data/OSD-{osd}/GLDS-{osd}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
    r=pd.read_csv(P+f'c34_{osd}_RSEM.csv',index_col=0)
    j=r.join(st)
    if osd==245:
        print(j.loc[smp].round(4).to_string()); print('top muscle shares:'); print(j.sort_values('skeletal_muscle',ascending=False).head(6)[['skeletal_muscle','condition']].to_string())
    else:
        print(j.sort_values('pancreas',ascending=False).head(8)[['pancreas','skeletal_muscle','heart','condition','total_counts']].to_string())
        print('n samples',len(j))
r=pd.read_csv(P+'c34_245_STAR.csv',index_col=0); print(r.sort_values('skeletal_muscle',ascending=False).head(5).round(4))
