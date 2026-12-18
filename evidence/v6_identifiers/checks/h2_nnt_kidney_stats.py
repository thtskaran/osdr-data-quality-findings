# Kidney: Nnt exon k-mer reads in the 6J deletion region (exons 7-11) vs flanking exons, groups of known substrain vs OSD-457.
import pandas as pd
from scipy.stats import fisher_exact
R='research_notes/NASA record verification/v6_identifiers/checks/'
T=pd.read_csv(R+'c3d_nnt_kmer_kidney.out',sep='\t'); T.columns=[c.strip() for c in T.columns]
T['sample']=T['sample'].str.replace('.fq.gz','',regex=False)
t2=pd.read_csv(R+'c3_nnt_kmer.out',sep='\t'); t2.columns=[c.strip() for c in t2.columns]; t2['sample']=t2['sample'].str.replace('.fq.gz','',regex=False)
pass
def grp(s):
    if s.startswith('513kdn'): return '6J kidney control (RR-23, Jackson)'
    if s.startswith('771'): return '6NTac kidney control (RRRM-2)'
    if s.startswith('457kdnKO'): return 'OSD-457 Nrf2KO kidney'
    if s.startswith('457kdn'): return 'OSD-457 wild-type kidney'
T['group']=T['sample'].map(grp); T['del']=T['del(7-11)_reads']; T['flank']=T['flank_reads']
T['del_per_M']=T['del']/T['reads']*1e6; T['flank_per_M']=T['flank']/T['reads']*1e6
print(T[['sample','group','reads','del','flank','del_per_M','flank_per_M']].round(1).to_string(index=False))
g=T.groupby('group')[['reads','del','flank']].sum(); g['del_per_M']=g['del']/g['reads']*1e6; g['flank_per_M']=g['flank']/g['reads']*1e6; g['del_fraction']=g['del']/(g['del']+g['flank'])
print(g.round(3).to_string())
for a in ['OSD-457 wild-type kidney','OSD-457 Nrf2KO kidney']:
    for b in ['6J kidney control (RR-23, Jackson)','6NTac kidney control (RRRM-2)']:
        if a in g.index and b in g.index:
            o,p=fisher_exact([[g.loc[a,'del'],g.loc[a,'flank']],[g.loc[b,'del'],g.loc[b,'flank']]])
            print(f'del-vs-flank Fisher {a} vs {b}: odds {o:.2f}, p={p:.2g}')
