"""Control: does removing the SAME NUMBER of other flight samples collapse the result as well?  (all-groups model, flight vs ground)"""
import sys,itertools,random; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
osd=int(sys.argv[1]); rows=[]
cnt,st,con=load_study(osd)
if osd==244:
    F="Space.Flight....30.day...On.Earth...Upon.euthanasia"; G="Ground.Control....30.day...On.Earth...Upon.euthanasia"
    named=[i for i in st.index if short(i) in ("TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8")]
    others=[i for i in st.index if st[i]==F and i not in named]; k=2
else:
    F="Space.Flight"; G="Ground.Control"
    named=[i for i in st.index if short(i) in ("RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9")]
    others=[i for i in st.index if st[i]==F and i not in named]; k=3
combos=list(itertools.combinations(others,k)); random.Random(7).shuffle(combos); combos=combos[:int(sys.argv[2])]
print("flight samples:",[short(i) for i in st.index if st[i]==F],"named:",[short(i) for i in named],"n combos",len(combos),flush=True)
for c in combos:
    keep=[i for i in st.index if i not in c]
    r=run_deseq(cnt[keep],st[keep],[(F,G)])[(F,G)]
    rows.append(dict(osd=osd,removed=";".join(short(x) for x in c),n_flight_left=len(others)+len(named)-k,sig_padj05=int((r.padj<0.05).sum()),sig_padj10=int((r.padj<0.1).sum()),sig_p05=int((r.pvalue<=0.05).sum())))
    print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv(f"{OUT}/out/random_control_{osd}.csv",index=False)
