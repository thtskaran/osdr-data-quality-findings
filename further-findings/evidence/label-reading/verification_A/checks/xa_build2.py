# X-linked (chrX) and autosomal (chr2) CDS 25-mer sets from Ensembl BioMart (archive release as served 19 Dec 2026): longest transcript per gene,
# genes with CDS >= 900 nt, 400 random genes per class (seed 1); k-mers found in both classes removed.
import random,json
R='downloads/'
def read(fn):
    d={};g=None
    for l in open(fn):
        l=l.strip()
        if l.startswith('>'): g=l[1:]; d.setdefault(g,[]); d[g].append('')
        elif g and l and 'Sequence unavailable' not in l: d[g][-1]+=l
    return {k:max(v,key=len) for k,v in d.items() if v}
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
random.seed(1); K=25; sets={}
for cls,fn in (('X','biomart_chrX.fa'),('A','biomart_chr2.fa')):
    d=read(R+fn); ids=[g for g,s in d.items() if len(s)>=900 and set(s)<=set('ACGT')]; random.shuffle(ids); ids=ids[:400]
    S={}
    for g in ids:
        s=d[g]
        for t in (s,rc(s)):
            for j in range(len(t)-K+1): S.setdefault(t[j:j+K],g)
    print(cls,'genes',len(ids),'kmers',len(S)); sets[cls]=S
com=set(sets['X'])&set(sets['A'])
for c in com: sets['X'].pop(c,None); sets['A'].pop(c,None)
print('shared removed',len(com),'X',len(sets['X']),'A',len(sets['A']))
json.dump({'X':list(sets['X']),'A':list(sets['A'])},open(R+'xa_kmers.json','w'))
