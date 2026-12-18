# Permutation tests: is each OSD-665 sample the animal its name says (as in the other tissues), or the animal its tag/weight imply?
import pandas as pd, numpy as np, re, sys
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(1)
tis={'LVR':(463,463),'LNG':(464,464),'SPL':(506,506),'ADR':(512,512),'KDN':(513,513),'TMS':(515,515),'Cb':(525,525),'TA':(576,570),'EDL':(665,604),'Quad':(666,605),'SLS':(770,673)}
animals=[f'F{i}' for i in range(1,10)]+[f'G{i}' for i in range(1,10)]+[f'V{i}' for i in range(1,10)]
def load(osd,gl):
    d=pd.read_csv(f'data/OSD-{osd}/GLDS-{gl}_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
    d.columns=[re.search(r'_(FLT_F\d|GC_G\d|VIV_V\d)',c).group(1).split('_')[1] for c in d.columns]
    return d.loc[:,~d.columns.duplicated()]
def zres(d):
    d=d.reindex(columns=animals)
    d=d[d.notna().sum(axis=1)>=20]; d=d[d.mean(axis=1)>np.log2(10)]
    X=d.values.astype(float)
    for g in 'FGV':
        idx=[i for i,a in enumerate(animals) if a[0]==g]
        mu=np.nanmean(X[:,idx],axis=1,keepdims=True); X[:,idx]-=mu
    sd=np.nanstd(X,axis=1,keepdims=True); sd[sd==0]=1
    return pd.DataFrame(X/sd,index=d.index,columns=animals)
Z={t:zres(load(*v)) for t,v in tis.items()}
def S(a,b):
    c=Z[a].index.intersection(Z[b].index)
    A=Z[a].loc[c].fillna(0).values; B=Z[b].loc[c].fillna(0).values
    return A.T@B/len(c)      # 27x27: rows animals of a, cols animals of b
def perm_within_group():
    p=np.arange(27)
    for g in range(3):
        idx=np.arange(9*g,9*g+9); p[idx]=rng.permutation(idx)
    return p
def test(rowT,colTs,label=''):
    Sm=np.mean([S(rowT,t) for t in colTs],axis=0)
    t0=np.trace(Sm)/27
    null=np.array([Sm[np.arange(27),perm_within_group()].mean() for _ in range(20000)])
    p=(1+(null>=t0).sum())/(20001)
    am=np.argmax(Sm,axis=1); acc=np.mean(am==np.arange(27))
    ri,ci=linear_sum_assignment(-Sm); hacc=np.mean(ci==np.arange(27))
    # within-group argmax accuracy
    wacc=np.mean([ (np.argmax(Sm[i,9*(i//9):9*(i//9)+9])+9*(i//9))==i for i in range(27)])
    print(f'{label:34s} diag={t0:.4f} null={null.mean():.4f}+-{null.std():.4f} p={p:.5f} argmax_acc={acc:.2f} withingroup_argmax={wacc:.2f} hungarian={hacc:.2f}')
    return Sm
muscles=['TA','Quad','SLS']
print('--- EDL (OSD-665) rows vs other muscles (sample names as labels)')
SmE=test('EDL',muscles,'EDL vs TA+Quad+SLS')
for t in muscles: test('EDL',[t],'EDL vs '+t)
print('--- positive controls: each other muscle vs the remaining three muscles')
for r in ['TA','Quad','SLS']:
    cols=[t for t in ['TA','Quad','SLS','EDL'] if t!=r]; test(r,cols,f'{r} vs '+'+'.join(cols))
print('--- non-muscle tissues (negative-ish control: weak shared signal expected)')
for t in ['LVR','LNG','SPL','ADR','KDN','TMS','Cb']: test('EDL',[t],'EDL vs '+t)
# hypotheses: tag-implied animal, weight-implied animal
tags=pd.read_csv('research_notes/NASA record verification/v6_identifiers/checks/a2_osd665_rowwise.csv')
tags=tags[~tags['sample'].str.contains('techrep2')]
idx={a:i for i,a in enumerate(['RR-23_'+x.replace('G','GC') for x in animals])}
tag_animal=[idx[x] for x in tags.tag665_belongs_to]
print('rows used (techrep1 only):',len(tags))
print('tag-implied animal index by row:',tag_animal)
def hyp(Sm,lab,name):
    v=np.mean([Sm[i,lab[i]] for i in range(27)]); null=np.array([np.mean([Sm[i,p[i]] for i in range(27)]) for p in (perm_within_group() for _ in range(5000))])
    print(f'{name:40s} mean S={v:.4f}')
    return v
v0=hyp(SmE,np.arange(27),'H_names (EDL row Fk = animal Fk)')
v1=hyp(SmE,np.array(tag_animal),'H_tags  (EDL row = animal tag says)')
lag1=np.array([max(i-1,0) if i not in (9,18) else i for i in range(27)])
v2=hyp(SmE,lag1,'H_lag1 within group (row k = animal k-1)')
# bootstrap-over-genes confidence for H_names minus H_tags
# paired difference per animal row
d=np.array([SmE[i,i]-SmE[i,tag_animal[i]] for i in range(27) if tag_animal[i]!=i])
print('rows where tag-implied != name-implied:',len(d),'mean diff S(name)-S(tag)=%.4f; fraction rows favouring names=%.2f'%(d.mean(),(d>0).mean()))
from scipy.stats import wilcoxon
print('Wilcoxon p',wilcoxon(d).pvalue)
pd.DataFrame(SmE,index=animals,columns=animals).to_csv('research_notes/NASA record verification/v6_identifiers/checks/a4_EDL_vs_muscles_S.csv')
