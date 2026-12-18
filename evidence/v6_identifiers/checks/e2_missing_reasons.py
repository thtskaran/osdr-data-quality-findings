# For samples present in the runsheet but absent from NASA's normalised/VST/DE tables: QC metrics, and whether techrep>=2 columns are merged.
import pandas as pd, numpy as np, glob, re
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
miss={207:['KCNQ97_Female_Space_Flown-24'],235:['Mmus_C57-6J_LVR_CO2_C_DI_ext1_Rep1_M31'],244:['Mmus_C57-6T_TMS_GC_LAR_Rep7_G8','Mmus_C57-6T_TMS_FLT_LAR_Rep1_F1','Mmus_C57-6T_TMS_FLT_LAR_Rep8_F9'],
246:['Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7'],323:['Flight_Infected_1-2'],506:['RR23_SPL_GC_G5','RR23_SPL_GC_G6_techrep2','RR23_SPL_VIV_V1','RR23_SPL_VIV_V9'],
515:['RR23_TMS_FLT_F2','RR23_TMS_FLT_F6_techrep1','RR23_TMS_FLT_F6_techrep2','RR23_TMS_GC_G1_techrep2','RR23_TMS_VIV_V1_techrep2'],611:['Mouse_hippocampus_2','Mouse_hippocampus_5'],
936:['1g_48h_ISS_2','1g_2']}
cols=['sample','read_depth','gene_detected_gt10_pct','rrna_contamination','raw_total_sequences_f','raw_percent_duplicates_f','raw_quality_score_mean_f','trimmed_total_sequences_f']
rows=[]
for n,ms in miss.items():
    for f in glob.glob(f'data/OSD-{n}/*qc_metrics*.csv'):
        q=pd.read_csv(f)
        q['sample']=q['sample'].astype(str)
        c=[x for x in cols if x in q.columns]
        q['is_missing']=q['sample'].isin(ms)
        for _,r in q.iterrows():
            if r['is_missing']: rows.append(dict(osd=n,file=f.split('/')[-1],**{k:r[k] for k in c}, **{'pop_median_gt10pct':q['gene_detected_gt10_pct'].median(),'pop_min_gt10pct':q['gene_detected_gt10_pct'].min(),'pop_median_rawseq':q['raw_total_sequences_f'].median(),'pop_min_rawseq':q['raw_total_sequences_f'].min(),'rank_gt10pct':int((q['gene_detected_gt10_pct']<r['gene_detected_gt10_pct']).sum()+1),'n':len(q)}))
Q=pd.DataFrame(rows); print(Q.to_string()); Q.to_csv('research_notes/NASA record verification/v6_identifiers/checks/e2_qc_of_missing.csv',index=False)
# techrep merge test on OSD-665-like data: OSD-506 G6 techrep1/2 and OSD-665 F1 techrep1/2
def test(n,gl,stem1,stem2,normcol):
    rs=pd.read_csv(glob.glob(f'data/OSD-{n}/GLDS-{gl}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
    nm=pd.read_csv(glob.glob(f'data/OSD-{n}/GLDS-{gl}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
    a,b=rs[stem1],rs[stem2]; y=nm[normcol]
    g=(a+b>200)&(a>50)&(b>50)
    for lab,x in [('t1 only',a),('t1+t2',a+b)]:
        ratio=(y[g.index[g]]/x[g.index[g]])
        ratio=ratio.replace([np.inf,-np.inf],np.nan).dropna()
        print(f'OSD-{n} {normcol}: ratio normalised/{lab}: median {ratio.median():.4f}, CV {ratio.std()/ratio.mean():.3f}')
test(665,604,'RR23_R-EDL_FLT_F1_techrep1','RR23_R-EDL_FLT_F1_techrep2','RR23_R-EDL_FLT_F1_techrep1')
test(506,506,'RR23_SPL_GC_G6_techrep1','RR23_SPL_GC_G6_techrep2','RR23_SPL_GC_G6_techrep1')
