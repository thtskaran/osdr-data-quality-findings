"""Fetch Ensembl gene IDs for sex-marker genes in mouse, rat, human (Ensembl REST, polite)."""
import urllib.request, json, time
sp={'mus_musculus':['Xist','Tsix','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Sry','Usp9y','Uba1y','Eif2s3x','Ddx3x','Kdm5c','Kdm6a'],
    'rattus_norvegicus':['Xist','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Sry','Usp9y','Eif2s3x','Ddx3x','Kdm5c','Kdm6a'],
    'homo_sapiens':['XIST','TSIX','RPS4Y1','DDX3Y','KDM5D','UTY','ZFY','EIF1AY','USP9Y','TXLNGY','NLGN4Y','SRY','TBL1Y','PRKY','EIF1AX','DDX3X','KDM5C','KDM6A','RPS4X']}
out=[]
for s,gl in sp.items():
    for g in gl:
        url=f'https://rest.ensembl.org/lookup/symbol/{s}/{g}?content-type=application/json'
        req=urllib.request.Request(url,headers={'User-Agent':'research-client/1.0 (research@example.org)'})
        try:
            j=json.load(urllib.request.urlopen(req,timeout=30))
            out.append((s,g,j['id'],j.get('seq_region_name'),j.get('start'),j.get('end'),j.get('biotype')))
        except Exception as e:
            out.append((s,g,'NA','','','',str(e)[:40]))
        time.sleep(0.3)
import pandas as pd
df=pd.DataFrame(out,columns=['species','symbol','ensembl','chr','start','end','biotype'])
df.to_csv('external/verification/v3_sex_labels/marker_ids.csv',index=False)
print(df.to_string())
