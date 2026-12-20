# Pre-registered (written before running): OSD-871 microglia marker test
# Markers (fixed before looking): AIF1 CX3CR1 P2RY12 TMEM119 C1QA C1QB CD68 TYROBP PTPRC ITGAM CSF1R TREM2
# Score per sample = mean over markers of the gene-wise centred log2(normalised count + 1) from NASA's GLbulkRNAseq normalised counts.
# Reference rows = the 10 samples whose NASA read count equals the archive count of their own GSM (own-run samples).
# Threshold = midpoint of the with-microglia and without-microglia reference means.
# Test rows = the 6 samples whose run belongs to a sample of the other microglia condition (919,920,930,931,932,933).
# Claim predicts that each test row scores on the side of the OTHER condition than its NASA label.
import csv, math, statistics as st
D='data/OSD-871/'
M=['AIF1','CX3CR1','P2RY12','TMEM119','C1QA','C1QB','CD68','TYROBP','PTPRC','ITGAM','CSF1R','TREM2']
sym={}
with open(D+'GLDS-720_rna_seq_differential_expression_GLbulkRNAseq.csv',newline='') as f:
    r=csv.reader(f); h=next(r); iE=h.index('ENSEMBL'); iS=h.index('SYMBOL')
    for row in r:
        if row[iS] in M: sym[row[iE]]=row[iS]
print('markers found',sorted(set(sym.values())),len(sym))
expr={}
with open(D+'GLDS-720_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',newline='') as f:
    r=csv.reader(f); h=next(r); samples=h[1:]
    for row in r:
        if row[0] in sym: expr[row[0]]=[math.log2(float(x)+1) for x in row[1:]]
cond={}
with open(D+'GLDS-720_rna_seq_SampleTable_GLbulkRNAseq.csv',newline='') as f:
    r=csv.reader(f); next(r)
    for row in r: cond[row[0]]='with' if row[1].endswith('.with.microglia') else 'without'
cent={g:[v-st.mean(vals) for v in vals] for g,vals in expr.items()}
score=[st.mean(cent[g][i] for g in cent) for i in range(len(samples))]
sc=dict(zip(samples,score))
test=['GSM8115919','GSM8115920','GSM8115930','GSM8115931','GSM8115932','GSM8115933']
other=['GSM8115914','GSM8115915','GSM8115918','GSM8115921','GSM8115922','GSM8115924','GSM8115925']  # also not own-run: excluded from reference
ref=[s for s in samples if s not in test+other]
w=[sc[s] for s in ref if cond[s]=='with']; wo=[sc[s] for s in ref if cond[s]=='without']
print('reference with n=%d mean %.3f range %.3f..%.3f'%(len(w),st.mean(w),min(w),max(w)))
print('reference without n=%d mean %.3f range %.3f..%.3f'%(len(wo),st.mean(wo),min(wo),max(wo)))
thr=(st.mean(w)+st.mean(wo))/2; print('threshold %.3f'%thr)
for s in samples:
    tag='TEST' if s in test else ('same-group swap' if s in other else 'ref')
    call='with' if sc[s]>thr else 'without'
    print(s,cond[s],'score %.3f'%sc[s],'call',call,tag,'' if call==cond[s] else 'CALL DIFFERS FROM NASA LABEL')
