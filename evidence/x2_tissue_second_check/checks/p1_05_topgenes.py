"""For a sample: top genes by CPM, and genes with largest log-fold excess/deficit vs study median (no model)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
def run(osd,s,n=25):
    cnt=load_counts(osd); sym=load_symbols()
    cnt.columns=[short(c) for c in cnt.columns]
    cp=cpm(cnt)
    cols=[c for c in cp.columns if c==s]
    assert len(cols)==1,(s,cols)
    others=cp.drop(columns=s)
    med=others.median(axis=1)
    d=pd.DataFrame({"sym":[sym.get(i,i) for i in cp.index],"cpm":cp[s],"median_others":med,"max_others":others.max(axis=1)},index=cp.index)
    print(f"\n##### OSD-{osd} {s}: top by CPM")
    print(d.sort_values("cpm",ascending=False).head(n).round(1).to_string())
    d["excess"]=d.cpm-d.median_others
    print(f"--- biggest excess over study median")
    print(d.sort_values("excess",ascending=False).head(n).round(1).to_string())
    print(f"--- biggest deficit")
    print(d.sort_values("excess").head(12).round(1).to_string())
import sys
for a in sys.argv[1:]:
    osd,s=a.split(":"); run(int(osd),s)
