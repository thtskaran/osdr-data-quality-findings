# V4-B. The authors' own tables show roots and leaves as different; the fault is NASA's

## Claim as given
The authors' own processed tables in the original deposit DO show roots and leaves as clearly different, so the
biology and the paper are sound, and the fault lies in NASA's processed table or in which read file was assigned
to which sample.

## What I would see if it were false
Either the authors' per-sample values would show the same organ confusion as NASA's (then the problem would be in
the samples or the authors' analysis), or NASA's columns would not correspond one-to-one to the authors' samples
(then NASA's processing would have mixed libraries).

## What NASA's record says today
NASA hosts the authors' two GEO supplementary tables unchanged as `GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx`
(24,475 B) and `GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx` (119,123 B), both 2022-03-01, live
2026-12-18. NASA's sample names/labels (ISA `s_OSD-217.txt`, assay file, SampleTable): GSM2516794-796 =
root GC, 797-799 = root FLT, 800-802 = leaf GC, 803-805 = leaf FLT.

## What the original deposit and paper say
- The authors' tables are DE gene lists (65 root genes, 608 leaf genes; FDR < 0.05, |logFC| >= 1) with the
  CPM of each gene in all 12 samples, columns named by the authors `X01_GC1.ROOT, X02_GC1.LEAF, X03_GC2.ROOT,
  X04_GC2.LEAF, X05_GC3.ROOT, X06_GC3.LEAF, X07_FT1.ROOT, X08_FT1.LEAF, X09_FT2.ROOT, X10_FT2.LEAF, X11_FT3.ROOT,
  X12_FT3.LEAF` (organ interleaved within each plate). They hold no genome-wide counts.
- GEO GSM records (fetched 2026-12-18; last update 15 May 2019) are internally inconsistent for six samples:
  GSM2516797-799 are titled "Spaceflight, Root Rep. 1-3" with source "grown on the ISS" but characteristics
  "material type: Leaves; organism part: Leaves"; GSM2516800-802 are titled "Ground Control, Leaf Rep. 1-3" with
  source "grown on the ground" but characteristics "material type: Roots; organism part: Whole roots". BioSample
  records (SAMN06468121, SAMN06468115 checked) repeat this. GSM2516794-796 (GC root) and 803-805 (FT leaf) are
  consistent in every field.
- Paper: 75 root DEGs and 743 leaf DEGs (FDR < 0.05, >= 2-fold; 800 in total); organs "widely different".

## Method (checks/c02, c03)
1. Read both author tables; organ markers present in them (LHCB1.2/CAB3 AT1G29910, LHCB2.2 AT2G05070).
2. Match each NASA count column to the authors' 12 sample columns over the 651 genes present in both, by Spearman
   correlation of log2(CPM+1) and by Pearson correlation of gene-centred log2 values, with an optimal one-to-one
   assignment (Hungarian algorithm). Replicate-level matching is possible because plate-to-plate differences are
   reproduced in both processings.

## Result
- The authors' columns separate the organs as labelled: CAB3 (AT1G29910) 69-236 CPM in all six `.ROOT` columns,
  4,437-12,981 CPM in all six `.LEAF` columns; LHCB2.2 12-51 vs 584-2,536.
- One-to-one matching (gene-centred Pearson r; every best match is unique and also the Spearman best match):

  | NASA column (GSM)            | authors' sample  | r     |
  |------------------------------|------------------|-------|
  | root_GC_Rep1 (GSM2516794)    | X01_GC1.ROOT     | 0.983 |
  | root_GC_Rep2 (GSM2516795)    | X03_GC2.ROOT     | 0.986 |
  | root_GC_Rep3 (GSM2516796)    | X05_GC3.ROOT     | 0.987 |
  | root_FLT_Rep1 (GSM2516797)   | **X02_GC1.LEAF** | 0.986 |
  | root_FLT_Rep2 (GSM2516798)   | **X04_GC2.LEAF** | 0.985 |
  | root_FLT_Rep3 (GSM2516799)   | **X06_GC3.LEAF** | 0.985 |
  | leaf_GC_Rep1 (GSM2516800)    | **X07_FT1.ROOT** | 0.986 |
  | leaf_GC_Rep2 (GSM2516801)    | **X09_FT2.ROOT** | 0.984 |
  | leaf_GC_Rep3 (GSM2516802)    | **X11_FT3.ROOT** | 0.984 |
  | leaf_FLT_Rep1 (GSM2516803)   | X08_FT1.LEAF     | 0.985 |
  | leaf_FLT_Rep2 (GSM2516804)   | X10_FT2.LEAF     | 0.988 |
  | leaf_FLT_Rep3 (GSM2516805)   | X12_FT3.LEAF     | 0.986 |

  Next-best matches are 0.913-0.971 (always a sample of the same authors' group, other replicate) and
  negative (-0.71 to -0.91) for every sample of the other organ (c03 output, gene-centred Pearson table).
- So NASA's 12 columns are 12 distinct libraries, each the counterpart of exactly one of the authors' samples;
  nothing is merged, duplicated or shuffled. The six columns of GSM2516797-802 carry the wrong labels: what NASA
  calls "root, Space Flight" is the authors' ground-control leaf, and what NASA calls "leaf, Ground Control" is the
  authors' spaceflight root. GEO's "material type" field agrees with the data for all 12; the GEO title and
  source name are wrong for these 6.
- Using these identities, the corresponding contrasts already present in NASA's DE table reproduce the authors'
  results (V4-C): r = 0.993 (root) and 0.995 (leaf) between the authors' logFC and NASA's log2FC.

## Innocent explanations considered
- The authors' columns themselves mislabelled: their organ labels agree with marker genes (above); their FT/GC
  labels for the two blocks that every source agrees on (GSM2516794-796 GC root, 803-805 FT leaf) agree with the
  GEO titles. With 3 replicates per group (paper), the remaining root block must be FT and the remaining leaf
  block GC: the authors' labels are the only balanced assignment.
- Matching artefact from using DE genes only: the match is at replicate level with large margins; group-level
  identity is in any case also shown by the genome-wide organ markers (V4-A) and by the reads (V4-D).

## Verdict
CONFIRMED IN PART. Confirmed: the authors' tables show roots and leaves as clearly different, and the paper and
biology are sound. Not confirmed: the fault is not in NASA's processing (its columns are correct, distinct
libraries) nor in the assignment of read files to GEO samples (V4-D). The fault is in the labels of six GEO
samples (GSM2516797-799, GSM2516800-802), which NASA copied into its sample names and factor values.

## Who appears to be wrong
The original deposit (GEO sample titles and source descriptions written by the depositing laboratory), copied by
NASA's metadata record and therefore NASA's DE grouping.

## Correction to request
See V4-D.

## Five-minute check
Open `GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx` (NASA hosts it); find the row GeneID AT1G29910
(LHCB1.2): the authors' six `.LEAF` columns read 4,437-12,981 CPM and the six `.ROOT` columns 69-235. Compare with
NASA's `GLDS-217_rna_seq_Normalized_Counts.csv` row AT1G29910, where the "root_FLT" columns are leaf-high and the
"leaf_GC" columns root-low. Then open the GEO page of
GSM2516797: the title says "Spaceflight, Root Rep. 1" but the characteristics say "material type: Leaves".

## Confidence
High.

## Scripts and outputs
checks/c02_author_tables.py/.out; checks/c03_map_to_authors.py/.out; external/verification/v4_plant_root_leaf/geo/GSM*.txt, SAMN*.xml
