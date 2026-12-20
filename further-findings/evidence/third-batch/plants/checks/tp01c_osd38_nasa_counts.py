"""TP01 extra: gene counts in every contrast of NASA's OSD-38 DE table (current generation)."""
import pandas as pd

D = "data/OSD-38/"
c = pd.read_csv(D + "GLDS-38_rna_seq_contrasts_GLbulkRNAseq.csv", index_col=0)
de = pd.read_csv(D + "GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv", index_col=0)
for k in c.columns:
    pa, lf = de["Adj.p.value_" + k], de["Log2fc_" + k]
    print("%-70s Adj.p<0.05: %5d ; and |log2FC|>=1: %5d" % (k, int((pa < 0.05).sum()), int(((pa < 0.05) & (lf.abs() >= 1)).sum())))
