# (1) Are the count columns labelled correctly? compare counts of the same crew/timepoint across sheets.
# (2) Is the sheet log2FC consistent with the difference of two control sheets (LPx - FP1)?
import pickle,numpy as np,pandas as pd
from scipy.stats import spearmanr
D='<project>/external/verification/x4_fields_second_check/m569/'
def get(sh):
    d=pickle.load(open(D+f'gene_I4-{sh}.pkl','rb'))
    tool,crew,tp=d['hdr'][0][1:],d['hdr'][1][1:],d['hdr'][2][1:]
    arr=pd.DataFrame(d['rows']); arr.index=d['ids']
    return d,tool,crew,tp,arr
def col(arr,tool,crew,tp,method,c,t):
    i=[k for k in range(len(tool)) if tool[k]==method and crew[k]==c and tp[k]==t]
    return pd.to_numeric(arr.iloc[:,i[0]],errors='coerce') if i else None
FP1=get('FP1')
print('--- count-column identity across sheets (featureCounts): fraction of genes with identical counts')
for sh,ref in [('RP1','FP1'),('RP2','FP2'),('RP4','FP3'),('LP1','FP2'),('LP2','FP2')]:
    S=get(sh); R=get(ref)
    for t in ['R+1','R+45','R+82','R+194']:
        for method in ['featureCounts','salmon']:
            vals=[]
            for c in ['C001','C002','C003','C004']:
                a=col(S[4],S[1],S[2],S[3],method,c,t); b=col(R[4],R[1],R[2],R[3],method,c,t)
                if a is None or b is None: continue
                idx=a.index.intersection(b.index)
                vals.append(float((a[idx].values==b[idx].values).mean()))
            if vals: print(sh,'vs',ref,t,method,'identical-fraction by crew',np.round(vals,3))
print('--- identity check: RPx log2FC should equal (LP log2FC - FP1 log2FC) if signs are right (R+x vs R+1 = (R+x vs pre) - (R+1 vs pre))')
def fc(sh,which):
    d,tool,crew,tp,arr=get(sh)
    i=[k for k in range(len(tool)) if crew[k]==which and tp[k]=='log2FC'][0]
    return pd.to_numeric(arr.iloc[:,i],errors='coerce')
for rp,lp in [('RP1','LP1'),('RP2','LP2'),('RP4','LP4')]:
    for which in ['DESeq2','pipeline-transcriptome-de']:
        a=fc(rp,which); b=fc(lp,which)-fc('FP1',which)
        ok=a.notna()&b.notna()
        r=spearmanr(a[ok],b[ok])[0]
        slope=np.polyfit(b[ok],a[ok],1)[0]
        print(rp,'vs',lp,'-FP1',which,'n=',int(ok.sum()),'spearman',round(r,3),'slope',round(slope,3))
# (3) high-expression restricted correlation of FP1 featureCounts section
d,tool,crew,tp,arr=FP1
ci=[k for k in range(len(tool)) if tool[k]=='featureCounts']
X=arr.iloc[:,ci].apply(pd.to_numeric,errors='coerce').to_numpy(float)
isn=np.array([tp[k]=='R+1' for k in ci]); isd=~isn
lib=X.sum(0); Xn=X/lib*1e6
lf=np.log2((Xn[:,isn].mean(1)+0.5)/(Xn[:,isd].mean(1)+0.5))
i=[k for k in range(len(tool)) if crew[k]=='DESeq2' and tp[k]=='log2FC'][0]
f=pd.to_numeric(arr.iloc[:,i],errors='coerce').to_numpy(float)
for thr in (30,100,300,1000):
    k=(X.sum(1)>=thr)&np.isfinite(f)
    print('FP1 featureCounts/DESeq2 control: genes with total count >=',thr,'n=',int(k.sum()),'spearman',round(spearmanr(f[k],lf[k])[0],3))
