import csv,glob,re,os,json,collections
def tables(s):
    out={}
    for f in glob.glob(f'data/OSD-{s}/*ISA*/[sa]_*.txt'):
        r=list(csv.reader(open(f,encoding='utf-8',errors='replace'),delimiter='\t')); out[os.path.basename(f)]=r
    return out
def ids(s):
    tok=collections.defaultdict(set)
    for fn,r in tables(s).items():
        for row in r[1:]:
            for c in row:
                for m in re.findall(r'(GSM\d+|SAMN\d+|SRR\d+|SRX\d+|ERR\d+|ERX\d+|ERS\d+|SAMEA\d+|E-[A-Z]+-\d+)',c): tok[m[:3]].add(m)
    return tok
def inv(s):
    f=glob.glob(f'data/OSD-{s}/*ISA*/i_*.txt')[0]
    t=open(f,encoding='utf-8',errors='replace').read()
    return {k:re.findall(k+r'\t(.*)',t)[:1] for k in ['Study Title','Study Public Release Date','Comment\[Data Source Accession\]','Study Publication Title','Study PubMed ID','Study Description']}
pairs=[(193,218),(218,281),(55,128),(56,129),(147,205),(14,15),(313,314),(218,219)]
for a,b in pairs:
    print('=====',a,b)
    for s in (a,b):
        try:
            iv=inv(s); print(s,{k:(v[0][:70] if v else None) for k,v in iv.items() if k!='Study Description'})
        except Exception as e: print(s,'no ISA i_ file',e)
    A,B=ids(a),ids(b)
    for k in set(A)|set(B):
        print('  id type',k,': n in',a,len(A[k]),'n in',b,len(B[k]),'shared',len(A[k]&B[k]), sorted(A[k]&B[k])[:4])
