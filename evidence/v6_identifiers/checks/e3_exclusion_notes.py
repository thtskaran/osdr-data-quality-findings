# (1) find exclusion statements in each study's ISA protocol text; (2) check the stated reason (>60% reads unalignable to transcriptome) against RSEM count totals / read depth.
import pandas as pd, numpy as np, glob, re, csv, sys
csv.field_size_limit(10**9)
studies={207:['KCNQ97_Female_Space_Flown-24'],235:['Mmus_C57-6J_LVR_CO2_C_DI_ext1_Rep1_M31'],244:['Mmus_C57-6T_TMS_GC_LAR_Rep7_G8','Mmus_C57-6T_TMS_FLT_LAR_Rep1_F1','Mmus_C57-6T_TMS_FLT_LAR_Rep8_F9'],
246:['Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7'],323:['Flight_Infected_1-2'],506:['RR23_SPL_GC_G5','RR23_SPL_GC_G6_techrep2','RR23_SPL_VIV_V1','RR23_SPL_VIV_V9'],
515:['RR23_TMS_FLT_F2','RR23_TMS_FLT_F6_techrep1','RR23_TMS_FLT_F6_techrep2','RR23_TMS_GC_G1_techrep2','RR23_TMS_VIV_V1_techrep2'],611:['Mouse_hippocampus_2','Mouse_hippocampus_5'],936:['1g_48h_ISS_2','1g_2'],
462:['RR10_KDN_WT_FLT_F5_UPX_techrep2','RR10_KDN_WT_FLT_F1_mRNA_techrep2','RR10_KDN_WT_GC_G3_mRNA_techrep2','RR10_KDN_WT_BSL_B1_totRNA_techrep2']}
for n,ms in studies.items():
    txt=open(glob.glob(f'data/OSD-{n}/*/i_Investigation.txt')[0],encoding='utf-8',errors='replace').read()
    sent=[s.strip() for s in re.split(r'(?<=[.!?])\s+',txt) if re.search(r'unalignable|excluded from|outlier|techrep|technical replicate',s,re.I)]
    print(f'\n#### OSD-{n}: sentences in ISA investigation file mentioning exclusion/techrep ({len(sent)})')
    for s in sent[:4]: print('   -',s[:420])
    # fraction of reads counted
    for f in glob.glob(f'data/OSD-{n}/*RSEM_Unnormalized_Counts*GLbulkRNAseq.csv'):
        if 'rRNArm' in f: continue
        d=pd.read_csv(f,index_col=0); d=d[~d.index.str.startswith('ERCC')]
        tot=d.sum()
        qf=glob.glob(f'data/OSD-{n}/*qc_metrics*.csv')
        if not qf: continue
        q=pd.concat([pd.read_csv(x) for x in qf]).drop_duplicates('sample').set_index('sample')
        q.index=q.index.astype(str)
        common=[c for c in d.columns if c in q.index]
        if not common: print('   (no qc match)'); continue
        frac=(tot[common]/q.loc[common,'raw_total_sequences_f'].astype(float)).astype(float)
        mm=[m for m in ms if m in frac.index]
        print(f'   {f.split("/")[-1]}: counted-fraction (RSEM total counts / raw read count): median {frac.median():.2f}, min {frac.min():.2f}')
        for m in mm: print(f'      {m}: {frac[m]:.3f}  (rank {int((frac<frac[m]).sum()+1)} of {len(frac)} from lowest)')
