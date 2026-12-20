# Stated before running.
# Data: STAR unnormalised counts (NASA, GLbulkRNAseq), gene symbols from the study's differential_expression table.
# Marker panels (mouse): RETINA (photoreceptor/neural retina), LENS (crystallins etc), CORNEA, RPE/CHOROID (pigment), MUSCLE (extraocular),
# OPTIC NERVE/glia, BLOOD. Statistic: fraction of total counts in each panel per sample.
# Decision rule: a sample is 'not retina-like' if retina fraction < 0.5 x study median, OR a non-retina panel (lens, cornea, muscle, blood) exceeds
# median + 5*MAD AND is >1% of counts. RPE is part of the posterior eye cup and is reported but not used to flag.
# Controls: same panels on OSD-244 (thymus) and OSD-245 (liver), expected retina fraction ~0 (negative control for retina panel); positive control
# for panel specificity: retina fraction in OSD-397 samples themselves (expected high).
import pandas as pd, numpy as np
D='data/'
P={'RETINA':'Rho Sag Gnat1 Pde6a Pde6b Pde6g Rcvrn Nrl Crx Gngt1 Gnb1 Cngb1 Cnga1 Rs1 Opn1sw Opn1mw Guca1a Guca1b Prph2 Rom1 Aipl1 Rpgrip1 Unc119 Gnat2 Arr3 Impg1 Nr2e3 Pdc'.split(),
 'LENS':'Cryaa Cryab Crybb1 Crybb2 Crybb3 Cryba1 Cryba2 Cryba4 Crygb Crygc Crygd Crygn Crygs Lim2 Mip Bfsp1 Bfsp2 Gja3 Gja8'.split(),
 'CORNEA':'Krt12 Krt3 Aldh3a1 Krt13 Krt5 Krt14'.split(),
 'RPE':'Rpe65 Rlbp1 Best1 Tyrp1 Dct Pmel Tyr Lrat'.split(),
 'MUSCLE':'Acta1 Ckm Myh4 Myh1 Myh2 Tnnt3 Tnnt1 Mylpf Myl1 Actn3'.split(),
 'OPTIC_GLIA':'Mbp Plp1 Mog Mobp Mag'.split(),
 'BLOOD':'Hba-a1 Hba-a2 Hbb-bs Hbb-bt Alas2'.split(),
 'LIVER':'Alb Apoa1 Apoa2 Ttr Fga Fgb Serpina1a'.split(),
 'THYMUS':'Cd3e Cd8a Cd4 Rag1 Rag2 Dntt'.split()}
def run(osd,gl):
    c=pd.read_csv(f'{D}OSD-{osd}/GLDS-{gl}_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
    de=pd.read_csv(f'{D}OSD-{osd}/GLDS-{gl}_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')['SYMBOL']
    c['SYM']=c.index.map(de)
    tot=c.drop(columns='SYM').sum()
    out={}
    for k,g in P.items():
        sub=c[c.SYM.isin(g)].drop(columns='SYM')
        out[k]=sub.sum()/tot
    r=pd.DataFrame(out)
    r['total_counts']=tot
    return r,c
for osd,gl in [(397,397),(244,244),(245,245)]:
    r,c=run(osd,gl)
    print('=== OSD',osd,'samples',len(r),'; genes found per panel:',{k:int(c.SYM.isin(g).sum()) for k,g in P.items()})
    pd.set_option('display.width',250)
    print((r*100).round(3).to_string())
    if osd==397:
        r.to_csv('blind-check/answers/non-plant-2/checks/b027_panel_fractions.csv')
        flags=[]
        med=r.median(); mad=(r-med).abs().median()
        for s in r.index:
            f=[]
            if r.loc[s,'RETINA']<0.5*med['RETINA']: f.append('low retina')
            for k in ['LENS','CORNEA','MUSCLE','BLOOD']:
                if r.loc[s,k]>med[k]+5*max(mad[k],1e-6) and r.loc[s,k]>0.01: f.append('high '+k)
            flags.append((s,f))
        print('FLAGS',flags)
