import pandas as pd,glob,re
ROOT='<project>'
def rs(n): return pd.read_csv(glob.glob(f'{ROOT}/data/OSD-{n}/*runsheet*.csv')[0],dtype=str)
rows=[]
def add(n,df,label,k,tissue):
    for _,r in df.head(k).iterrows(): rows.append((f'OSD-{n}',r['Sample Name'],label,tissue,r['read1_path'],r['paired_end']))
d=rs(457)
for t,tis in [('Liver','liver'),('Kidney','kidney')]:
    x=d[d['Factor Value[Tissue]']==t]
    sel=pd.concat([x[(x['Factor Value[Genotype]']=='Wild Type')&(x['Factor Value[Spaceflight]']=='Ground control')].head(2),x[(x['Factor Value[Genotype]']=='Nrf2KO')&(x['Factor Value[Spaceflight]']=='Space Flight')].head(2)])
    add(457,sel,'TEST_457_recorded_6NCrl',4,tis)
d=rs(235); add(235,d[d['Sample Name'].str.contains('C57-6J')],'CTRL_6J',3,'liver')
d=rs(463); add(463,d,'CTRL_6J',3,'liver')
d=rs(513); add(513,d,'CTRL_6J',3,'kidney')
d=rs(245); add(245,d,'CTRL_6N',3,'liver')
d=rs(173); add(173,d,'CTRL_6N',2,'liver')
d=rs(294); add(294,d,'CTRL_6N',2,'liver')
d=rs(771); add(771,d,'CTRL_6N',3,'kidney')
out=pd.DataFrame(rows,columns=['osd','sample','group','tissue','url','paired'])
out.to_csv(ROOT+'/research_notes/NASA record verification/x4_fields_second_check/checks/e_samples.tsv',sep='\t',index=False)
print(out[['osd','sample','group','tissue','paired']].to_string())
