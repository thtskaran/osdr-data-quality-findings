import pandas as pd, numpy as np, glob, os, re, collections
cfg={588:'583',758:'664',759:'665',514:'514',577:'571'}
def hdr(f): return pd.read_csv(f,nrows=0).columns.tolist()
def groups(f):
    t=pd.read_csv(f); return t
for osd,g in cfg.items():
    d=f'data/OSD-{osd}/'
    print('\n=================== OSD-%d (files carry GLDS-%s)'%(osd,g))
    pre=f'GLDS-{g}_rna'
    if osd==577:
        olds={'SampleTable':[f for f in glob.glob(d+f'{pre}-seq_*SampleTable.csv')],'Normalized':glob.glob(d+f'{pre}-seq_*Normalized_Counts.csv'),'DE':glob.glob(d+f'{pre}-seq_*differential_expression.csv'),'contrasts':glob.glob(d+f'{pre}-seq_*contrasts.csv')}
    else:
        olds={'SampleTable':[d+f'{pre}-seq_SampleTable.csv'],'Normalized':[d+f'{pre}-seq_Normalized_Counts.csv'],'DE':[d+f'{pre}-seq_differential_expression.csv'],'contrasts':[d+f'{pre}-seq_contrasts.csv']}
    new={'SampleTable':d+f'{pre}_seq_SampleTable_GLbulkRNAseq.csv','Normalized':d+f'{pre}_seq_Normalized_Counts_GLbulkRNAseq.csv','DE':d+f'{pre}_seq_differential_expression_GLbulkRNAseq.csv','contrasts':d+f'{pre}_seq_contrasts_GLbulkRNAseq.csv'}
    nt=pd.read_csv(new['SampleTable'],index_col=0)
    print('NEW SampleTable: n',len(nt),'groups:',sorted(nt.iloc[:,0].unique())[:8],'... n groups',nt.iloc[:,0].nunique())
    for f in sorted(olds['SampleTable']):
        ot=pd.read_csv(f,index_col=0)
        print('OLD',os.path.basename(f),': n',len(ot),'ncol',ot.shape[1],'groups',sorted(ot.iloc[:,0].unique())[:6],'n groups',ot.iloc[:,0].nunique(),'| sample ids same as new:',set(ot.index)==set(nt.index),'| only-old',len(set(ot.index)-set(nt.index)),'only-new',len(set(nt.index)-set(ot.index)))
    hn=hdr(new['Normalized']); 
    for f in sorted(olds['Normalized']):
        ho=hdr(f); print('NORM old',os.path.basename(f),'cols',len(ho)-1,'new cols',len(hn)-1,'| same set',set(ho[1:])==set(hn[1:]),'| only-old',len(set(ho)-set(hn)),'only-new',len(set(hn)-set(ho)))
    hnd=hdr(new['DE']); 
    for f in sorted(olds['DE']):
        ho=hdr(f); 
        def cls(h): return collections.Counter(re.sub(r'.*?(Log2fc_|Stat_|P.value_|Adj.p.value_|Updown_|Group.Mean_|Group.Stdev_|All.mean|All.stdev|LRT.p.value|Genes?)','\\1',c)[:9] if not c.startswith(('ENSEMBL','SYMBOL','GENENAME','REFSEQ','ENTREZID','STRING','GOSLIM','TAIR','ENSEMBL','AT')) else 'ann' for c in h)
        print('DE old',os.path.basename(f),'ncol',len(ho),'new ncol',len(hnd),'| old-only cols',len(set(ho)-set(hnd)),'new-only cols',len(set(hnd)-set(ho)))
        print('    old-only examples',sorted(set(ho)-set(hnd))[:3],' new-only examples',sorted(set(hnd)-set(ho))[:3])
        print('    old prefix counts',dict(collections.Counter([c.split('_')[0] for c in ho if '_' in c]).most_common(8)))
        print('    new prefix counts',dict(collections.Counter([c.split('_')[0] for c in hnd if '_' in c]).most_common(8)))
    for f in sorted(olds['contrasts']):
        oc=pd.read_csv(f,index_col=0); nc=pd.read_csv(new['contrasts'],index_col=0)
        print('contrasts old',os.path.basename(f),oc.shape,'new',nc.shape,'| old contrast names ',[str(c)[:60] for c in oc.columns[:2]],'| new',[str(c)[:60] for c in nc.columns[:2]],'| any shared names',len(set(oc.columns)&set(nc.columns)))
