import gzip, glob, os, sys, math
D='downloads/'
K=25
comp=str.maketrans('ACGT','TGCA')
def rc(s): return s.translate(comp)[::-1]
def readfa(files):
    seqs=[]
    for f in files:
        cur=[]
        for line in open(f):
            if line.startswith('>'):
                if cur: seqs.append(''.join(cur)); cur=[]
            else: cur.append(line.strip().upper())
        if cur: seqs.append(''.join(cur))
    return seqs
def kmers(seqs):
    s=set()
    for q in seqs:
        for i in range(len(q)-K+1):
            m=q[i:i+K]
            if 'N' in m: continue
            r=rc(m); s.add(m if m<r else r)
    return s
Y=kmers(readfa(glob.glob(D+'Y_*.fa')))
X=kmers(readfa(glob.glob(D+'X_*.fa')))
Ys=Y-X
print('Y kmers',len(Y),'shared with X',len(Y&X),'Y-specific',len(Ys))
runs={'test_archiveM_nasaF':['7749713','7749714','7749727','7749729'],'test_archiveF_nasaM':['7749710','7749719','7749722','7749724'],
      'ctrl_F':['7749743','7749706','7749707'],'ctrl_M':['7749715','7749716','7749705']}
res={}
for grp,rl in runs.items():
    for r in rl:
        f=D+'SRR%s.2.gz'%r
        if not os.path.exists(f): continue
        n=0;h=0
        try:
            with gzip.open(f,'rt') as fh:
                while True:
                    a=fh.readline()
                    if not a: break
                    s=fh.readline().strip().upper(); fh.readline(); fh.readline()
                    n+=1
                    hit=False
                    for i in range(0,len(s)-K+1):
                        m=s[i:i+K]; r2=rc(m); c=m if m<r2 else r2
                        if c in Ys: hit=True;break
                    if hit:h+=1
        except EOFError:
            pass  # truncated range download: use reads read so far
        res[(grp,r)]=(n,h)
        print(grp,'SRR'+r,'reads',n,'Yreads',h,'per_million %.1f'%(1e6*h/max(n,1)),flush=True)
def rate(g): return [1e6*h/max(n,1) for (gg,r),(n,h) in res.items() if gg==g]
f=rate('ctrl_F'); m=rate('ctrl_M')
if f and m:
    print('female controls',f,'male controls',m)
    usable=min(m)>=5*max(f) if max(f)>0 else min(m)>0
    print('usable (min male >= 5x max female):',usable)
    mid=math.sqrt(max(max(f),0.5)*min(m)); print('midpoint',mid)
    for (g,r),(n,h) in res.items():
        if g.startswith('test'):
            rt=1e6*h/max(n,1); call='male' if rt>mid else 'female'
            arch='male' if g=='test_archiveM_nasaF' else 'female'
            print(g,'SRR'+r,'rate %.1f'%rt,'call',call,'archive says',arch,'agrees' if call==arch else 'DISAGREES')
