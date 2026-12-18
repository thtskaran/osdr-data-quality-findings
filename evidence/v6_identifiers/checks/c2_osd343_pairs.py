import pandas as pd, re, sys
f=sys.argv[1] if len(sys.argv)>1 else 'data/OSD-343/OSD-343_metadata_GLDS-343-ISA/s_OSD-343.txt'
d=pd.read_csv(f,sep='\t',dtype=str)
d['mode']=d['Sample Name'].str.extract(r'_(NEG|POS)_\d+$'); d['num']=d['Sample Name'].str.extract(r'_(\d+)$')
d=d.rename(columns={'Factor Value[Spaceflight]':'grp','Factor Value[Tissue]':'tissue','Comment[Animal ID]':'aid','Characteristics[Material Type]':'mat'})
print('rows',len(d),'unique sample numbers',d.num.nunique(),'modes',d['mode'].value_counts().to_dict())
bad=[]
for n,g in d.groupby('num'):
    if len(g)!=2 or g['mode'].nunique()!=2: bad.append((n,'not a NEG/POS pair')); continue
    for col in ['Source Name','grp','tissue','aid','mat']:
        if g[col].nunique()>1: bad.append((n,col,dict(zip(g['mode'],g[col]))))
print('pairs whose NEG and POS rows disagree on any per-animal field:'); [print(' ',b) for b in bad]
# animal-letter vs group check: source name prefix F->Space Flight, GC->Ground Control
d['prefix_group']=d['Source Name'].str.extract(r'^(F|GC)')[0].map({'F':'Space Flight','GC':'Ground Control'})
print('rows whose Source Name prefix disagrees with group factor:'); print(d[d.prefix_group!=d.grp][['Sample Name','Source Name','aid','tissue','grp']].to_string())
print(d.groupby(['tissue','grp']).size().unstack())
print(d[d.tissue.str.startswith('Quad')].groupby(['grp'])['num'].nunique())
