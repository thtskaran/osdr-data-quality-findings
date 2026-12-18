"""Part 2 core: NASA-style DESeq2 (pydeseq2, all groups in one model, group factor from NASA's SampleTable) for each scenario of excluded samples.
Usage: p2_04_scenarios.py <osd> ; scenarios and contrasts are defined below. Writes external/.../de/<osd>_<scenario>_<contrast>.csv.gz and checks/out/scen_<osd>.csv"""
import sys, time; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
osd=int(sys.argv[1])
cnt,st,con=load_study(osd)
only=sys.argv[2:]  # optional scenario names to run
def S(*names):  # names are 'short' suffixes; resolve against SampleTable index
    out=[]
    for n in names:
        c=[i for i in st.index if short(i)==n]
        assert len(c)==1,(n,c); out.append(c[0])
    return out
if osd==244:
    G30="Ground.Control....30.day...On.Earth...Upon.euthanasia"; F30="Space.Flight....30.day...On.Earth...Upon.euthanasia"
    G60="Ground.Control....60.day...On.Earth...Carcass"; F60="Space.Flight....60.day...On.ISS...Carcass"
    B1="Basal.Control...1.day...On.Earth...Upon.euthanasia"; BC="Basal.Control...1.day...On.Earth...Carcass"
    contrasts={"F30_vs_G30":(F30,G30),"F60_vs_G60":(F60,G60),"F30_vs_B1":(F30,B1),"G30_vs_B1":(G30,B1),"F60_vs_F30":(F60,F30)}
    five=S("TMS_BSL_LAR_Rep4_B4","TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8","TMS_BSL_ISS-T_Rep2_B2","TMS_FLT_ISS-T_Rep8_F8")
    t1=pd.read_csv(f"{OUT}/out/thymus_blind_244.csv",index_col=0)
    inset=lambda tier:[i for i in st.index if short(i) in set(t1.index[t1.tier.isin(tier)])]
    scen={"all":[],
          "excl_2named_flightLAR":S("TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8"),
          "excl_5named":five,
          "excl_blindT1":inset(["T1"]),
          "excl_blindT1T2":inset(["T1","T2"]),
          "excl_blindT1T2T3":inset(["T1","T2","T3"]),
          "excl_flightLAR_T1T2":[i for i in inset(["T1","T2"]) if "FLT_LAR" in i]}
elif osd==515:
    contrasts={"F_vs_G":("Space.Flight","Ground.Control"),"F_vs_V":("Space.Flight","Vivarium.Control"),"G_vs_V":("Ground.Control","Vivarium.Control")}
    t1=pd.read_csv(f"{OUT}/out/thymus_blind_515.csv",index_col=0)
    inset=lambda tier:[i for i in st.index if short(i) in set(t1.index[t1.tier.isin(tier)])]
    scen={"all":[],
          "excl_F7F8F9":S("RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9"),
          "excl_F7F8":S("RR23_TMS_FLT_F7","RR23_TMS_FLT_F8"),
          "excl_5named":S("RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9","RR23_TMS_GC_G7","RR23_TMS_VIV_V9"),
          "excl_blindT1T2":inset(["T1","T2"]),
          "excl_blindT1T2T3":inset(["T1","T2","T3"])}
elif osd==576:
    contrasts={"F_vs_G":("Space.Flight","Ground.Control"),"F_vs_V":("Space.Flight","Vivarium.Control"),"G_vs_V":("Ground.Control","Vivarium.Control")}
    scen={"all":[],"excl_V1":S("RR23_R-TA_VIV_V1")}
else:
    # generic 2-group studies (421, 289): flagged by blind screen supplied below if available
    raise SystemExit("unsupported osd here")
os.makedirs(f"{EXT}/de",exist_ok=True)
rows=[]
for sn,ex in scen.items():
    if only and sn not in only: continue
    keep=[i for i in st.index if i not in ex]
    t=time.time()
    res=run_deseq(cnt[keep],st[keep],list(contrasts.values()))
    for cn,(num,den) in contrasts.items():
        r=res[(num,den)]; r.to_csv(f"{EXT}/de/{osd}_{sn}_{cn}.csv.gz")
        gs=st[keep].value_counts()
        rows.append(dict(osd=osd,scenario=sn,n_excluded=len(ex),excluded=";".join(short(x) for x in ex),contrast=cn,
            n_num=int(gs.get(num,0)),n_den=int(gs.get(den,0)),
            sig_padj05=int((r.padj<0.05).sum()),sig_padj10=int((r.padj<0.1).sum()),sig_p05=int((r.pvalue<=0.05).sum()),
            sig_padj05_lfc1=int(((r.padj<0.05)&(r.log2FoldChange.abs()>1)).sum()),n_tested=int(r.padj.notna().sum())))
    print(sn,"excluded",len(ex),"time",round(time.time()-t),"s",flush=True)
D=pd.DataFrame(rows)
tag="_".join(only) if only else "all"
D.to_csv(f"{OUT}/out/scen_{osd}_{tag}.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.max_colwidth",40)
print(D.drop(columns=["excluded"]).to_string(index=False))
