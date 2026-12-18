"""Merge: all_combined (first pass) with rerun of the 3 studies whose first-pass SampleTable choice was a legacy file (fixed selection rule).
Write sign_check.csv (all contrasts) and final statistics for random60 (seed 20261218) and for all."""
import pandas as pd, numpy as np
O='<project>/research_notes/NASA record verification/v7_metadata_values/'
I=O+'checks/i1_out/'
rr=pd.read_csv(I+'rerun_groupfix.csv')
def merge(df):
    keep=df[~df.study.isin(rr.study.unique())]
    return pd.concat([keep,rr[rr.study.isin(df.study.unique())]],ignore_index=True)
alld=merge(pd.read_csv(I+'all_combined.csv'))
r60=merge(pd.read_csv(I+'random60_combined.csv'))
alld['dis_frac']=alld.n_disagree/alld.n_strong.clip(lower=1)
alld.to_csv(O+'sign_check.csv',index=False)
r60studies=sorted(r60.study.unique())
open(O+'checks/random60_studies.txt','w').write('seed 20261218; random.Random(seed).sample(sorted studies with a normalised table, 60)\n'+' '.join(r60studies)+'\n')
def stats(df,name):
    print('=====',name); df=df.copy(); df['dis_frac']=df.n_disagree/df.n_strong.clip(lower=1)
    print('studies',df.study.nunique(),'DE tables',df.groupby(['study','de_file']).ngroups,'contrast columns',len(df))
    # unordered pairs
    def key(r): return (r.study,r.de_file,frozenset([r.group_A,r.group_B]))
    print('unordered contrast pairs',len({key(r) for r in df.itertuples()}))
    print(df.scale.value_counts().to_dict())
    print(df.status.str.split(';').explode().value_counts().to_string())
    for sc,g in df.groupby('scale'):
        print(sc,'contrasts',len(g),'| strong gene-cells',int(g.n_strong.sum()),'agree',int(g.n_agree.sum()),'disagree',int(g.n_disagree.sum()),'frac',round(g.n_disagree.sum()/g.n_strong.sum(),5),
          '| contrasts with any disagreement',int((g.n_disagree>0).sum()),'| >5%',int((g.dis_frac>0.05).sum()),'| >50%',int((g.dis_frac>0.5).sum()),'| median r',g.pearson_r.median(),'min r',g.pearson_r.min(),'| median slope',g.slope.median())
    print('significant & |lfc|>=1 cells',int(df.n_sigstrong.sum()),'sign-disagree',int(df.n_sigstrong_dis.sum()))
    print('exact-zero LFC fraction: max',df.frac_lfc_exact0.max(),'contrasts>0.5',int((df.frac_lfc_exact0>0.5).sum()),'>0.05',int((df.frac_lfc_exact0>0.05).sum()))
    print('abs<1e-3 fraction: max',df.frac_lfc_abs_lt1e3.max(),'contrasts>0.5',int((df.frac_lfc_abs_lt1e3>0.5).sum()))
    print('frac significant >0.8:',int((df.frac_sig_padj05>0.8).sum()),'; all-significant (>0.99):',int((df.frac_sig_padj05>0.99).sum()),'; zero significant & lfc all zero:',int(((df.frac_lfc_exact0>0.99)).sum()))
    print('reverse-contrast max |sum|',df.max_abs_reverse_sum.max(),'; duplicate columns flagged',int(df.status.str.contains('DUPLICATE').sum()))
    print('group A/B with 0 samples',int(((df.n_A==0)|(df.n_B==0)).sum()))
    print('de-vs-norm sample column max diff (counts scale expected 1.0 = pseudocount; log scale 0):',df.groupby('scale').max_abs_de_vs_norm_sample_diff.max().to_dict())
    print('norm_row_coverage min',df.norm_row_coverage.min())
    print('align modes',df['align'].value_counts(dropna=False).to_dict() if 'align' in df.columns else 'n/a')
    bad=df[df.dis_frac>0.1].groupby('study').size().sort_values(ascending=False); print('contrasts with >10% strong-gene disagreement by study:',bad.to_dict())
stats(r60,'random60'); stats(alld,'all')
