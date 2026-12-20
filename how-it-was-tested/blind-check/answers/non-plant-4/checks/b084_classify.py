# B084: classify GSM1848867 (title says rapamycin, source/protocol say placebo) by expression.
# Test stated before running: within genotype p53+/-Fbxw7+/+ (and also all samples), take rapamycin-vs-placebo
# top 259 genes (as in the paper's heatmap) by |t| from the OTHER samples; compute Spearman/Pearson correlation of sample
# to rapamycin centroid minus placebo centroid; positive => rapamycin-like. Validate by leave-one-out on all other samples.
import gzip,sys,numpy as np
f='downloads/GSE71975_matrix.txt.gz'
titles=None; ids=None; rows=[]; names=[]
inmat=False
for line in gzip.open(f,'rt'):
    if line.startswith('!Sample_title'):
        titles=[x.strip('"') for x in line.rstrip('\n').split('\t')[1:]]
    if line.startswith('!series_matrix_table_begin'): inmat=True; continue
    if line.startswith('!series_matrix_table_end'): break
    if inmat:
        p=line.rstrip('\n').split('\t')
        if p[0].startswith('"ID_REF"'): ids=[x.strip('"') for x in p[1:]]; continue
        try: rows.append([float(x) if x not in ('','null') else np.nan for x in p[1:]])
        except: continue
X=np.array(rows,dtype=float); X=X[~np.isnan(X).any(axis=1)]
print('matrix',X.shape,len(ids))
geno=[t.split(' ')[0] for t in titles]
lab=np.array([1 if 'rapamycin' in t else 0 for t in titles])  # title-based (NASA follows title)
lab_src=lab.copy(); i867=ids.index('GSM1848867'); lab_src[i867]=0
def classify(train_idx,test_i,labels,k=259):
    tr=np.array(train_idx)
    a=X[:,tr[labels[tr]==1]]; b=X[:,tr[labels[tr]==0]]
    t=(a.mean(1)-b.mean(1))/np.sqrt(a.var(1,ddof=1)/a.shape[1]+b.var(1,ddof=1)/b.shape[1]+1e-9)
    top=np.argsort(-np.abs(t))[:k]
    d=(a.mean(1)-b.mean(1))[top]
    x=X[top,test_i]-0.5*(a.mean(1)+b.mean(1))[top]
    return float(np.dot(x,d)/ (np.linalg.norm(x)*np.linalg.norm(d)+1e-12))
for scope in ('all','Fbxw7+/+'):
    idx=[i for i in range(len(ids)) if (scope=='all' or geno[i].endswith('Fbxw7+/+'))]
    # leave-one-out on all others, using source-based labels for 867 treated as placebo? run both: exclude 867 from training
    train_base=[i for i in idx if i!=i867]
    res=[]
    for i in train_base:
        tr=[j for j in train_base if j!=i]
        s=classify(tr,i,lab)
        res.append((s>0)==(lab[i]==1))
    print(scope,'n',len(train_base),'LOO accuracy',np.mean(res),'n_rapa',int(lab[train_base].sum()))
    s=classify(train_base,i867,lab)
    print(scope,'GSM1848867 score (positive = rapamycin-like):',round(s,3))
