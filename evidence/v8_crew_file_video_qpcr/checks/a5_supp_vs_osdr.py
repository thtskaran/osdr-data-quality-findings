# Compare the paper's Supplementary Data 2 (Springer) with the OSDR sheets, profile by profile.
import openpyxl, csv, numpy as np, pandas as pd
from scipy.stats import spearmanr
P='<project>/external/verification/v8_crew_file_video_qpcr/paper/MOESM5.xlsx'
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
wb=openpyxl.load_workbook(P,read_only=True); ws=wb.worksheets[0]
rows=list(ws.iter_rows(values_only=True))
print('note row:',rows[0][0][:300])
h1,h2,h3=rows[1],rows[2],rows[3]
# find columns of lfc per profile
cols=[]
for j in range(1,len(h1)):
    cols.append((h1[j],h2[j],h3[j]))
last=[(j,c) for j,c in enumerate(cols,1) if c[0] not in('featureCounts','salmon')]
print(len(rows),'rows;',len(last),'non-count columns; first few:',last[:8])
# structure of the last columns: profile id in row1? row2 = software, row3 = measure
prof={}
for j,c in last:
    prof.setdefault(c[0],{})[(c[1],c[2])]=j
print({k:list(v.keys()) for k,v in list(prof.items())[:2]})
data=rows[5:]
ids=[r[0] for r in data]
res=[]
for pid,dd in prof.items():
    jj=dd.get(('edgeR','log2FC')) or dd.get(('pipeline-transcriptome-de','log2FC'))
    jd=dd.get(('DESeq2','log2FC'))
    sh=pd.read_csv(T+pid+'.tsv',sep='\t',header=None,skiprows=10,dtype=str,usecols=[0]+[None] if False else None,engine='python',on_bad_lines='skip') if False else None
    # read OSDR sheet via csv
    rr=list(csv.reader(open(T+pid+'.tsv'),delimiter='\t')); W=max(len(r) for r in rr)
    hd=[i for i in range(6,14) if rr[i][0]=='ENSEMBL'][0]
    od={r[0]:r for r in rr[hd+1:]}
    pe=[];ps=[];de=[];ds=[]
    for r in data:
        g=r[0]; o=od.get(g)
        if o is None or len(o)<W: continue
        try:
            a=float(r[jj]); b=float(o[W-3])
            pe.append(a);ps.append(b)
        except: pass
        try:
            a=float(r[jd]); b=float(o[W-6]); de.append(a);ds.append(b)
        except: pass
    pe=np.array(pe);ps=np.array(ps);de=np.array(de);ds=np.array(ds)
    res.append((pid,len(pe),spearmanr(pe,ps)[0] if len(pe)>3 else np.nan,np.mean(np.sign(pe)==np.sign(ps)) if len(pe) else np.nan,len(de),np.mean(np.sign(de[ds!=0])==np.sign(ds[ds!=0])) if (ds!=0).sum() else np.nan,int((ds!=0).sum())))
print(pd.DataFrame(res,columns=['profile','n_edgeR','rho_edgeR','sign_agree_edgeR','n_DESeq2','sign_agree_DESeq2_nonzero_in_OSDR','n_nonzero']).to_string())
