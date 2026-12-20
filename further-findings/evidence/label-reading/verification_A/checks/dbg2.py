import json,zlib,collections,sys
R='downloads/'
Y=json.load(open(R+'ymarkers_25mers.json'));K=25
def lowc(k): return len({k[i:i+3] for i in range(len(k)-2)})<=6
Y={k:g for k,g in Y.items() if not lowc(k)}
for acc in sys.argv[1:]:
    txt=zlib.decompressobj(31).decompress(open(R+f'osd340/{acc}_2.part.gz','rb').read()).decode().split('\n')
    c=collections.Counter()
    for i in range(1,len(txt)-1,4):
        s=txt[i]
        g=[Y[s[j:j+K]] for j in range(len(s)-K+1) if s[j:j+K] in Y]
        if g: c[g[0]]+=1
    print(acc,(len(txt)//4),dict(c))
