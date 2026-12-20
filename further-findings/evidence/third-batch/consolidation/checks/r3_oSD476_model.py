# Reconciliation 3: OSD-476 gene counts. Same DESeq2 port (pydeseq2), same RSEM counts, two model layouts:
#  two-group = only the 8 or 12 samples of the contrast in the model (first verifier);
#  joint     = all 16 or 20 samples with one group per condition (second checker; NASA fits one joint model).
# Joint numbers are re-read from the second check's saved output, two-group numbers re-run here.
import sys, time
sys.path.insert(0,'third-batch/x7/checks')
import pandas as pd, de_lib as L
D='data/OSD-476/'
st=pd.read_csv(D+'GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
counts=L.read_counts(D+'GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',list(st.index))
site={'Apollo.11.regolith':'A11','Apollo.12.regolith':'A12','Apollo.17.regolith':'A17'}
J14=['GSM5691011','GSM5691015','GSM5691019','GSM5691023']; J58=['GSM5691027','GSM5691028','GSM5691029','GSM5691030']
out=[]
for k in ('A11','A12','A17'):
    S=[s for s,c in st.condition.items() if site.get(c)==k]
    for lab,ctrl in (('JSC all 8 (NASA grouping)',J14+J58),('JSC reps 1-4 only',J14)):
        t=time.time()
        cond={**{s:k for s in S},**{s:'JSC' for s in ctrl}}
        n=L.deseq_count(counts,cond,k,'JSC')
        out.append(f'two-group, {k} v {lab}: {n} genes padj<0.05 ({len(S)+len(ctrl)} samples in model, {time.time()-t:.0f} s)')
        print(out[-1],flush=True)
open('third-batch/consolidation/checks/r3_oSD476_model.out','w').write('\n'.join(out))
