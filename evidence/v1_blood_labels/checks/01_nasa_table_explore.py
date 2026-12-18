import pandas as pd, numpy as np, sys
R='data/'
def load(path):
    df=pd.read_csv(path)
    return df
sexg=['XIST','RPS4Y1','DDX3Y','KDM5D','UTY','EIF1AY','ZFY','USP9Y','TXLNGY','NLGN4Y','TSIX']
for name,path in [('152','data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv'),('157A','data/OSD-157/GLDS-157_array_normalized_expression_G4112A_GLmicroarray.csv')]:
    df=load(path)
    meta=[c for c in df.columns if not c.startswith('GSM')]
    samp=[c for c in df.columns if c.startswith('GSM')]
    print(name,df.shape,len(samp))
    sub=df[df.SYMBOL.isin(sexg)]
    print(sub[['SYMBOL','ProbeName']].to_string())
    m=sub.groupby('SYMBOL')[samp].mean()
    pd.set_option('display.width',250)
    print(m.T.round(1).to_string())
