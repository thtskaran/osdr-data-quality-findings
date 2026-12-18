# Is the stated rule (>60% of reads unalignable => excluded) the thing that separates excluded from retained samples?
import pandas as pd, glob, numpy as np
ex={207:['KCNQ97_Female_Space_Flown-24'],235:['Mmus_C57-6J_LVR_CO2_C_DI_ext1_Rep1_M31'],244:['Mmus_C57-6T_TMS_GC_LAR_Rep7_G8','Mmus_C57-6T_TMS_FLT_LAR_Rep1_F1','Mmus_C57-6T_TMS_FLT_LAR_Rep8_F9'],246:['Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7'],
506:['RR23_SPL_GC_G5','RR23_SPL_VIV_V1','RR23_SPL_VIV_V9'],515:['RR23_TMS_FLT_F2','RR23_TMS_FLT_F6_techrep1','RR23_TMS_FLT_F6_techrep2'],611:['Mouse_hippocampus_2','Mouse_hippocampus_5']}
print('study  n  n_excluded_by_note  retained_with_counted_fraction<0.40 (i.e. >60% not counted)  retained_min')
for n,ms in ex.items():
    f=[x for x in glob.glob(f'data/OSD-{n}/*RSEM_Unnormalized_Counts*GLbulkRNAseq.csv') if 'rRNArm' not in x][0]
    d=pd.read_csv(f,index_col=0); d=d[~d.index.str.startswith('ERCC')]
    q=pd.read_csv(glob.glob(f'data/OSD-{n}/*qc_metrics*.csv')[0]).set_index('sample'); q.index=q.index.astype(str)
    fr=(d.sum()/q.loc[d.columns,'raw_total_sequences_f'].astype(float))
    ret=fr.drop([m for m in ms if m in fr.index])
    ret=ret[[c for c in ret.index if 'techrep2' not in c]]
    low=ret[ret<0.4]
    print(f'OSD-{n}  {len(fr)}  {len(ms)}  {len(low)}  {ret.min():.2f}   excluded values: '+', '.join(f'{fr[m]:.2f}' for m in ms))
