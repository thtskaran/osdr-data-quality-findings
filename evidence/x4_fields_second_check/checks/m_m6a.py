import pickle,re,numpy as np,pandas as pd
from scipy.stats import spearmanr
D='<project>/external/verification/x4_fields_second_check/m569/'
sheets=['FP1','FP2','FP3','RP1','RP2','RP4','RP5','RP6','LP1','LP2','LP4','LP5','LP6']
res=[]
for sh in sheets:
    d=pickle.load(open(D+f'm6a_I4-{sh}.pkl','rb'))
    comp=d['pre']['### Comparison']
    m=re.match(r'\((.*)\) vs \((.*)\)',comp); num=[t.strip() for t in m.group(1).split(',')]; den=[t.strip() for t in m.group(2).split(',')]
    crew,tp=d['hdr'][2][2:],d['hdr'][3][2:]   # skip two id cols? hdr rows are rows index 6..9 -> [note3,note4,crew,tp]
    arr=pd.DataFrame(d['rows'])
    # first cols: gene ENSEMBL, gene position, then data (because transcript id sits in the index column)
    # header rows have transcript/position/gene/gene in first 4 entries relative to r[0:]; data rows: r[0]=position
    # rows tuples start from column B: position, gene id, gene pos, values...
    hdr_tp=d['hdr'][3]; hdr_crew=d['hdr'][2]
    # hdr lists start at column A; rows list starts at column B -> align by dropping hdr[0]
    tpB=hdr_tp[1:]; crewB=hdr_crew[1:]
    vcols=[i for i,(c,t) in enumerate(zip(crewB,tpB)) if isinstance(t,str) and (t in num+den)]
    X=arr.iloc[:,vcols].apply(pd.to_numeric,errors='coerce').to_numpy(float)
    isn=np.array([tpB[i] in num for i in vcols]); isd=np.array([tpB[i] in den for i in vcols])
    a=np.nanmean(np.where(isn[None,:],X,np.nan),axis=1); b=np.nanmean(np.where(isd[None,:],X,np.nan),axis=1)
    nn=np.sum(np.isfinite(X[:,isn]),axis=1); nd=np.sum(np.isfinite(X[:,isd]),axis=1)
    diff=(a-b)*100
    ci=[i for i,t in enumerate(tpB) if isinstance(t,str) and 'methylation difference' in t][0]
    md=pd.to_numeric(arr.iloc[:,ci],errors='coerce').to_numpy(float)
    ok=np.isfinite(diff)&np.isfinite(md)&(nn>=2)&(nd>=2)
    rho=spearmanr(diff[ok],md[ok])[0]
    s=ok&(np.abs(diff)>5)&(np.abs(md)>5)
    agree=np.mean(np.sign(diff[s])==np.sign(md[s])) if s.sum() else np.nan
    # fraction with positive reported difference overall
    out=dict(sheet=sh,comparison=comp,n_rows_used=int(ok.sum()),spearman=round(float(rho),3),n_strong=int(s.sum()),sign_agree=round(float(agree),3) if s.sum() else None)
    print(out,flush=True); res.append(out)
pd.DataFrame(res).to_csv('<project>/research_notes/NASA record verification/x4_fields_second_check/checks/m_m6a.csv',index=False)
