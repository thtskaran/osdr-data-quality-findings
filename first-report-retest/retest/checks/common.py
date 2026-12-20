import pandas as pd, glob, io, sys
D='data/'
def s_table(osd):
    f=glob.glob(D+f'OSD-{osd}/OSD-{osd}_metadata*/s_OSD-{osd}.txt')[0]
    return pd.read_csv(f,sep='\t',dtype=str,keep_default_na=False)
def a_tables(osd):
    return {f.split('/')[-1]:pd.read_csv(f,sep='\t',dtype=str,keep_default_na=False) for f in glob.glob(D+f'OSD-{osd}/OSD-{osd}_metadata*/a_OSD-{osd}*.txt')}
def col(df,sub):
    c=[x for x in df.columns if sub.lower() in x.lower()]
    return c
