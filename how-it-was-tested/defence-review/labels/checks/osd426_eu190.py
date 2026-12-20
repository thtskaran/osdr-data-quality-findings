# Is EU190 distinguishable from the other 17 libraries in NASA's OWN count table (no reads needed)?
# Fixed beforehand: (1) total counts and detected genes (count>=1) per sample; (2) Spearman correlation of log2(count+1) of each sample with the
# mean of the other 17; (3) expression of mouse C2C12 myoblast markers (Myod1 Myog Myf5 Acta1 Actn2 Ckm Myh3 Des Tnnt2 Pax7) in each sample.
# Error rate of the rule "outlier if correlation with others < mean-3SD of the other 17 samples' leave-one-out correlations": reported by LOO.
import csv,math,statistics as st
f='data/OSD-426/GLDS-426_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv'
rows=list(csv.reader(open(f))); h=rows[0]
print(h[:3],len(rows)-1)
S=h[2:] if h[1]=='' else h[1:]
cols=list(range(len(h)-len(S),len(h)))
sym=None
data={s:[] for s in S}
genes=[]
for r in rows[1:]:
    genes.append(r[0])
    for s,i in zip(S,cols): data[s].append(float(r[i]))
for s in S: print(s,'total %d detected %d'%(sum(data[s]),sum(1 for v in data[s] if v>=1)))
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); rk=[0]*len(v); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
        for k in range(i,j+1): rk[o[k]]=(i+j)/2
        i=j+1
    return rk
def pear(a,b):
    ma=sum(a)/len(a); mb=sum(b)/len(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
L={s:[math.log2(v+1) for v in data[s]] for s in S}
keep=[i for i in range(len(genes)) if sum(data[s][i] for s in S)>=50]
cor={}
for s in S:
    others=[t for t in S if t!=s]
    m=[sum(L[t][i] for t in others)/len(others) for i in keep]
    cor[s]=pear(rank([L[s][i] for i in keep]),rank(m))
for s in S: print('%s rho_vs_mean_of_others %.3f'%(s,cor[s]))
for s in S:
    rest=[cor[t] for t in S if t!=s]
    z=(cor[s]-st.mean(rest))/st.pstdev(rest)
    print('%s z vs other 17: %.2f'%(s,z))
# note: Ensembl IDs in column 0; marker genes need symbol map from the DE table
import csv as c2
de=list(c2.reader(open('data/OSD-426/GLDS-426_rna_seq_differential_expression_GLbulkRNAseq.csv')))
dh=de[0]; es=dh.index('ENSEMBL'); sy=dh.index('SYMBOL')
mk=set("Myod1 Myog Myf5 Acta1 Actn2 Ckm Myh3 Des Tnnt2 Pax7".split())
ids={r[es]:r[sy] for r in de[1:] if r[sy] in mk}
tot={s:sum(data[s]) for s in S}
for gid,sym_ in ids.items():
    if gid in genes:
        i=genes.index(gid)
        print(sym_,' '.join('%s:%.1f'%(s,1e6*data[s][i]/tot[s]) for s in S))
