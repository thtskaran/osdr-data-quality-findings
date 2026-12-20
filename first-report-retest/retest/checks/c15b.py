import pandas as pd, numpy as np
D='data/'
x=pd.read_csv(D+'OSD-516/GLDS-516_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(x.loc[['ENSG00000229807','ENSG00000129824'],['367476','367477','367478']].round(1).to_string())
t=x.loc[['ENSG00000229807','ENSG00000129824']].T; t.columns=['XIST','RPS4Y1']; t['sex']=np.where(t.XIST>t.RPS4Y1,'F','M'); print(t.sex.value_counts().to_dict())
print(t.loc[['367477','367478']])
x=pd.read_csv(D+'OSD-160/GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
a=x[x.ProbesetID=='1436936_s_at'].iloc[0,9:]; b=x[x.ProbesetID=='1426438_at'].iloc[0,9:]
t=pd.DataFrame({'Xist':a.astype(float),'Ddx3y':b.astype(float)}); t.index=[i.split('_')[-4]+'_'+i.split('_')[-1] if False else i[-34:] for i in t.index]; print(t.round(1).to_string())
