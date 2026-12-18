"""OSD-719: do the columns of NASA's count tables follow the same sample order as NASA's QC table? Compare column sums with QC read numbers,
and (independent) the fraction of counts in mitochondrial-encoded/rRNA-like or globin genes vs QC rRNA%."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np
R = "<project>/data/OSD-719/"
qc = pd.read_csv(R + "GLDS-641_rna_seq_qc_metrics_GLbulkRNAseq.csv").set_index("sample")
qc.index = qc.index.astype(str)
star = pd.read_csv(R + "GLDS-641_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)
rsem = pd.read_csv(R + "GLDS-641_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)
star.columns = star.columns.astype(str); rsem.columns = rsem.columns.astype(str)
t = pd.DataFrame({"STAR_colsum": star.sum(), "RSEM_colsum": rsem.sum()})
for c in ["num_uniquely_aligned", "num_assigned", "total_reads", "total_count", "rrna_contamination", "gene_detected_gt10", "raw_total_sequences_f", "uniquely_mapped_percent"]:
    t["QC_" + c] = qc[c].reindex(t.index)
pd.set_option("display.width", 250)
print(t.round(1).to_string())
print("\nrank correlation STAR column sum vs QC num_uniquely_aligned:", round(t.STAR_colsum.rank().corr(t.QC_num_uniquely_aligned.rank()), 3))
print("rank correlation RSEM column sum vs QC num_assigned:", round(t.RSEM_colsum.rank().corr(t.QC_num_assigned.rank()), 3))
# genes detected >10 per column vs QC
g = (star > 10).sum(); print("genes >10 counts per STAR column vs QC gene_detected_gt10 (corr):", round(g.corr(t.QC_gene_detected_gt10), 3))
print(pd.DataFrame({"genes>10": g, "QC": t.QC_gene_detected_gt10}).T.to_string())
