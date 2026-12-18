# Recompute the direction of change from the count tables inside each sheet and compare with the sheet's own log2FC.
import pickle,re,sys,numpy as np,pandas as pd
from scipy.stats import spearmanr
D='<project>/external/verification/x4_fields_second_check/m569/'
sheets=['FP1','FP2','FP3','RP1','RP2','RP4','RP5','RP6','LP1','LP2','LP4','LP5','LP6']
def tp_list(s): return [t.strip() for t in s.split(',')]
res=[]
for sh in sheets:
    d=pickle.load(open(D+f'gene_I4-{sh}.pkl','rb'))
    comp=d['pre']['### Comparison']; note=d['pre'].get('### Data Note 2','')
    m=re.match(r'\((.*)\) vs \((.*)\)',comp); num=tp_list(m.group(1)); den=tp_list(m.group(2))
    mnote=re.search(r'Positive logFC = higher abundance at \((.*?)\)',note)
    tool,crew,tp=d['hdr'][0][1:],d['hdr'][1][1:],d['hdr'][2][1:]
    arr=pd.DataFrame(d['rows'])
    # identify blocks
    cols=list(range(arr.shape[1]))
    def block(t): return [i for i in cols if tool[i]==t and isinstance(tp[i],str) and tp[i] not in('log2FC','p-value','adjusted p-value')]
    out={'sheet':sh,'comparison':comp,'stated_positive':mnote.group(1) if mnote else None}
    for method,fc_tool in [('featureCounts','DESeq2'),('salmon','pipeline-transcriptome-de')]:
        ci=[i for i in cols if tool[i]==method and tp[i] in num+den]
        fci=[i for i in cols if crew[i]==fc_tool and tp[i]=='log2FC']
        if not ci or not fci: out[method]=None; continue
        X=arr.iloc[:,ci].apply(pd.to_numeric,errors='coerce').to_numpy(float)
        lib=np.nansum(X,axis=0); lib[lib==0]=1
        Xn=X/lib*1e6
        isn=np.array([tp[i] in num for i in ci]); isd=np.array([tp[i] in den for i in ci])
        # require equal weight per timepoint: mean over columns
        a=Xn[:,isn].mean(1); b=Xn[:,isd].mean(1)
        keep=(X[:,isn|isd].sum(1)>=30)
        lfc_calc=np.log2((a+0.5)/(b+0.5))
        fc=pd.to_numeric(arr.iloc[:,fci[0]],errors='coerce').to_numpy(float)
        ok=keep&np.isfinite(fc)&np.isfinite(lfc_calc)
        rho=spearmanr(fc[ok],lfc_calc[ok])[0]
        # strongly changed genes by calc (|lfc|>1): sign agreement
        s=ok&(np.abs(lfc_calc)>1)&(np.abs(fc)>0.5)
        agree=np.mean(np.sign(fc[s])==np.sign(lfc_calc[s])) if s.sum() else np.nan
        out[method]=(int(ok.sum()),round(rho,3),int(s.sum()),round(agree,3))
    res.append(out)
    print(out,flush=True)
pd.DataFrame(res).to_csv('<project>/research_notes/NASA record verification/x4_fields_second_check/checks/m_gene.csv',index=False)
