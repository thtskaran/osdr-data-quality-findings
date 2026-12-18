"""Step 1b: sex recorded as an experimental FACTOR (Factor Value[Sex]/[Gender]) or in other characteristic columns; and
sample-name tokens. Merges with the Characteristics[Sex] table into isa_samples_v2.csv (column rec2 = characteristic OR factor)."""
import os, re, glob, csv, pandas as pd
out=[]
for d in sorted(glob.glob('data/OSD-*')):
    study=os.path.basename(d)
    for f in glob.glob(f'{d}/*ISA*/s_*.txt'):
        df=pd.read_csv(f,sep='\t',dtype=str,on_bad_lines='skip')
        fc=[c for c in df.columns if re.search(r'Factor Value\[(sex|gender)',c,re.I)]
        oc=[c for c in df.columns if re.search(r'(sex|gender)',c,re.I) and not re.search(r'Characteristics\[(sex|gender)|Factor Value\[(sex|gender)|Term',c,re.I)]
        for _,r in df.iterrows():
            out.append(dict(study=study,sample=r.get('Sample Name'),factor_sex='|'.join(str(r[c]) for c in fc if pd.notna(r[c])),other_sexcols='|'.join(f'{c}={r[c]}' for c in oc if pd.notna(r[c]))))
f=pd.DataFrame(out)
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
m=isa.merge(f,on=['study','sample'],how='left')
def norm(x):
    x=str(x).lower()
    return 'female' if x.startswith('female') else 'male' if x.startswith('male') else ''
m['char_sex']=m.sex_raw.fillna('').map(norm); m['fac_sex']=m.factor_sex.fillna('').map(norm)
m['rec2']=m.char_sex.where(m.char_sex!='',m.fac_sex)
m.to_csv('external/verification/v3_sex_labels/isa_samples_v2.csv',index=False)
s=m.groupby('study').agg(n=('sample','size'),char=('char_sex',lambda x:(x!='').sum()),fac=('fac_sex',lambda x:(x!='').sum()),other=('other_sexcols',lambda x:(x.fillna('')!='').sum()))
print('studies with factor-only sex (char=0, factor>0):'); print(s[(s.char==0)&(s.fac>0)].to_string())
print('studies with both char and factor sex:',((s.char>0)&(s.fac>0)).sum())
print('studies with other sex columns only:'); print(s[(s.char==0)&(s.fac==0)&(s.other>0)].to_string())
# conflict between char and factor
c=m[(m.char_sex!='')&(m.fac_sex!='')&(m.char_sex!=m.fac_sex)]
print('char vs factor conflicts:',len(c)); print(c[['study','sample','sex_raw','factor_sex']].head(20))
