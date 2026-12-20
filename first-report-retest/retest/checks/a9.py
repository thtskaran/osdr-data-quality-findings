import pandas as pd
D='data/OSD-246/'
import glob
for f in sorted(glob.glob(D+'*rRNArm*csv'))+sorted(glob.glob(D+'*GLbulkRNAseq.csv')):
    if 'trimming' in f: continue
    h=pd.read_csv(f,nrows=2,low_memory=False)
    ncols=h.shape[1]
    idx=pd.read_csv(f,usecols=[0],low_memory=False)
    mm=[c for c in h.columns if c.startswith('Mmus')]
    print(f.split('/')[-1],'rows',len(idx),'Mmus cols',len(mm),'ncols',ncols)
d=pd.read_csv(D+'GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv',low_memory=False)
n=pd.read_csv(D+'GLDS-246_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv',index_col=0)
dm=[c for c in d.columns if c.startswith('Mmus')]
print('only in DE',[c for c in dm if c not in n.columns]); print('only in norm',[c for c in n.columns if c not in dm])
print(d.columns[:12].tolist(), 'Mmus col positions',d.columns.get_loc(dm[0]),d.columns.get_loc(dm[-1]))
d=d.set_index(d.columns[0]); sh=[c for c in dm if c in n.columns]; g=d.index.intersection(n.index)
print('genes DE',len(d),'norm',len(n),'shared',len(g))
diff=(d.loc[g,sh]-n.loc[g,sh]).abs(); print('max abs diff shared',diff.max().max(), diff.stack().idxmax())
print('ratio check +1 mean diff',(d.loc[g,sh]-n.loc[g,sh]).median().median())
# main pair
d2=pd.read_csv(D+'GLDS-246_rna_seq_differential_expression_GLbulkRNAseq.csv',low_memory=False); n2=pd.read_csv(D+'GLDS-246_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
dm2=[c for c in d2.columns if c.startswith('Mmus')]; d2=d2.set_index(d2.columns[0]); g2=d2.index.intersection(n2.index)
print('main: DE',len(dm2),len(d2),'norm',n2.shape,'maxdiff',(d2.loc[g2,dm2]-n2.loc[g2,dm2]).abs().max().max(),'median diff',(d2.loc[g2,dm2]-n2.loc[g2,dm2]).median().median())
