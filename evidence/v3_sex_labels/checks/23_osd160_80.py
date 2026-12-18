"""Step 23: OSD-160 (4T1 tumours) and OSD-80 (mammary) deep look: probe-level values of sex genes per sample, and whole-array similarity
of the odd sample to its group (Pearson r of all probes) to see whether it is the same tissue type / simply a different sample."""
import pandas as pd, numpy as np
pd.set_option('display.width',250,'display.max_rows',500)
for s,f,odd in [('OSD-160','data/OSD-160/GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv','Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1'),
                ('OSD-80','data/OSD-80/GLDS-80_array_normalized_expression_probeset_GLmicroarray.csv','Mmus_BAL-JL_MG_Hi-LET_30cGy_12wk_Rep3')]:
    df=pd.read_csv(f)
    sc=[c for c in df.columns if c.startswith('Mmus')]
    sex=df[df.SYMBOL.isin(['Xist','Tsix','Ddx3y','Eif2s3y','Kdm5d','Uty','Ddx3x','Kdm6a','Eif2s3x','Kdm5c'])].set_index(['SYMBOL','ProbesetID'])[sc]
    print(s,'probe-level log2 values: odd sample vs median of others (min-max of others)')
    oth=[c for c in sc if c!=odd]
    t=pd.DataFrame({'odd':sex[odd],'others_median':sex[oth].median(axis=1),'others_min':sex[oth].min(axis=1),'others_max':sex[oth].max(axis=1)}).round(2)
    print(t.to_string())
    X=df[sc].apply(pd.to_numeric,errors='coerce')
    cor=X.corr()
    print('mean r odd vs others %.4f ; mean r among others %.4f; min r among others %.4f'%(cor.loc[odd,oth].mean(),cor.loc[oth,oth].values[np.triu_indices(len(oth),1)].mean(),cor.loc[oth,oth].values[np.triu_indices(len(oth),1)].min()))
    print('sample-wise median / p90:', X.median().round(2).loc[[odd]].to_dict(), X.quantile(.9).round(2).loc[[odd]].to_dict(), 'others median of medians',round(X[oth].median().median(),2))
