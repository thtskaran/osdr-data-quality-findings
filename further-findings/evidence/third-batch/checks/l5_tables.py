# L5: structural checks of the NASA tables carrying the most non-retained claims (non-plant): OSD-720, 62, 323, 397.
# (a) runsheet factors -> composite group vs SampleTable group; (b) group sizes vs ISA sample table; (c) duplicate/identical sample columns;
# (d) sample-name tokens vs factor value; (e) sex markers vs Sex factor (720).
import glob, re, numpy as np, pandas as pd
R='data/'
cfg={'OSD-720':'699','OSD-62':'62','OSD-323':'323','OSD-397':'397'}
def P(*a): print(*a, flush=True)
for osd,g in cfg.items():
    d=R+osd+'/'; P('\n=====',osd,'GLDS-'+g)
    rs=pd.read_csv(glob.glob(d+f'GLDS-{g}_*runsheet.csv')[0])
    st=pd.read_csv(glob.glob(d+f'GLDS-{g}_*SampleTable*.csv')[0]); st.columns=['sample','group']
    fv=[c for c in rs.columns if c.startswith('Factor Value')]
    P('runsheet rows',len(rs),'factor cols',fv)
    rs['comp']=[' & '.join(str(x) for x in row) for row in rs[fv].values]
    mang=lambda x: re.sub(r'[^A-Za-z0-9_.]','.',x)
    m=rs.merge(st,left_on='Sample Name',right_on='sample',how='outer',indicator=True)
    P('runsheet vs SampleTable sample join:',m['_merge'].value_counts().to_dict())
    mm=m[m._merge=='both']; bad=mm[mm.comp.map(mang)!=mm.group]
    P('samples whose runsheet factors do not reproduce the SampleTable group (after R name mangling; parentheses in microarray tables are expected):',len(bad)); 
    if len(bad): P(bad[['Sample Name','comp','group']].head(10).to_string())
    P('group sizes (SampleTable):',st.group.value_counts().to_dict())
    # ISA sample table
    isa=glob.glob(d+'*ISA*/s_*.txt')
    if isa:
        s=pd.read_csv(isa[0],sep='\t'); fvi=[c for c in s.columns if c.startswith('Factor Value')]
        P('ISA samples',len(s),'factors',fvi)
        s['comp']=[' & '.join(str(x) for x in row) for row in s[fvi].values]
        P('ISA group sizes:',s.comp.value_counts().to_dict())
        key='Sample Name'
        j=rs.merge(s[[key,'comp']],on=key,how='outer',suffixes=('_rs','_isa'),indicator=True)
        P('runsheet vs ISA sample join:',j['_merge'].value_counts().to_dict())
        both=j[j._merge=='both']
        P('runsheet factor values all found in the ISA row for the same sample:',int(sum(all(v.split(' ')[0] in b for v in a.split(' & ')) for a,b in zip(both.comp_rs,both.comp_isa))),'of',len(both))
    # processed columns
    nc=glob.glob(d+f'GLDS-{g}_*Normalized_Counts_GLbulkRNAseq.csv')+glob.glob(d+f'GLDS-{g}_*normalized_expression_probeset*.csv')
    X=pd.read_csv(nc[0],index_col=0,low_memory=False)
    X=X[[c for c in X.columns if c in set(st['sample'])]] if len(set(X.columns)&set(st['sample'])) else X.select_dtypes('number')
    P('processed matrix',X.shape)
    C=X.corr().copy(); C=pd.DataFrame(np.where(np.eye(len(C))==1,0,C.values),index=C.index,columns=C.columns)
    hi=[(a,b,round(C.loc[a,b],5)) for a in C.index for b in C.columns if a<b and C.loc[a,b]>0.99999]
    P('column pairs with correlation > 0.99999 (possible duplicates):',hi)
    P('exactly identical columns:',[(a,b) for a in X.columns for b in X.columns if a<b and np.array_equal(X[a].values,X[b].values)])
    # sample name tokens vs flight label
    tokmap={'FLT':'Space Flight','GC':'Ground Control','Flight':'Space Flight'}
    if 'Factor Value[Spaceflight]' in rs.columns:
        mis=[]
        for _,r in rs.iterrows():
            nm=r['Sample Name']; t=[v for k,v in tokmap.items() if re.search(rf'(^|[_-]){k}([_-]|$)',nm)]
            if t and t[0]!=r['Factor Value[Spaceflight]']: mis.append((nm,r['Factor Value[Spaceflight]']))
        P('sample-name token (FLT/GC) disagrees with Spaceflight factor:',mis)
    P('sample names:',list(rs['Sample Name'])[:60])
    # per-group correlation to own group vs other groups (mislabel check)
    lx=np.log2(X.clip(lower=0)+1) if X.values.max()>100 else X
    top=lx.loc[lx.mean(axis=1).sort_values(ascending=False).index[:5000]]
    cr=top.corr(method='spearman'); gmap=dict(zip(st['sample'],st['group']))
    out=[]
    for s_ in cr.index:
        cen={}
        for gg in set(gmap[c] for c in cr.index):
            mem=[c for c in cr.index if c!=s_ and gmap[c]==gg]
            if mem: cen[gg]=cr.loc[s_,mem].mean()
        nearest=max(cen,key=cen.get)
        if gmap[s_] in cen and nearest!=gmap[s_]: out.append((s_,gmap[s_],nearest,round(cen[gmap[s_]],3),round(cen[nearest],3)))
    P('samples whose profile is nearer another group than their own:',out)
    if osd=='OSD-720':
        cnt=pd.read_csv(d+'GLDS-699_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
        sym=pd.read_csv(d+'GLDS-699_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
        inv={s:e for e,s in sym.items() if isinstance(s,str)}
        cpm=cnt/cnt.sum()*1e6
        y=np.log2(sum(cpm.loc[inv[k]] for k in ['Ddx3y','Kdm5d','Eif2s3y','Uty'] if k in inv)+1); xi=np.log2(cpm.loc[inv['Xist']]+1)
        sexf=rs.set_index('Sample Name')['Factor Value[Sex]'] if 'Factor Value[Sex]' in rs.columns else None
        T=pd.DataFrame({'Ymarkers_log2cpm':y,'Xist_log2cpm':xi,'sex_label':sexf.reindex(cnt.columns)})
        P(T.groupby('sex_label').agg(['min','median','max']).round(2).to_string())
        P('mislabelled by sex marker:',T[((T.sex_label=='Male')&(T.Ymarkers_log2cpm<3))|((T.sex_label=='Female')&(T.Ymarkers_log2cpm>3))].round(2).to_string())
