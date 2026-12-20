# Test, fixed before running. Data: NASA VST counts (rows = genes, columns = samples) of OSD-289.
# Marker set A (cell-cycle/proliferation, named a priori from general biology, not from this data): Ccna2 Ccnb1 Ccnb2 Ccne2 Mki67 Top2a Cdk1 Cenpf Pcna Mcm2 Mcm5 E2f1 Aurkb Plk1 Birc5 Cdc20 Ube2c
# Marker set B: all genes whose symbol matches ^Hist[0-9]h (replication-dependent histones).
# Score per sample = mean over set genes of (VST - mean VST of the gene over the 9 MHU-1 + 9 MHU-2 samples within the same mission).
# Step 1 (negative/positive control): MHU-1, where NASA labels and DDBJ titles agree (MG=uG, AG=1G, GC): the paper predicts MG < AG < GC.
# Step 2: MHU-2 six flight samples: report each score and which triple (NASA "uG" 3 or NASA "1G" 3) is lower.
# Step 3: exhaustive 20 partitions of the 6 into 3+3, rank of NASA's partition by mean difference. n=3 so best possible one-sided p = 1/20.
import csv,re,itertools,statistics as st
f='data/OSD-289/GLDS-289_rna_seq_VST_Counts_GLbulkRNAseq.csv'
rows=list(csv.reader(open(f)));h=rows[0]
print(h[:3],len(h))
de=list(csv.reader(open('data/OSD-289/GLDS-289_rna_seq_differential_expression_GLbulkRNAseq.csv')))
dh=de[0];e_=dh.index('ENSEMBL');y_=dh.index('SYMBOL')
SYM={r[e_]:r[y_] for r in de[1:]}
sym=None  # fix after first run: VST file has Ensembl IDs in column 0; symbols taken from NASA's DE table (not a changed marker)
samp=[i for i,c in enumerate(h) if 'MHU' in c]
A=set("Ccna2 Ccnb1 Ccnb2 Ccne2 Mki67 Top2a Cdk1 Cenpf Pcna Mcm2 Mcm5 E2f1 Aurkb Plk1 Birc5 Cdc20 Ube2c".split())
def sc(setfn,mission,cols):
    vals={c:[] for c in cols}
    for r in rows[1:]:
        s=SYM.get(r[0],'')
        if setfn(s):
            mc=[float(r[i]) for i in samp if ('MHU%d'%mission) in h[i]]
            m=sum(mc)/len(mc)
            for c in cols: vals[c].append(float(r[c])-m)
    return {h[c]:(sum(v)/len(v),len(v)) for c,v in vals.items()}
for name,fn in (('A cellcycle',lambda s:s in A),('B histone',lambda s:re.match(r'^Hist\d+h',s) is not None)):
    for mission in (1,2):
        cols=[i for i in samp if 'MHU%d'%mission in h[i]]
        S=sc(fn,mission,cols)
        print('==',name,'MHU-%d'%mission)
        for k,(v,n) in S.items(): print('  %-45s %+.3f (n genes %d)'%(k,v,n))
        if mission==2:
            fl={k:v for k,(v,n) in S.items() if 'FLT' in k}
            ug=[v for k,v in fl.items() if 'uG' in k]; g1=[v for k,v in fl.items() if '1G' in k]
            print('  NASA uG mean %.3f ; NASA 1G mean %.3f ; lower = %s'%(st.mean(ug),st.mean(g1),'NASA uG' if st.mean(ug)<st.mean(g1) else 'NASA 1G'))
            ks=list(fl); vals=[fl[k] for k in ks]
            diffs=[]
            for tri in itertools.combinations(range(6),3):
                rest=[i for i in range(6) if i not in tri]
                diffs.append((st.mean([vals[i] for i in tri])-st.mean([vals[i] for i in rest]),tri))
            nas=tuple(i for i,k in enumerate(ks) if 'uG' in k)
            d_n=st.mean([vals[i] for i in nas])-st.mean([vals[i] for i in range(6) if i not in nas])
            print('  NASA-uG minus NASA-1G = %.3f ; rank among 20 partitions (1 = NASA-uG triple most negative): %d'%(d_n,1+sum(1 for d,t in diffs if d<d_n-1e-12)))
