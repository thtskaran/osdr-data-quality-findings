# Pool the exon-level Nnt k-mer counts: reads in exons 7-11 (deleted in C57BL/6J) vs flanking exons, by group of animals.
import pandas as pd, io
from scipy.stats import fisher_exact
R='research_notes/NASA record verification/v6_identifiers/checks/'
def load(fn):
    t=pd.read_csv(R+fn,sep='\t'); t.columns=[c.strip() for c in t.columns]; return t
T=pd.concat([load('c3_nnt_kmer.out'),load('c3b_nnt_kmer_thymus.out'),load('c3c_nnt_kmer_515thymus.out')])
T['sample']=T['sample'].str.replace('.fq.gz','',regex=False)
grp={'463_F1_R1':'6J control (RR-23 liver)','463_F2_R1':'6J control (RR-23 liver)','421thy_F1_R1':'6J control (RR-9 thymus)',
     '771_kdn_BY1_R1':'6N control (RRRM-2 kidney, 6NTac)','244thy_B1_R1':'6N control (OSD-244 thymus, 6NTac)',
     '457thy_GSM4614031':'MHU-3 OSD-457 WT thymus','457thy_GSM4614033':'MHU-3 OSD-457 WT thymus','457thy_GSM4614034':'MHU-3 OSD-457 WT thymus',
     '457_GSM4613959':'MHU-3 OSD-457 WT liver (low depth)','690_GSM7706822_R1':'MHU-3 OSD-690 WT bone marrow (low depth)'}
for s in T['sample']:
    if s.startswith('515thy'): grp[s]='6J control (RR-23 thymus)'
T['group']=T['sample'].map(grp)
T=T.dropna(subset=['group'])
T['del']=T['del(7-11)_reads']; T['flank']=T['flank_reads']
print(T[['sample','group','reads','del','flank']].to_string(index=False))
g=T.groupby('group')[['reads','del','flank']].sum(); g['del_fraction']=g['del']/(g['del']+g['flank']); print(g.to_string())
def f(a,b):
    x=g.loc[a]; y=g.loc[b]
    o,p=fisher_exact([[x['del'],x['flank']],[y['del'],y['flank']]]); return o,p
six=[k for k in g.index if k.startswith('6J')]
J=g.loc[six][['del','flank']].sum(); N=g.loc[[k for k in g.index if k.startswith('6N')]][['del','flank']].sum(); M=g.loc['MHU-3 OSD-457 WT thymus']
print('\npooled 6J controls del/flank',J.tolist(),'fraction',round(J['del']/(J['del']+J['flank']),3))
print('pooled 6N controls',N.tolist(),'fraction',round(N['del']/(N['del']+N['flank']),3))
print('OSD-457 WT thymus',M[['del','flank']].tolist(),'fraction',round(M['del']/(M['del']+M['flank']),3))
for name,A,B in [('457 vs 6J',M,J),('457 vs 6N',M,N),('6N vs 6J',N,J)]:
    o,p=fisher_exact([[A['del'],A['flank']],[B['del'],B['flank']]]); print(f'Fisher {name}: odds ratio {o:.2f}, p={p:.2g}')
