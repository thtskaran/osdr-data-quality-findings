import zlib,glob,os
X='downloads/'
comp=str.maketrans('ACGT','TGCA')
rc=lambda s:s.translate(comp)[::-1]
def reads(path):
    d=zlib.decompressobj(31); buf=b''
    with open(path,'rb') as f:
        while True:
            c=f.read(1<<20)
            if not c: break
            try: buf+=d.decompress(c)
            except Exception: break
    L=buf.decode('ascii','ignore').split('\n'); n=len(L)//4
    return [L[4*i+1] for i in range(n-1)][:80000]
# short diagnostic motifs written down before counting (both strands)
M={
 'human_Alu_core':'GGCTCACGCCTGTAATCCCAGCA',
 'mouse_B1_core':'GCGCACGCCTTTAATCCCAGCAC',
 'human_satIII_(GGAAT)n':'GGAATGGAATGGAATGGAATGGAAT',
 'mouse_major_satellite':'GGACCTGGAATATGGCGAG',
 'mouse_minor_satellite':'CATATTCCAGGTCCTTCAGTGTGC',
 'human_alpha_sat_(AATGG)':'AAAGGTCAATATGTAGAAGGC',
}
print('file\treads\t'+'\t'.join(M))
for p in sorted(glob.glob(X+'c2/*_1.part.gz')):
    rs=reads(p);N=len(rs)
    row=[]
    for k,m in M.items():
        a=rc(m); row.append(round(100*sum(1 for r in rs if m in r or a in r)/N,3))
    print(os.path.basename(p)[:-8],N,*row,sep='\t')
