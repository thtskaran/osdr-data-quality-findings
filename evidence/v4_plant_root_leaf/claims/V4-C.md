# V4-C. NASA's flight-versus-ground table flags ~15,000 genes per organ; the paper reports tens to hundreds

## Claim as given
As a consequence, NASA's differential-expression table for flight versus ground in this study flags an implausible
number of genes (around 15,000 in each organ) where the paper reports far fewer (tens to hundreds).

## What I would see if it were false
Adjusted p < 0.05 counts in the two flight-vs-ground contrasts of the order of the paper's 75 (root) and 743
(leaf) genes, and agreement in sign and size with the authors' fold changes.

## What NASA's record says today
`GLDS-217_rna_seq_differential_expression.csv` (35,323,188 B, created/updated 2022-03-01, unchanged live
2026-12-18): 23,251 genes, 12 pairwise contrasts (each of 6 pairs in both directions) with Log2fc, Stat,
P.value, Adj.p.value, plus Group.Mean/Stdev for 4 groups. Group means equal the means of the sample-table
columns for each group (checked, all 4 groups) and the sample columns equal the normalised counts + 1. So the DE
table is internally consistent with NASA's sample table: the error is in the labels it inherits.

## What the original deposit and paper say
Paper (PMC6416986, Results and Fig. 6a): 800 DEGs at FDR < 0.05 and >= 2-fold: 75 in roots, 743 in leaves, 18 in
both; edgeR GLM, CPM > 5 in >= 3 libraries. GEO supplementary tables: 65 root DEGs (42 up, 23 down) and 608 leaf
DEGs (446 up, 162 down), all Qval < 0.05 and |logFC| >= 1 (an earlier or differently filtered list).

## Method (checks/c05_nasa_de_table.py)
Count genes with Adj.p.value < 0.05, and with Adj.p.value < 0.05 and |Log2fc| >= 1, per contrast. Compare the
authors' logFC with NASA's log2FC (Pearson r, sign agreement) both for NASA's labelled flight contrasts and for the
contrasts that compare the corrected groups (from V4-B).

## Result (checks/c05_nasa_de_table.out)
| NASA contrast (as labelled)                            | what it really compares        | padj<0.05 | +abs(LFC)>=1 |
|--------------------------------------------------------|--------------------------------|-----------|--------------|
| (root Space Flight) v (root Ground Control)            | GC leaf v GC root              | 15,324    | 9,206        |
| (leaf Space Flight) v (leaf Ground Control)            | FT leaf v FT root              | 15,193    | 9,069        |
| (leaf Ground Control) v (root Ground Control)          | FT root v GC root (true root flight effect) | 140 | 58   |
| (leaf Space Flight) v (root Space Flight)              | FT leaf v GC leaf (true leaf flight effect) | 3,487 | 1,029 |
| (leaf GC) v (root FLT); (leaf FLT) v (root GC)         | root v leaf                    | 15,378; 15,428 | 9,169; 9,151 |

(23,240 genes tested in the 15,000-gene contrasts.) Marker log2FC in NASA's labelled "flight" contrasts: RBCS
+6.7 to +10.8, LHCB1 +6.2 to +10.4, EXPA7/EXPA18/PRP3/LRX1/CASP1 -7.0 to -9.8: i.e. organ differences.

Agreement with the authors:
- authors' root FT-vs-GC logFC vs NASA's labelled root flight contrast: r = 0.505, sign agreement 77.8 %;
  vs NASA's "(leaf GC) v (root GC)" contrast (= true root flight effect): r = 0.993, sign agreement 100 % (63 genes).
- authors' leaf FT-vs-GC logFC vs NASA's labelled leaf flight contrast: r = 0.107, sign 59.3 %;
  vs NASA's "(leaf FLT) v (root FLT)" contrast (= true leaf flight effect): r = 0.995, sign 99.7 % (602 genes);
  574 of the authors' 602 leaf DEGs are padj < 0.05 there; 37 of 63 root DEGs.

## Innocent explanations considered
- Pipeline difference (DESeq2 Wald on RSEM counts vs edgeR GLM): explains why NASA's correct contrasts give 140
  and 3,487 (1,029 with >= 2-fold) where the paper gives 75 and 743 (DESeq2 without fold-change filter, different
  low-count filter); it cannot explain 15,000. Under the corrected identities the two pipelines agree (r > 0.99).
- A real massive flight effect: excluded by the authors' own data and by the organ-marker pattern of the
  "flight" fold changes.

## Verdict
CONFIRMED. The two flight-versus-ground contrasts flag 15,324 (root) and 15,193 (leaf) genes at padj < 0.05
against 75 and 743 in the paper. Cause established (V4-B, V4-D): these contrasts compare leaves with roots because
six samples carry swapped labels. The genuine flight effects are present in NASA's table under the wrong contrast
names "(leaf & Ground Control)v(root & Ground Control)" (roots) and "(leaf & Space Flight)v(root & Space Flight)"
(leaves).

## Who appears to be wrong
The GEO sample annotation (titles/source) for GSM2516797-802, copied by NASA; NASA's DE output inherits it.

## Correction to request
Regenerate `GLDS-217_rna_seq_differential_expression.csv`, `GLDS-217_rna_seq_SampleTable.csv`,
`GLDS-217_rna_seq_contrasts.csv` and the counts tables' column names after relabelling (V4-D). Until then a notice
on the study page that the flight-vs-ground contrasts are root-vs-leaf comparisons.

## Five-minute check
Open `GLDS-217_rna_seq_differential_expression.csv` in a spreadsheet; filter
`Adj.p.value_(root & Space Flight)v(root & Ground Control)` < 0.05: 15,324 rows. Look up row AT1G67090 (RBCS1A):
Log2fc in that column is +7.35, a 160-fold "flight" increase of Rubisco in roots.

## Confidence
High.

## Scripts and outputs
checks/c05_nasa_de_table.py/.out; external/verification/v4_plant_root_leaf/paper/PMC6416986.txt (sentences.txt lines 138-141)
