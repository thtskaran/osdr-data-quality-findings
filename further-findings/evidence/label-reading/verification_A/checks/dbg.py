import json,zlib,collections
R='downloads/'
Y=json.load(open(R+'ymarkers_25mers.json'));K=25
txt=zlib.decompressobj(31).decompress(open(R+'osd340/t2.gz','rb').read()).decode().split('\n')
c=collections.Counter();ex=[]
for i in range(1,len(txt)-1,4):
    s=txt[i]
    g=[Y[s[j:j+K]] for j in range(len(s)-K+1) if s[j:j+K] in Y]
    if g:
        c[g[0]]+=1
        if len(ex)<3: ex.append(s)
print(c);print(ex)
