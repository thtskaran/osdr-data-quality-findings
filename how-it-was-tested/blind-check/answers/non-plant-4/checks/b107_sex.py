# B107. Stated before running: markers Xist (ENSMUSG00000086503, female), Kdm5d (ENSMUSG00000056673) and Uty (ENSMUSG00000068457) (Y-linked, male).
# Metadata says all RR-6 animals are female. Test: per sample, female-like if Xist normalized count > 100 and Kdm5d+Uty < 20 (normalized counts);
# male-like if Kdm5d+Uty > 100 and Xist < 100 (thresholds fixed before looking; calibrated on all 325 samples as a validation: report how many fall in neither class).
# Also report per-animal (group_cohort_id) consistency across tissues.
import pandas as pd,re,sys,os
rows=[]
G={'Xist':'ENSMUSG00000086503','Kdm5d':'ENSMUSG00000056673','Uty':'ENSMUSG00000068457'}
for n in range(243,249):
    f=f'data/OSD-{n}/GLDS-{n}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv'
    df=pd.read_csv(f,index_col=0)
    sub=df.loc[[g for g in G.values() if g in df.index]]
    for s in df.columns:
        v={k:float(sub.loc[g,s]) if g in sub.index else float('nan') for k,g in G.items()}
        p=s.split('_'); rows.append(dict(osd=n,sample=s,tissue=p[2],group=p[3],cohort=p[4],animal=p[-1],**v))
    del df
out=pd.DataFrame(rows); out['Y']=out.Kdm5d+out.Uty
def call(r):
    if r.Xist>100 and r.Y<20: return 'female'
    if r.Y>100 and r.Xist<100: return 'male'
    return 'ambiguous'
out['call']=out.apply(call,axis=1)
out.to_csv('blind-check/answers/non-plant-4/checks/b107_sex_table.csv',index=False)
print(out.call.value_counts())
print(out.groupby('group').call.value_counts())
print(out[out.call!='female'].to_string())
gc=out[out.group=='GC']
print(gc.groupby(['cohort','animal']).call.agg(lambda x: ','.join(sorted(set(x)))).to_string())
print(out[['Xist','Y']].describe())
