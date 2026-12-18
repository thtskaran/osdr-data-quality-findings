"""Summarise sign-check outputs. usage: i2_summarize.py <prefix: random60|all>"""
import sys,glob,pandas as pd,numpy as np
V='<project>/research_notes/NASA record verification/v7_metadata_values/checks/i1_out/'
pre=sys.argv[1]
fs=[f for f in glob.glob(V+pre+'_w*.csv') if not f.endswith('skipped.csv')]
df=pd.concat([pd.read_csv(f) for f in fs],ignore_index=True)
sk=[]
for f in glob.glob(V+pre+'_w*.csv.skipped.csv'):
    sk+= [l.strip() for l in open(f)]
print('files',len(fs),'contrast rows',len(df),'studies',df.study.nunique(),'DE tables',df.groupby(['study','de_file']).ngroups,'skipped DE tables',len(sk))
print(df.scale.value_counts().to_dict())
print(df.status.value_counts().to_string())
df['dis_frac']=df.n_disagree/df.n_strong.clip(lower=1)
print('strong genes',df.n_strong.sum(),'agree',df.n_agree.sum(),'disagree',df.n_disagree.sum(),'fraction disagree',df.n_disagree.sum()/df.n_strong.sum())
for sc,g in df.groupby('scale'):
    print(sc,'contrasts',len(g),'strong',g.n_strong.sum(),'dis',g.n_disagree.sum(),'contrasts with any dis',(g.n_disagree>0).sum(),'median r',g.pearson_r.median(),'min r',g.pearson_r.min(),'median slope',g.slope.median())
print('contrasts with dis_frac>0.05:',(df.dis_frac>0.05).sum(),' >0.5:',(df.dis_frac>0.5).sum())
print('sig&|lfc|>=1: ',df.n_sigstrong.sum(),'sign disagree',df.n_sigstrong_dis.sum())
print('contrasts with frac_lfc_exact0>0.5:',(df.frac_lfc_exact0>0.5).sum(),' >0.05:',(df.frac_lfc_exact0>0.05).sum(),' max',df.frac_lfc_exact0.max())
print('contrasts with frac_sig>0.8:',(df.frac_sig_padj05>0.8).sum())
print('reverse-sum max:',df.max_abs_reverse_sum.max())
print(df[df.status!='OK'].status.str.split(';').explode().value_counts().to_string())
df.to_csv(V+f'{pre}_combined.csv',index=False)
print(df[df.pearson_r<0.9][['study','de_file','contrast','scale','n_A','n_B','pearson_r','dis_frac','status']].head(40).to_string())
