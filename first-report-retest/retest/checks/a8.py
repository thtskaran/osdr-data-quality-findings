# Test fixed in advance: genes with summed featureCounts >=20 over the sheet's featureCounts columns;
# computed lfc = log2((mean num +0.5)/(mean den +0.5)) over featureCounts columns whose row-9 label is in the numerator/denominator set of the header B4;
# result = Spearman rho between computed lfc and each stated log2FC column (rows>=11), plus sign agreement among |computed|>1.
import openpyxl, re, numpy as np, pandas as pd, sys
from scipy.stats import spearmanr
f='data/OSD-569/GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx'
wb=openpyxl.load_workbook(f,read_only=True)
for sn in wb.sheetnames:
    ws=wb[sn]
    rows=list(ws.iter_rows(min_row=1,max_row=9,values_only=True))
    comp=rows[3][1]; note=str(rows[5][1])
    r7=rows[6]; r9=rows[8]
    m=re.match(r'\((.*?)\)\s*vs\s*\((.*?)\)',comp)
    num=[x.strip() for x in m.group(1).split(',')]; den=[x.strip() for x in m.group(2).split(',')]
    fcc=[i for i,x in enumerate(r7) if x=='featureCounts']
    ni=[i for i in fcc if r9[i] in num]; di=[i for i in fcc if r9[i] in den]
    fc_cols=[i for i,x in enumerate(r9) if x=='log2FC' or (x and 'log2' in str(x))]
    data=list(ws.iter_rows(min_row=11,values_only=True))
    def num_(v):
        try: return float(v)
        except: return np.nan
    X=np.array([[num_(r[i]) for i in ni+di] for r in data]); 
    tot=np.nansum(np.array([[num_(r[i]) for i in fcc] for r in data]),axis=1)
    lfc=np.log2((np.nanmean(X[:,:len(ni)],axis=1)+0.5)/(np.nanmean(X[:,len(ni):],axis=1)+0.5))
    out=[]
    for c in fc_cols:
        s=np.array([num_(r[c]) for r in data]); ok=(tot>=20)&~np.isnan(s)&~np.isnan(lfc)
        rho=spearmanr(lfc[ok],s[ok])[0]
        big=ok&(np.abs(lfc)>1)&(s!=0)
        agree=np.mean(np.sign(lfc[big])==np.sign(s[big])) if big.sum() else np.nan
        out.append((str(r7[c]),openpyxl.utils.get_column_letter(c+1),int(ok.sum()),round(rho,3),round(agree,3),int(big.sum())))
    print(sn,'| header:',comp,'| num',num,'den',den,'| note2:',note[:70],'| ncols num/den',len(ni),len(di),flush=True)
    for o in out: print('    fc col',o,flush=True)
