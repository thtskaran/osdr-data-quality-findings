"""How much of the 'flight' profile is the contamination profile?  Spearman across genes between (a) the flight-vs-ground log2FC and (b) log2 CPM ratio (affected samples / other samples of the two groups)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
from scipy.stats import spearmanr
sym=load_symbols()
def run(osd,cn,groups,aff_short,sc_list,label):
    cnt,st,con=load_study(osd); cp=cpm(cnt)
    aff=[i for i in st.index if short(i) in aff_short]; rest=[i for i in st.index if i not in aff and st[i] in groups]
    ok=(cp[rest].mean(axis=1)>5)
    lr=np.log2((cp[aff].mean(axis=1)+1)/(cp[rest].mean(axis=1)+1))
    out=[]
    for sc in sc_list:
        r=pd.read_csv(f"{EXT}/de/{osd}_{sc}_{cn}.csv.gz",index_col=0)
        j=r.join(lr.rename("lr"),how="inner"); j=j[ok.reindex(j.index).fillna(False)&j.log2FoldChange.notna()]
        rho=spearmanr(j.log2FoldChange,j.lr)[0]
        sig=j[j.padj<0.05]; rho_s=spearmanr(sig.log2FoldChange,sig.lr)[0] if len(sig)>10 else np.nan
        out.append(dict(label=label,scenario=sc,n_genes=len(j),spearman_lfc_vs_contamination_ratio_all=round(rho,3),n_sig=len(sig),spearman_in_sig=round(rho_s,3) if rho_s==rho_s else None))
    return out
rows=[]
G30=["Space.Flight....30.day...On.Earth...Upon.euthanasia","Ground.Control....30.day...On.Earth...Upon.euthanasia"]
rows+=run(244,"F30_vs_G30",G30,["TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8"],["all","excl_2named_flightLAR"],"244 vs 2 named flight samples")
t1=pd.read_csv(f"{OUT}/out/thymus_blind_244.csv",index_col=0); cnt,st,_=load_study(244)
t1s=[short(i) for i in st.index if short(i) in set(t1.index[t1.tier=="T1"]) and st[i] in G30]
rows+=run(244,"F30_vs_G30",G30,t1s,["all","excl_blindT1"],"244 vs blind-T1 members of the two compared groups")
rows+=run(515,"F_vs_G",["Space.Flight","Ground.Control"],["RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9"],["all","excl_F7F8F9"],"515 vs F7,F8,F9")
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/out/profile_corr.csv",index=False); print(D.to_string(index=False))
print("244 T1 samples in compared groups:",t1s)
