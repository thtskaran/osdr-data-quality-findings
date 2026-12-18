"""Which genes drive the difference between 'all samples' and 'affected samples excluded'?
 - lost/gained significant genes (padj<0.05) between scenarios
 - data-defined contaminant signature: genes whose CPM in the affected samples is >=4x the median CPM of the remaining samples of the two compared groups (CPM>=5 in the affected samples)
 - fraction of the significant genes of the 'all' analysis that are in that signature (and sign-consistent)
 - largest-|stat| genes with symbols and the affected-vs-rest CPM ratio."""
import sys,gzip; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
sym=load_symbols()
def res(osd,sc,cn): return pd.read_csv(f"{EXT}/de/{osd}_{sc}_{cn}.csv.gz",index_col=0)
def analyse(osd,cn,sc_all,sc_ex,affected_short,groups,label):
    cnt,st,con=load_study(osd); cp=cpm(cnt)
    aff=[i for i in st.index if short(i) in affected_short]; assert len(aff)==len(affected_short),(aff,affected_short)
    rest=[i for i in st.index if i not in aff and st[i] in groups]
    ratio=(cp[aff].median(axis=1)+0.5)/(cp[rest].median(axis=1)+0.5)
    sig_aff=(cp[aff].median(axis=1)>=5)&(ratio>=4)         # elevated in affected
    dep_aff=(cp[rest].median(axis=1)>=5)&(ratio<=0.25)     # depleted in affected
    a=res(osd,sc_all,cn); b=res(osd,sc_ex,cn)
    sa=a.index[a.padj<0.05]; sb=b.index[b.padj<0.05]
    lost=sa.difference(sb); gained=sb.difference(sa); kept=sa.intersection(sb)
    up=a.loc[sa][a.loc[sa].log2FoldChange>0].index; dn=a.loc[sa][a.loc[sa].log2FoldChange<0].index
    aff_in_numerator=None
    out=dict(label=label,osd=osd,contrast=cn,affected=";".join(affected_short),n_sig_all=len(sa),n_sig_excl=len(sb),n_lost=len(lost),n_gained=len(gained),n_kept=len(kept),
        frac_lost_of_all=len(lost)/max(1,len(sa)),
        sig_all_in_elevated_sig=int(sig_aff.reindex(sa).fillna(False).sum()),sig_all_in_depleted_sig=int(dep_aff.reindex(sa).fillna(False).sum()),
        lost_in_elevated=int(sig_aff.reindex(lost).fillna(False).sum()),lost_in_depleted=int(dep_aff.reindex(lost).fillna(False).sum()),
        kept_in_elevated=int(sig_aff.reindex(kept).fillna(False).sum()),kept_in_depleted=int(dep_aff.reindex(kept).fillna(False).sum()),
        n_elevated_signature=int(sig_aff.sum()),n_depleted_signature=int(dep_aff.sum()),
        sig_all_up=len(up),sig_all_down=len(dn),
        up_in_elevated=int(sig_aff.reindex(up).fillna(False).sum()),down_in_depleted=int(dep_aff.reindex(dn).fillna(False).sum()))
    # remaining significant genes: sign agreement between all and excl
    both=a.index.intersection(b.index)
    out["sign_agree_among_sig_all_tested_both"]=float((np.sign(a.loc[sa.intersection(both)].log2FoldChange)==np.sign(b.loc[sa.intersection(both)].log2FoldChange)).mean())
    out["corr_lfc_all_vs_excl"]=float(np.corrcoef(a.loc[both].log2FoldChange.fillna(0),b.loc[both].log2FoldChange.fillna(0))[0,1])
    top=a.assign(sym=[sym.get(i,i) for i in a.index],ratio=ratio.reindex(a.index),padj_excl=b.padj.reindex(a.index),lfc_excl=b.log2FoldChange.reindex(a.index)).dropna(subset=["stat"])
    top=top.reindex(top.stat.abs().sort_values(ascending=False).index).head(30)[["sym","log2FoldChange","padj","ratio","lfc_excl","padj_excl"]]
    return out,top
