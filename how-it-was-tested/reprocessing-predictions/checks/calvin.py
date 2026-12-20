# Minimal reader for Affymetrix Calvin (command console) CEL files: returns the Intensity dataset (float32).
import struct, numpy as np
def _rs(b,p):  # string
    n,=struct.unpack('>i',b[p:p+4]); return b[p+4:p+4+n].decode('latin1'),p+4+n
def _rw(b,p):  # wide string
    n,=struct.unpack('>i',b[p:p+4]); return b[p+4:p+4+2*n].decode('utf-16-be'),p+4+2*n
def read_calvin_intensity(path):
    b=open(path,'rb').read()
    assert b[0]==59 and b[1]==1, (b[0],b[1])
    ngroups,first=struct.unpack('>iI',b[2:10])
    out={}
    gp=first
    for _ in range(ngroups):
        nxt,dsp,nds=struct.unpack('>IIi',b[gp:gp+12]); name,_p=_rw(b,gp+12)
        dp=dsp
        for _d in range(nds):
            datapos,nextpos=struct.unpack('>II',b[dp:dp+8]); p=dp+8
            dname,p=_rw(b,p)
            npar,=struct.unpack('>i',b[p:p+4]); p+=4
            for _ in range(npar):
                _,p=_rw(b,p); n,=struct.unpack('>i',b[p:p+4]); p+=4+n; _,p=_rw(b,p)
            ncol,=struct.unpack('>i',b[p:p+4]); p+=4
            cols=[]
            for _ in range(ncol):
                cn,p=_rw(b,p); t,sz=struct.unpack('>bi',b[p:p+5]); p+=5; cols.append((cn,t,sz))
            nrow,=struct.unpack('>I',b[p:p+4])
            rowbytes=sum(c[2] for c in cols)
            out[dname]=(datapos,nrow,cols,rowbytes)
            dp=nextpos
        gp=nxt
    pos,nrow,cols,rb=out['Intensity']
    a=np.frombuffer(b[pos:pos+nrow*4],dtype='>f4').astype(float)
    return a,{k:(v[1],v[3]) for k,v in out.items()}
if __name__=='__main__':
    import sys
    a,info=read_calvin_intensity(sys.argv[1]); print(info,a[:5],np.median(a),a.min(),a.max())
