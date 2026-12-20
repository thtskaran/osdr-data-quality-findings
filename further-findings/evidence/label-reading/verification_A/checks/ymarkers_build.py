# Build Y-specific 25-mers from CDS of Y-linked genes, minus any 25-mer found in X-linked homolog CDS.
import urllib.request,json,time
ROOT='downloads/'
H={'User-Agent':'research-client/1.0','Accept':'application/json'}
def get(u):
    time.sleep(0.4)
    return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H)).read())
Y={'Sry':'ENSMUSG00000069036','Ddx3y':'ENSMUSG00000069045','Uty':'ENSMUSG00000068457','Kdm5d':'ENSMUSG00000056673','Eif2s3y':'ENSMUSG00000069049','Zfy1':'ENSMUSG00000053211','Zfy2':'ENSMUSG00000000103'}
X={'Ddx3x':'ENSMUSG00000000787'}
for g in ['Kdm6a','Kdm5c','Eif2s3x','Zfx']:
    X[g]=get(f'https://rest.ensembl.org/lookup/symbol/mus_musculus/{g}')['id']
def cds(i):
    d=get(f'https://rest.ensembl.org/sequence/id/{i}?type=cds;multiple_sequences=1')
    return [x['seq'] for x in d]
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
def kmers(seqs,k=25):
    S=set()
    for s in seqs:
        for t in (s,rc(s)):
            for i in range(len(t)-k+1): S.add(t[i:i+k])
    return S
ysets={g:kmers(cds(i)) for g,i in Y.items()}
xs=set()
for g,i in X.items(): xs|=kmers(cds(i))
allY={}
for g,S in ysets.items():
    for k in S-xs: allY[k]=g
print({g:len(S) for g,S in ysets.items()}, 'after removing X-shared:', len(allY))
json.dump(allY,open(ROOT+'ymarkers_25mers.json','w'))
