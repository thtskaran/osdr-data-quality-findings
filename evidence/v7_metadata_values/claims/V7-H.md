# V7-H  OSD-188 (4 contrasts) and OSD-588 (14 contrasts): more than 80% of genes significant between control groups

## Claim as given
More than 80% of genes are flagged significant in comparisons between control groups in OSD-188 (4 contrasts) and OSD-588 (14 contrasts); said to be probably a real design difference, not an error.

## What I would see if it were false
Other contrasts in the same tables with similar rates; or recomputation from the expression table disagreeing with the fold changes (a processing fault); or the groups not being controls.

## What NASA's record says today
From sign_check.csv (all 21,736 contrast columns in 421 DE tables; adjusted p < 0.05 counted over all genes with a p value):
- Only 18 contrast columns in the whole repository exceed 80% significant: exactly the claimed 4 + 14.
- OSD-188 (`GLDS-188_array_differential_expression_GLmicroarray.csv`, microarray; Jurkat T cells, TEXUS sounding rocket): "(1G In-flight Control in Reference Centrifuge) v (Cell Culture Control)" 85.6% (n 9 vs 7) and "(Cell Culture Control) v (Hardware 1G Ground Control)" 83.3% (n 7 vs 7), each present in both directions = 4 columns. The other contrasts: Cell Culture Control vs In-flight Baseline 65.6%, vs uG In-flight 70.1%; Hardware 1G Ground Control vs 1G In-flight 6.3%; In-flight Baseline vs uG In-flight 0%.
- OSD-588: the 14 columns are all in the legacy table `GLDS-583_rna-seq_differential_expression.csv` (7 distinct contrasts x 2 directions, 80.2-82.8%), with old-style group names: (G0_Lb_infected_G1) v (G0-hop-tum / G0-yw / S0-hop-tum / S0-yw), (G0_Lh_infected_G1) v (G0-yw), (G0_Lh_infected_S1) v (G0-yw), (G0-yw) v (Uninfected_G1_yw). In the current tables (`..._GLbulkRNAseq.csv`, with full group names such as "Ground Control & y w hopTum-l msn-Gal4; UAS-mCD8-GFP & Larva & Infected with Ground Lb17") the maximum is 77.8% (adult vs larva contrasts), none above 80%.
These percentages are properties of the table as recorded; for 588 the tables are three versions (legacy, GLbulkRNAseq, rRNArm).

## What the original deposit and paper say
- OSD-188 belongs to the TEXUS-51 campaign (sister of OSD-297, same group). The paper (Thiel et al. 2018, PMC6164947, full text read) defines the groups: "7 x 1-g ground cell culture controls (CC), 7 x 1-g hardware controls (H/W 1g GC), 9 x 1-g in-flight controls (1g IF)", and says the authors excluded "gene expression effects induced by the hardware by eliminating transcript clusters significantly changed in the comparisons H/W 1g GC versus Cell Culture Control (CC) and 1g IF versus H/W 1g GC" and describes a response "to changes of the cell culture environment". So a very large CC-vs-hardware difference is expected by the authors' own design: CC cells stay in the incubator, the others are in flight hardware.
- OSD-588 (Drosophila parasitoids, iScience 2023, 10.1016/j.isci.2023.108759 per catalogue): the groups of the legacy names combine life stage (adult "G0-yw", "G0-hop-tum", "S0-...") with larval infection groups ("G0_Lb_infected_G1" = larvae infected with Lb wasps), and uninfected larvae ("Uninfected_G1_yw") vs adults.

## Method
checks/i1_sign_check.py computed frac_sig_padj05 for every contrast column; i6_over80.py lists contrasts above 50%/80%. For each of the 18 columns: recomputed group means from the normalised table (see V7-I): sign agreement and Pearson r with the table's Log2fc were 1.0 (OSD-188: r = 1.0000, 0 sign disagreement; OSD-588: r 0.9999-1.0000). So the fold changes and p values are consistent with the expression data.

## Result
- These 18 contrast columns are internally correct (log fold changes match recomputed differences); the high percentage arises from the comparison, not from a computational fault.
- "between control groups" is only partly right: OSD-188: yes, CC vs hardware control and in-flight 1 g control are all 1 g controls differing in handling/hardware (and probably hybridisation batch; cannot be told from public data). OSD-588: 6 of the 7 distinct legacy contrasts compare infected larvae with uninfected adults (different life stage and treatment), the 7th compares uninfected adult with uninfected larva (both ground controls but different life stages). None is a like-for-like control comparison, so a large effect is expected.
- No other contrast among 21,736 exceeds 80%; 1186 exceed 50% (spread over 27 studies, e.g. OSD-27, 34, 427, 565, 321, 145, 937; I did not classify their group types).

## Innocent explanations considered
Different life stages (adult vs larva) and hardware/handling effects, as stated above; batch effect confounded with group (cannot test); large n of genes with small n of samples (n = 4 per group in OSD-588, 7-9 in OSD-188): with strong systematic differences, DESeq2/limma flag most genes. Not an error of the p-value computation.

## Verdict
CONFIRMED as an observation (18 columns > 80%), NOT an error: probably a real design difference; "control vs control" description is accurate only for OSD-188. A caution flag would help users.

## Who appears to be wrong
Nobody. Possibly a documentation gap: users comparing "ground control vs flight" columns may pick these contrasts by mistake.

## Correction to request
None to values. Optional: add a QC note to OSD-188/588 contrast tables ("Cell Culture Control vs hardware controls: large systematic difference; do not use as a spaceflight contrast") and retire the legacy OSD-588 table `GLDS-583_rna-seq_differential_expression.csv` that duplicates newer versions with opaque group names.

## Five-minute check
Open the OSD-188 DE file, count rows with `Adj.p.value_(Cell Culture Control)v(Hardware 1G Ground Control)` < 0.05 (83% of rows); compare with the column `...(Hardware 1G Ground Control)v(1G In-flight Control in Reference Centrifuge)` (6%).

## Confidence
High that counts are as stated; medium on the cause for OSD-188 (batch vs handling cannot be separated).

## Scripts and outputs
checks/i1_sign_check.py, i6_over80.py/.out, sign_check.csv (column frac_sig_padj05, status OVER80PCT_SIGNIFICANT).
