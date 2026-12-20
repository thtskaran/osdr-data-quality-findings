# OSD-881 GSM9055395 (F16): NASA factor = cesium-137 gamma, but archive dose = 0 cGy. Is its expression sham-like or gamma-like?
# Signature: per-gene (gamma - sham) difference of VST values among FEMALE NORMAL-DIET 530-day animals, computed without F16 (and leave-one-out for others);
# score = correlation across the top 500 signature genes between a sample's deviation from the sham mean and the signature. Report F16 against LOO scores of known sham/gamma animals.
import pandas as pd,numpy as np
D='data/OSD-881/'
st=pd.read_csv(D+'GLDS-725_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)['condition']
v=pd.read_csv(D+'GLDS-725_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
print(st.value_counts().to_string())
fem=[s for s in st.index if st[s].startswith('Female')]
sub=st[fem]; print(sub.value_counts().to_string())
g=[s for s in fem if 'Normal.Diet...530' in st[s] and ('sham' in st[s] or 'cesium' in st[s])]
print(g,[st[s][:20] for s in g])
X=v[g]; X=X[X.var(axis=1)>X.var(axis=1).quantile(.5)]
Xc=X.sub(X.mean(axis=1),axis=0)
print('pairwise Pearson of centred top-variance genes'); print(Xc.corr().round(2).to_string())
sham=[s for s in g if 'sham' in st[s]]; gam=[s for s in g if 'cesium' in st[s] and s!='GSM9055395']
print('sham',sham,'gamma(excl F16)',gam)
def dist(a,b): return np.sqrt(((a-b)**2).mean())
for s in g:
    o_sham=[t for t in sham if t!=s]; o_gam=[t for t in gam if t!=s]
    print(s,st[s][7:25],'dist to sham centroid %.3f  to gamma centroid %.3f'%(dist(X[s],X[o_sham].mean(axis=1)),dist(X[s],X[o_gam].mean(axis=1))))
