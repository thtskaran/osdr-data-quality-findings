import pandas as pd, numpy as np, glob
D='data/'
def load(osd,f):
    u=pd.read_csv(D+f'OSD-{osd}/'+f,index_col=0); return u
def show(u,genes,cols=None,title=''):
    print('---',title,u.shape)
    for n,g in genes.items():
        r=u.loc[g]
        s=f'{n}: median {r.median():.0f} min {r.min():.0f} max {r.max():.0f}'
        if cols: s+=' | '+', '.join(f'{c[-14:]}={r[c]:.0f}' for c in cols)
        print(' ',s)
G=dict(Alb='ENSMUSG00000029368',Sftpc='ENSMUSG00000022097',Myh4='ENSMUSG00000057003',Acta1='ENSMUSG00000031972',Ager='ENSMUSG00000015452',Adipoq='ENSMUSG00000022878',Cfd='ENSMUSG00000061780')
# B1
u=load(248,'GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
print([c for c in u.columns if any(k in c for k in ['G4','F3','G6'])])
cols=[c for c in u.columns if c.endswith('ISS-T_Rep4_G4') or c.endswith('ISS-T_Rep3_F3') or c.endswith('ISS-T_Rep6_G6')]
print(cols); show(u,{k:G[k] for k in ['Alb','Sftpc']},cols,'B1 OSD-248')
cpm=u/u.sum()*1e6
print(' Sftpc cpm relative to median of others:',{c[-6:]:round(cpm.loc[G['Sftpc'],c]/cpm.loc[G['Sftpc']].median(),3) for c in cols})
print(' Sftpc minimum column',u.loc[G['Sftpc']].idxmin(),u.loc[G['Sftpc']].min())
print(' other-named columns:',{c[-14:]:int(u.loc[G['Alb'],c]) for c in u.columns if c.endswith('LAR_Rep3_G4') or c.endswith('LAR_Rep3_F3') or c.endswith('LAR_Rep5_G6')})
# B2
u=load(379,'GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
print([c for c in u.columns if any(k in c for k in ['GL5','FI17','FI16','VI14','VL1'])])
cols=[c for c in u.columns if any(c.endswith(k) for k in ['_GL5','_FI17','_FI16','_VI14','_VL1'])]
show(u,{k:G[k] for k in ['Myh4','Acta1']},cols,'B2 OSD-379')
others=[c for c in u.columns if c not in cols]; 
print(' typical liver sample Myh4 range others',u.loc[G['Myh4'],others].min(),u.loc[G['Myh4'],others].max(),'Acta1',u.loc[G['Acta1'],others].min(),u.loc[G['Acta1'],others].max())
# B3
for osd,f,cols,genes in [(273,'GLDS-273_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',['M83'],['Ager']),(274,'GLDS-274_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',['M63','M41'],['Alb']),(236,'GLDS-236_rna_seq_Unnormalized_Counts.csv',['M2'],['Alb'])]:
    u=load(osd,f); cs=[c for c in u.columns if any(c.endswith(k) for k in cols) and (osd!=236 or 'Quad_Euth_I_RNAlat_Rep2' in c)]
    if osd==274: cs=[c for c in u.columns if ('Rep3_M63' in c and 'FirstSet' in c) or ('ThirdSet_Rep2_M41' in c)]
    if osd==273: cs=[c for c in u.columns if 'FirstSet_Rep4_M83' in c]
    print(osd,cs)
    show(u,{g:G[g] for g in genes},cs,f'B3 OSD-{osd}')
    oth=[c for c in u.columns if c not in cs]
    for g in genes: print('  others: median',u.loc[G[g],oth].median(),'max',u.loc[G[g],oth].max(),'2nd max col',u.loc[G[g],oth].idxmax())
# B4
u=load(949,'GLDS-774_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
c=[c for c in u.columns if 'GSM7711936' in c]; print(c)
show(u,{'Adipoq':G['Adipoq'],'Cfd':G['Cfd']},c,'B4 OSD-949')
