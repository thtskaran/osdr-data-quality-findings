import numpy as np, pandas as pd, struct
CEL="downloads/"
R="data/OSD-61/"
import struct
def _rs(b,o):  # string: int32 len + bytes
    l=struct.unpack(">i",b[o:o+4])[0]; return b[o+4:o+4+l].decode("latin1"),o+4+l
def _rw(b,o):  # wstring: int32 nchars + utf16be
    l=struct.unpack(">i",b[o:o+4])[0]; return b[o+4:o+4+2*l].decode("utf-16-be"),o+4+2*l
def _hdr(b,o):
    _,o=_rs(b,o); _,o=_rs(b,o); _,o=_rw(b,o); _,o=_rw(b,o)
    n=struct.unpack(">i",b[o:o+4])[0]; o+=4
    for _ in range(n):
        _,o=_rw(b,o); l=struct.unpack(">i",b[o:o+4])[0]; o+=4+l; _,o=_rw(b,o)
    np_=struct.unpack(">i",b[o:o+4])[0]; o+=4
    for _ in range(np_): o=_hdr(b,o)
    return o
def read_cel4(p):
    b=open(p,"rb").read()
    assert b[0]==59
    ngroups,fpos=struct.unpack(">iI",b[2:10])
    gpos=fpos; out={}
    o=gpos; nxt,dpos,nds=struct.unpack(">IIi",b[o:o+12]); o+=12; gname,o=_rw(b,o)
    dpos2=dpos
    for _ in range(nds):
        o=dpos2; first,nextds=struct.unpack(">II",b[o:o+8]); o+=8
        name,o=_rw(b,o); n=struct.unpack(">i",b[o:o+4])[0]; o+=4
        for _ in range(n):
            _,o=_rw(b,o); l=struct.unpack(">i",b[o:o+4])[0]; o+=4+l; _,o=_rw(b,o)
        ncols=struct.unpack(">I",b[o:o+4])[0]; o+=4; types=[]
        for _ in range(ncols):
            cn,o=_rw(b,o); t,sz=struct.unpack(">bi",b[o:o+5]); o+=5; types.append((cn,t,sz))
        nrows=struct.unpack(">I",b[o:o+4])[0]
        if name=="Intensity":
            a=np.frombuffer(b[first:first+4*nrows],dtype=">f4").astype(float); return a,nrows,1
        dpos2=nextds
    raise Exception("no Intensity")
files=["Flight_t1","Flight_t2","Flight_t3","Ground_t1","Ground_t2","Ground_t3"]
cel={}
for f in files:
    m,r,c=read_cel4(CEL+f+"_tail.CEL"); cel[f]=m; print(f,r,c,len(m),"median",np.median(m))
t=pd.read_csv(R+"GLDS-61_array_normalized_intensities_probe_GLmicroarray.csv",usecols=lambda c:c=="ProbeID" or c.startswith("Mmus"),low_memory=False)
t=t.dropna(subset=["ProbeID"]); pid=t.ProbeID.astype(int).values
print("probe rows",len(t),"ProbeID range",pid.min(),pid.max())
runs=pd.read_csv(R+"GLDS-61_array_microarray_v0_runsheet.csv")
att={r["Sample Name"]:r["Array Data File Name"].replace("GLDS-61_microarray_","").replace("_tail.CEL","") for _,r in runs.iterrows()}
sample_cols=[c for c in t.columns if c.startswith("Mmus")]
from scipy.stats import spearmanr
res=pd.DataFrame(index=[c.replace("Mmus_C57-10J_SKN_","") for c in sample_cols],columns=files,dtype=float)
for c in sample_cols:
    v=t[c].values.astype(float); ok=~np.isnan(v)
    for f in files:
        x=cel[f][pid[ok]-1]   # ProbeID treated as 1-based cell index
        res.loc[c.replace("Mmus_C57-10J_SKN_",""),f]=spearmanr(v[ok],x).correlation
pd.set_option("display.width",200)
print(res.round(4))
print("\nNASA column -> best-matching raw CEL | file NASA's assay table attaches | file name implied by sample table's Source Name")
src={r["Sample Name"]:r["Source Name"] for _,r in runs.iterrows()}
for c in sample_cols:
    k=c.replace("Mmus_C57-10J_SKN_",""); s=src[c]; implied=s.split()[0]+"_t"+s[-1]
    print(k,"->",res.loc[k].idxmax(),"| attached:",att[c],"| source-name-implied:",implied)
