"""NEW-1 (OSD-476) effect check: Apollo 11 vs JSC-1A reps 1-4 (the authors' controls), with all four Apollo 11
samples and with each one left out in turn (n = 3; leaving out GSM5691024 is the authors' set, leaving out each
other sample is the power control). Method as in de_lib.py; model = 3 sites + JSC reps 1-4 minus the dropped sample.
Usage: new_a11_deseq.py <GSM to drop>"""
import sys
import os
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import de_lib as L
drop = sys.argv[1]
D = 'data/OSD-476/'
st = pd.read_csv(D + 'GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
counts = L.read_counts(D + 'GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))
site = {'Apollo.11.regolith': 'A11', 'Apollo.12.regolith': 'A12', 'Apollo.17.regolith': 'A17'}
cond = {s: site[c] for s, c in st.condition.items() if c in site and s != drop}
cond.update({s: 'J14' for s in ['GSM5691011', 'GSM5691015', 'GSM5691019', 'GSM5691023']})
t0 = time.time()
r = L.deseq_multi(counts, cond, [('A11', 'J14')])
print(f'A11 (without {drop}, n=3) vs JSC reps 1-4: {r[("A11", "J14")]}  ({time.time()-t0:.0f} s)', flush=True)
