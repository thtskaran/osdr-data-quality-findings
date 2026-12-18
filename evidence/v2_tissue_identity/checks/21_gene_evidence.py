"""Gene-level evidence a curator can verify in a spreadsheet: normalised counts per million (nuisance-corrected, see 11) of selected genes in each claimed sample vs the median of the other samples of its study."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
s2e={}
for e,v in sym.items():
    for t in str(v).split('|'): s2e.setdefault(t,e)
gi={g:i for i,g in enumerate(genes)}
G=['Alb','Apoa2','Sftpc','Sftpb','Ager','Myh4','Acta1','Atp2a1','Myh6','Tnnt2','Cd3e','Dntt','Rag1','Adipoq','Cfd','Plin1','Ighm','Cd79a','Hbb-bs','Xist','Ddx3y','Kdm5d','Mbp','Nnt']
G=[g for g in G if g in s2e or any(g in str(v).split('|') for v in sym.values)]
cm=np.asarray(cpm)
claimed=[('OSD-576','RR23_R-TA_VIV_V1'),('OSD-244','Mmus_C57-6T_TMS_BSL_LAR_Rep4_B4'),('OSD-244','Mmus_C57-6T_TMS_FLT_LAR_Rep3_F4'),('OSD-244','Mmus_C57-6T_TMS_FLT_LAR_Rep7_F8'),('OSD-244','Mmus_C57-6T_TMS_BSL_ISS-T_Rep2_B2'),('OSD-244','Mmus_C57-6T_TMS_FLT_ISS-T_Rep8_F8'),
 ('OSD-248','Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4'),('OSD-273','Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83'),('OSD-379','RR8_LVR_GC_LAR_YNG_GL5'),('OSD-515','RR23_TMS_FLT_F7'),('OSD-515','RR23_TMS_FLT_F8'),('OSD-515','RR23_TMS_FLT_F9'),('OSD-563','RR10_Cb_FLT_WT_F1'),('OSD-949','GSM7711936')]
rows=[]
for st,sa in claimed:
    i=sm.index[(sm.study==st)&(sm['sample']==sa)][0]
    peers=sm.index[(sm.study==st)&(sm.index!=i)]
    for g in G:
        j=gi[s2e[g]]
        rows.append(dict(study=st,sample=sa,gene=g,ensembl=s2e[g],sample_cpm=round(float(cm[i,j]),1),peer_median=round(float(np.median(cm[peers,j])),1),peer_max=round(float(cm[peers,j].max()),1)))
D=pd.DataFrame(rows); D.to_csv('<project>/research_notes/NASA record verification/v2_tissue_identity/claims/gene_evidence_claimed_samples.csv',index=False)
pd.set_option('display.width',250)
W=D.pivot_table(index=['study','sample'],columns='gene',values='sample_cpm')
P=D.pivot_table(index=['study'],columns='gene',values='peer_median',aggfunc='first')
print('sample CPM (rows) ; peer medians in the last rows per study'); print(W.round(0).to_string())
print(); print(P.round(0).to_string())
N=pd.read_csv('<project>/external/verification/v2_tissue_identity/nearest_all.csv')
print(N.merge(pd.DataFrame(claimed,columns=['study','sample']),on=['study','sample']).round(2).to_string())
