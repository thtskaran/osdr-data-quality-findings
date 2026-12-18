# X2-A  OSD-248 (lung): F3 liver, G6 lymphoid+fat, G9 muscle

## Claim as given
In OSD-248 (labelled lung): `LNG_FLT_ISS-T_Rep3_F3` carries a large liver component; `GC_ISS-T_Rep6_G6` is mostly lymphoid tissue and fat with little lung; `GC_ISS-T_Rep9_G9` carries skeletal muscle. (Full sample names carry the prefix `Mmus_C57-6T_`.)

## What I would see if it were false
Lung-defining transcripts (Sftpc, Sftpb, Sftpa1, Ager, Napsa) at the study median, and liver (Alb, Apoa1, Ttr, Fgb), B-cell/fat (Ighm, Igkc, Adipoq, Plin1) and skeletal muscle (Acta1, Ckm, Myh1, Mylpf) genes at the near-zero level (median 0.5-26 CPM) seen in the other 57 samples.

## What NASA's record says today
Live OSDR file list checked 2026-12-18 13:26 UTC (`https://osdr.nasa.gov/osdr/data/osd/files/248`): `GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` 10,945,033 bytes, `date_updated` 2026-07-23, identical in size to my local copy (`checks/p0_live_check.out`). All three samples are in the count table and in NASA's DE table; none is flagged. Material type "Left Lung" for all 58 samples (ISA `s_OSD-248.txt`).

