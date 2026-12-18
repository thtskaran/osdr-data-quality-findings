"""Sensitivity: the same contrasts fitted on only the two groups compared (a user re-running a two-group DESeq2) -- explains differences to the first checker's simplified numbers."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
rows=[]
def run(osd,num,den,ex,label):
    cnt,st,con=load_study(osd)
    keep=[i for i in st.index if st[i] in (num,den) and i not in ex]
    r=run_deseq(cnt[keep],st[keep],[(num,den)])[(num,den)]
    rows.append(dict(osd=osd,label=label,n_num=int((st[keep]==num).sum()),n_den=int((st[keep]==den).sum()),sig_padj05=int((r.padj<0.05).sum()),sig_padj10=int((r.padj<0.1).sum()),sig_p05=int((r.pvalue<=0.05).sum()),n_tested=int(r.padj.notna().sum())))
    print(rows[-1],flush=True)
cnt,st,con=load_study(244)
F="Space.Flight....30.day...On.Earth...Upon.euthanasia"; G="Ground.Control....30.day...On.Earth...Upon.euthanasia"
ex2=[i for i in st.index if short(i) in ("TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8")]
run(244,F,G,[],"244 F30vsG30 pairwise all"); run(244,F,G,ex2,"244 F30vsG30 pairwise excl 2 named")
cnt,st,con=load_study(515)
ex3=[i for i in st.index if short(i) in ("RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9")]
run(515,"Space.Flight","Ground.Control",[],"515 FvsG pairwise all"); run(515,"Space.Flight","Ground.Control",ex3,"515 FvsG pairwise excl F7F8F9")
cnt,st,con=load_study(576)
v1=[i for i in st.index if i=="RR23_R-TA_VIV_V1"]
for a,b in (("Space.Flight","Vivarium.Control"),("Ground.Control","Vivarium.Control")):
    run(576,a,b,[],f"576 {a[:5]}v{b[:5]} pairwise all"); run(576,a,b,v1,f"576 {a[:5]}v{b[:5]} pairwise excl V1")
pd.DataFrame(rows).to_csv(f"{OUT}/out/pairwise_sensitivity.csv",index=False)
