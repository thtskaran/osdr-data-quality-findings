# G3 (OSD-565) pre-registration, written before computing anything from the expression tables

Written 2026-12-19 after reading NASA's ISA, SampleTable and contrasts files, GEO GSE214377 sample records and
the paper (PMC9693084), before opening the normalized-count or DGE values.

## Sets, from the archive and the paper

- Time-course Q1 root samples (one KFT, the Q1 tube of the time course): GSM6604838, GSM6604839, GSM6604840
  (GEO titles "Quiescent 1, Roots, Replicate 1-3"; GEO links them to Q1R_Q2R, Q1R_Q3R, Q1R_Q6R, Q123R_Q6R,
  Q1_3R_Q6R result files).
- Reproducibility set (four further KFTs actuated at the same T-10 min time point): Q1A GSM6604865-67,
  Q1B GSM6604868-70, Q1C GSM6604871-73, Q1D GSM6604874-76 (GEO links them only to Q1x_Q1y and Q1P_Q1x result
  files).
- NASA's SampleTable puts all 15 in "Plant.Roots...Treatment.1...Not.Applicable".

## Membership check

Recompute Group.Mean_(Plant Roots & Treatment 1 & Not Applicable) and Group.Stdev_ from NASA's
GLDS-558_rna_seq_Normalized_Counts.csv under three hypotheses: all 15; the 3 time-course samples only; the 12
reproducibility samples only. The hypothesis that reproduces NASA's column (max absolute relative difference
< 1e-6 over all genes) is the membership. Control: the same recomputation for a group with no question over it
(Roots Treatment 2, three samples) must also reproduce NASA's column.

## Test: do the two sets differ more than splits within a set?

Data: NASA normalized counts, log2(x + 1), genes with mean >= 10 normalized counts across the 15 samples.
Units are the five tubes (Q1 time-course tube, Q1A, Q1B, Q1C, Q1D), three samples each.

Statistics, for each of the 10 tube pairs:
1. D = number of genes with |log2 fold change| >= 1 and Welch t-test p <= 0.01 (3 vs 3);
2. C = Euclidean distance between the two tube centroids over all filtered genes.

Between-set pairs: the 4 pairs involving the Q1 time-course tube. Within-set pairs: the 6 pairs among Q1A-D.

Decision rule: the sets "differ more than within-set splits" if all 4 between-set values of D (and of C) exceed
the largest of the 6 within-set values. Under the null that the five tubes are exchangeable, the probability
that one named tube's four pairs are the four largest is at most 1/5 (p = 0.2 is the smallest attainable p with
five tubes); I will therefore also report the effect size (between-set median / within-set median) and a
sample-level view (PCA of the 15 samples; whether the 3 time-course samples separate on a leading component).

If the decision rule is met, the time-course tube is an outlier among Q1 tubes and pooling changes NASA's
reference group materially; if not, the time-course tube is no more different than any KFT is from another and
pooling is a documentation matter rather than a contamination of the reference group.

## Consequence for NASA's comparisons

For Roots T1 vs T2, T3, T4 (time course), T5 (clinostat) and T6 (plate), compute with my own method (Welch
t-test on log2(x+1), |log2FC| >= 1 and p <= 0.01) the DEG count and log2FC using (a) the pooled 15-sample
reference and (b) the archive's reference (Q1 time-course tube for T2-T5; the paper's per-tube Q1A-D for T6,
summarised as the 12-sample set). Compare method with method only; report NASA's own counts (adjusted
p < 0.05) beside them without equating them. Also check that my pooled log2FC tracks NASA's Log2fc column
(correlation), as a check that I have reproduced NASA's grouping.
