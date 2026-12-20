# A8 third derivation. Stated before running: from saved parse of the workbook gene sheets (x4 m569 pickles, read only).
# For each sheet: counts = featureCounts or salmon columns of timepoints in header groups; CPM per column (column sum), group mean, lfc=log2((a+.5)/(b+.5));
# keep genes with summed count >=30; Spearman against each stated log2FC column (DESeq2 column; pipeline-transcriptome-de column). All 4 combinations.
import pickle,re,numpy as np,pandas as pd
from scipy.stats import spearmanr
D='downloads/'
for sh in ['FP1','FP2','FP3','LP1','LP2','LP4','LP5','LP6','RP1','RP2','RP4','RP5','RP6']:
    d=pickle.load(open(D+f'gene_I4-{sh}.pkl','rb'))
    comp=d['pre']['### Comparison']; m=re.match(r'\((.*)\) vs \((.*)\)',comp)
    num=[t.strip() for t in m.group(1).split(',')]; den=[t.strip() for t in m.group(2).split(',')]
    tool,crew,tp=d['hdr'][0][1:],d['hdr'][1][1:],d['hdr'][2][1:]
    arr=pd.DataFrame(d['rows']); cols=range(arr.shape[1]); out=[]
    for cm in ('featureCounts','salmon'):
        ci=[i for i in cols if tool[i]==cm and tp[i] in num+den]
        X=arr.iloc[:,ci].apply(pd.to_numeric,errors='coerce').to_numpy(float); lib=np.nansum(X,axis=0); lib[lib==0]=1; Xn=X/lib*1e6
        isn=np.array([tp[i] in num for i in ci]); isd=np.array([tp[i] in den for i in ci])
        l=np.log2((Xn[:,isn].mean(1)+.5)/(Xn[:,isd].mean(1)+.5)); keep=X.sum(1)>=30
        for fc_tool in ('DESeq2','pipeline-transcriptome-de'):
            fi=[i for i in cols if crew[i]==fc_tool and tp[i]=='log2FC']
            if not fi: continue
            f=pd.to_numeric(arr.iloc[:,fi[0]],errors='coerce').to_numpy(float); ok=keep&np.isfinite(f)&np.isfinite(l)
            out.append(f'{cm[:4]}-vs-{fc_tool[:5]} {spearmanr(f[ok],l[ok])[0]:+.3f}')
    print(sh,' | '.join(out),flush=True)