rows=[];pd.set_option("display.width",220)
jobs=[("X2-G_244_F30vG30_2named",244,"F30_vs_G30","all","excl_2named_flightLAR",["TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8"],None),
      ("X2-G_244_F30vG30_blindT1",244,"F30_vs_G30","all","excl_blindT1",None,None),
      ("X2-H_515_FvG_F7F8F9",515,"F_vs_G","all","excl_F7F8F9",["RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9"],None),
      ("X2-H_515_FvG_5named",515,"F_vs_G","all","excl_5named",["RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9","RR23_TMS_GC_G7","RR23_TMS_VIV_V9"],None)]
G244={"F30_vs_G30":["Space.Flight....30.day...On.Earth...Upon.euthanasia","Ground.Control....30.day...On.Earth...Upon.euthanasia"],"F60_vs_G60":["Space.Flight....60.day...On.ISS...Carcass","Ground.Control....60.day...On.Earth...Carcass"]}
for lab,osd,cn,sa,se,aff,_ in jobs:
    if aff is None:
        t1=pd.read_csv(f"{OUT}/out/thymus_blind_{osd}.csv",index_col=0); cnt,st,con=load_study(osd)
        aff=[short(i) for i in st.index if short(i) in set(t1.index[t1.tier=="T1"])]
    groups=G244[cn] if osd==244 else {"F_vs_G":["Space.Flight","Ground.Control"]}[cn]
    o,top=analyse(osd,cn,sa,se,aff,groups,lab); rows.append(o)
    print("\n#####",lab); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in o.items() if k not in("affected",)})
    print("excluded:",aff); print(top.round(3).to_string())
# OSD-576 V1: genes whose significance appears when V1 removed
cnt,st,con=load_study(576); cp=cpm(cnt)
v1="RR23_R-TA_VIV_V1"; rest=[i for i in st.index if i!=v1]
for cn in ("F_vs_G","F_vs_V","G_vs_V"):
    a=res(576,"all",cn); b=res(576,"excl_V1",cn)
    sa=a.index[a.padj<0.05]; sb=b.index[b.padj<0.05]; lost=sa.difference(sb); gained=sb.difference(sa)
    vv=cp[v1]; vm=cp[[i for i in st.index if "VIV" in st[i] or "Vivarium" in st[i] and i!=v1]].median(axis=1)
    allmed=cp[rest].median(axis=1)
    lowv1=(allmed>=20)&((vv+0.5)/(allmed+0.5)<0.1)
    hiv1=(vv>=20)&((vv+0.5)/(allmed+0.5)>10)
    rows.append(dict(label=f"X2-I_576_{cn}",osd=576,contrast=cn,affected=v1,n_sig_all=len(sa),n_sig_excl=len(sb),n_lost=len(lost),n_gained=len(gained),n_kept=len(sa.intersection(sb)),
        gained_with_V1_far_below_median=int(lowv1.reindex(gained).fillna(False).sum()),gained_with_V1_far_above_median=int(hiv1.reindex(gained).fillna(False).sum()),
        n_genes_V1_far_below=int(lowv1.sum()),n_genes_V1_far_above=int(hiv1.sum()),
        median_padj_ratio_gained=float((a.padj.reindex(gained)/b.padj.reindex(gained)).median())))
    g=gained
    print(f"\n##### X2-I 576 {cn}: all={len(sa)} excl={len(sb)} lost={len(lost)} gained={len(gained)}; gained genes where V1 is >10x below the study median: {int(lowv1.reindex(g).fillna(False).sum())} ; >10x above: {int(hiv1.reindex(g).fillna(False).sum())}; genes overall V1 far below: {int(lowv1.sum())}")
    t=b.loc[gained].assign(sym=[sym.get(i,i) for i in gained]).sort_values("padj").head(15)[["sym","log2FoldChange","padj"]]; t["padj_all"]=a.padj.reindex(t.index); print(t.round(4).to_string())
pd.DataFrame(rows).to_csv(f"{OUT}/out/drivers_summary.csv",index=False)
