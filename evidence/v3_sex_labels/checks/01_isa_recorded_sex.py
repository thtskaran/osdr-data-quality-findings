"""Step 1: read recorded sex per sample straight from the ISA sample tables (s_*.txt) of every local study
(independent of catalogue/samples.csv), then compare with the catalogue."""
import os, re, glob, pandas as pd, csv
ROOT='.'
out=[]
for d in sorted(glob.glob('data/OSD-*')):
    study=os.path.basename(d)
    for f in glob.glob(f'{d}/*ISA*/s_*.txt')+glob.glob(f'{d}/s_*.txt'):
        try:
            df=pd.read_csv(f,sep='\t',dtype=str,quoting=csv.QUOTE_MINIMAL,encoding='utf-8',on_bad_lines='skip')
        except Exception as e:
            print('ERR',f,e); continue
        cols=list(df.columns)
        sexcols=[c for c in cols if re.search(r'Characteristics\[(sex|gender)',c,re.I)]
        org=[c for c in cols if re.search(r'Characteristics\[Organism\]',c,re.I)]
        mat=[c for c in cols if re.search(r'Characteristics\[Material Type\]',c,re.I)]
        strain=[c for c in cols if re.search(r'Characteristics\[Strain',c,re.I)]
        for _,r in df.iterrows():
            out.append(dict(study=study,sample=r.get('Sample Name'),source=r.get('Source Name'),
                sex_raw='|'.join(str(r[c]) for c in sexcols if pd.notna(r[c])) if sexcols else '',
                has_sexcol=bool(sexcols),
                organism=r[org[0]] if org else '',material=r[mat[0]] if mat else '',strain=r[strain[0]] if strain else ''))
res=pd.DataFrame(out)
res.to_csv('external/verification/v3_sex_labels/isa_samples.csv',index=False)
print(len(res),res.study.nunique())
print(res.sex_raw.value_counts().head(20))
# compare to catalogue
cat=pd.read_csv('catalogue/samples.csv')
m=res.merge(cat[['study','sample','sex','organism']],on=['study','sample'],how='outer',suffixes=('_isa','_cat'),indicator=True)
print(m._merge.value_counts())
m['sexn']=m.sex_raw.str.lower().replace({'':None})
mm=m[m._merge=='both']
d=mm[(mm.sexn.fillna('na')!=mm.sex.str.lower().fillna('na'))]
print('mismatch isa vs catalogue',len(d)); print(d.head(30)[['study','sample','sex_raw','sex']])