## What the original deposit and paper say
Not examined in the raw reads (the decision is made by the processed counts, which are NASA's own product from the deposited FASTQ). Study protocol (ISA `i_Investigation.txt`): lungs dissected from thawed frozen carcasses (ISS-T groups) and stored in LN2.

## Method (including controls and error rate)
No mixture model. For each sample I read RSEM expected counts, converted to CPM (counts per million of all non-ERCC counts) and looked at 5-16 unmistakable tissue-defining genes per tissue (panel in `checks/common.py`), compared with the median and range of the other 57 samples (`checks/p1_04_evidence.py`, `p1_14_extra.py`). Foreign fraction = median over panel genes of (CPM_sample - study median)/(CPM_pure tissue - study median), pure-tissue references being medians of unflagged samples of liver studies on disk (OSD-379+245) and muscle studies (OSD-236 quadriceps, OSD-576 tibialis) (`p1_06_fractions.py`). Validated by read-level in-silico mixing of pure samples (`p1_07_validate.py`): 0% mixed gives 0.000; true 5/10/20% give 3.7/7.8/15.5% (muscle in liver) and 3.7/6.8/13.6% (liver in soleus): the ratio method under-estimates by about 25-30% and each estimate has a spread of roughly +/-30%. Negative control: among the 58 other liver samples of OSD-245 (all except B8) the muscle estimate is 0.000-0.010.

## Result (numbers; source: RSEM count table, rows = gene, column = sample; CPM computed by me)
| sample | gene | raw count | CPM | study median CPM (other 57) | max of others |
|---|---|---|---|---|---|
| F3 | Alb | 1,897,717 | 29,094 | 26.4 | 15,786 |
| F3 | Apoa1 / Ttr / Fgb | 30,140 / 79,755 / 71,429 | 462 / 1,223 / 1,095 | 0.5 / 0.8 / 1.3 | 398 / 567 / 745 |
| F3 | Sftpc / Sftpa1 | 337,135 / 75,762 | 5,169 / 1,162 | 6,051 / 2,377 | - (lung genes ~normal) |
| G6 | Sftpc / Sftpb / Sftpa1 / Ager | 84,387 / 17,865 / 31,997 / 12,000 | 1,275 / 270 / 483 / 181 | 6,051 / 1,207 / 2,377 / 710 | rank 52-57 of 58 |
| G6 | Ighm / Igkc / Cd79a | 296,663 / 150,058 / 6,965 | 4,482 / 2,267 / 105 | 256 / 186 / 16 | rank 2 / 3 / 3 |
| G6 | Adipoq / Plin1 / Cidec | 68,592 / 35,812 / 49,700 | 1,036 / 541 / 751 | 14 / 4.6 / 12.6 | rank 2 / 2 / 2 |
| G6 | Alb / Apoa1 | 646,495 / 26,314 | 9,766 / 398 | 26 / 0.5 | |
| G9 | Acta1 / Ckm / Myh1 / Mylpf / Tnnt3 | 141,004 / 44,633 / 108,820 / 26,490 / 52,254 | 2,553 / 808 / 1,970 / 480 / 946 | 0.6 / 5.9 / 0.7 / 0.8 / 2.8 | 417 / 129 / 560 / 231 / 619 |
| G9 | Sftpc / Sftpb | 423,513 / 98,956 | 7,667 / 1,791 | 6,022 / 1,202 | lung genes above median |

Estimated foreign fraction (ratio method): F3 liver 49% (IQR over genes 31-57%); G6 liver 20% (17-23%); G9 muscle 7-8% (quad/TA reference). Lung-marker panel (sum of 10 genes): median 29,965 CPM; F3 inside the range (5,169 for Sftpc alone is 85% of median), G6 4,583 (15% of median), G9 normal.

**Rank among all 58 samples**: F3 is the top sample for every liver gene; G6 has the second-lowest lung panel in the study.

NEW (found while screening, same study): `LNG_GC_ISS-T_Rep4_G4` has Sftpc 342 reads (4.7 CPM vs median 6,051; the lowest of all 58), Sftpb 1 CPM, Ager 0.7 CPM, i.e. no lung at all, with Alb 15,786 CPM (liver ~27%), Adipoq 1,311 CPM, Ighm 3,252, Igkc 1,808, Hba-a1 2,400. G4 is a clearer case of "not lung" than G6. Source: `checks/out/evidence_248_G4_G6_F3.csv`.

## Innocent explanations considered
- Liver (F3, G6, G4): the lung does not touch the liver; the diaphragm does, and a thawed carcass dissection (ISS-T groups) can pick up adjacent upper-abdominal tissue. A frozen-carcass dissection can also be hard to orient. This explains how it happens (lab/dissection), not that it is acceptable: ~50% liver reads is not "lung".
- Lymphoid + fat (G6, G4): mediastinal / hilar lymph nodes (B-cell-rich Ighm, Igkc, Cd79a) and peribronchial and mediastinal fat do adhere to lungs, so a small amount is expected. Here the lymphoid and fat genes are 10-100x the study median while Sftpc is 5x (G6) or 1,300x (G4) below it: beyond adherence.
- Skeletal muscle (G9): thoracic wall and diaphragm muscle adhere to lungs on dissection; 7-8% by reads with normal lung genes is an anatomical admixture and does not change the identity of the sample.
- Index hopping / barcode cross-talk: typically <=1-2% and would not give 50%.
- Wrong identifier match: I used the exact sample names from the count table header; the pattern is in NASA's raw (unnormalised) counts, so it is not a normalisation artefact. I did not check the identifier mapping back to the FASTQ files.

## Verdict
- F3: CONFIRMED (liver ~50% of reads, estimate 31-57%; claim "large liver component" holds).
- G6: CONFIRMED IN PART. Lymphoid and fat excess confirmed; lung signal is about 15-21% of normal (little lung, not none); the claim omits a 20% liver component.
- G9: CONFIRMED (muscle ~7-8%) but minor; lung identity intact.
- NEW: G4 (no lung; liver ~27%, fat, B cells) is at least as bad as G6.

## Who appears to be wrong
The laboratory/dissection (wrong or mixed tissue taken from carcass). NASA's record and processing carry the samples without a flag; nothing is wrong in NASA's arithmetic.

## Correction to request
File `GLDS-248_rna_seq_SampleTable_GLbulkRNAseq.csv` and ISA sample sheet (`s_OSD-248.txt`): add a sample-level comment/QC flag (not a change of the lung label) for F3, G4 and G6 stating "transcriptome dominated by liver / lymphoid + fat, lung markers 5-1300x below the study median; consider exclusion from differential expression". For G9 no action beyond a note. Only the depositors can say whether a different organ was sequenced.

## Five-minute check
Open `GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` in a spreadsheet; find the row `ENSMUSG00000029368` (Alb) and compare columns F3, G4, G6 with the other columns: F3 has 1,897,717 reads, G4 1,145,503, G6 646,495, against a median of 1,412 across the 58 samples; then row `ENSMUSG00000022097` (Sftpc): G4 has 342 reads against a median of 292,535 (and a minimum of 342 over all 58 samples).

## Confidence
High for F3, G4, G6 (raw reads in the millions versus background); high that G9 has muscle, medium on its magnitude. Would be raised by sequencing-level read-through (not needed).

## Scripts and outputs
`checks/p1_03_screen.py/.out`, `p1_04_evidence.py/.out`, `p1_06_fractions.py/.out`, `p1_07_validate.py/.out`, `p1_14_extra.py/.out`, `checks/out/evidence_named_samples.csv`, `evidence_248_G4_G6_F3.csv`, `fraction_estimates_named.csv`, `validation_mixtures.csv`.
