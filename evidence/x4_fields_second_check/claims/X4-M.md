# X4-M. OSD-569 (Inspiration4 whole blood, long-read RNA): sign of log fold change in the recovery-period sheets

## Claim as given
In the processed results workbook (GLDS-561_long-readRNAseq_..._Processed.xlsx) the sheets for the five recovery-period comparisons (RP1, RP2, RP4, RP5, RP6) have the log fold change sign reversed relative to the stated direction and relative to the other sheets, in both sets of results; the companion RNA-modification workbook has the same reversal in its recovery sheets.

## What I would see if it were false
Recomputing direction from the count tables inside each sheet would give positive agreement with the sheet's log2FC in RP sheets as in FP and LP sheets.

## What NASA's record says today
Files in the study folder (local copy of 17 Dec 2026): `GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx` (13 sheets I4-FP1, FP2, FP3, RP1, RP2, RP4, RP5, RP6, LP1, LP2, LP4, LP5, LP6; 61,852 gene rows) and `GLDS-561_directm6Aseq_Direct_RNA_seq_m6A_Processed_Data.xlsx` (57,318 positions). Live ISA zip identical to local; the live file list (2026-12-18) gives the gene-expression workbook 123,312,037 bytes, date_updated 2025-11-11, and the m6A workbook 93,081,199 bytes, date_updated 2024-05-15: byte sizes equal to the local copies, so the files are unchanged (not re-downloaded). Each sheet carries a header: "### Comparison: (R+45) vs (R+1)" for I4-RP1, "Data Note 2: Positive logFC = higher abundance at (R+45); Negative = lower" and the count columns per crew member and time point, then DESeq2 log2FC / p / adj-p (featureCounts counts) and pipeline-transcriptome-de log2FC / p / adj-p (salmon counts). m6A workbook note: "Higher or lower abundance postflight is indicated by positive or negative methylKit methylation differences".

## What the original deposit and paper say
Paper: Grigorev et al., Nature Communications 2024 (doi 10.1038/s41467-024-48929-3); the page does not state a sign convention. The authors' public repository `github.com/eliah-o/inspiration4-omics`, file `i4_direct_rna/readme.md` (retrieved 2026-12-18, `external/verification/x4_fields_second_check/repo/`), states: "Comparison names that were used internally differ from the profile identifiers in the paper; additionally, direction of comparisons (i.e. which is considered a control, and which is considered treatment) were originally inverted for all 'postVrec' (I4-RP) comparisons", with a table listing I4-RP1, RP2, RP4, RP5, RP6 as "inverted" and FP1-3, LP1, LP2, LP4-6 as "normal". This was written for the methylKit step (05_04) but the table applies to the profile identifiers.

## Method
`checks/m_extract.py` streams each sheet to a pickle; `m_gene.py`: for each sheet, parse numerator and denominator time points from the comparison string, compute library-size-normalised mean counts (featureCounts columns and salmon columns) per side, log2 ratio with a 0.5 CPM pseudo-count on genes with at least 30 total reads, and correlate (Spearman) and sign-compare with the sheet's own log2FC. `m_gene2.py`: (1) check count columns of the same crew/time point are identical across sheets (labels correct), (2) check RP log2FC against LP minus FP1 (R+x vs R+1 = (R+x vs pre) - (R+1 vs pre)). `m_m6a.py`: same for the m6A workbook using the mean m6Anet probability difference vs the methylKit difference column. Controls: the 8 FP/LP sheets (stated direction numerator = post-flight vs pre-flight).

## Result
Gene expression, salmon/pipeline-transcriptome-de log2FC vs recomputed (Spearman rho; sign agreement of strongly changed genes): FP1 0.87 (99.9%), FP2 0.84 (100%), FP3 0.83 (100%), LP1 0.93, LP2 0.97, LP4 0.90, LP5 0.92, LP6 0.88 (all 99.5-100%); RP1 -0.89 (3%), RP2 -0.96 (1%), RP4 -0.94 (0%), RP5 -0.93 (0.1%), RP6 -0.89 (0.1%).
DESeq2/featureCounts log2FC: LP1 0.88, LP2 0.92, LP5 0.87 (the other control sheets only 0.19-0.35, because DESeq2 results are noisy/model-based on small counts; no sign error); RP1 -0.90, RP2 -0.94, RP4 -0.56, RP5 -0.91, RP6 -0.90.
Count labels are right: identical featureCounts counts for the same crew/time point across RP, LP and FP sheets (100%; salmon 98.5-99.9%). Identity test: RPx log2FC vs (LPx - FP1): salmon section slope -0.94 to -0.96, rho -0.95 to -0.98; (DESeq2 -0.46 to -0.57).
m6A: methylKit difference vs recomputed m6Anet probability difference: FP1 rho 0.50 (99.4% sign agreement of strong sites), FP2/FP3 1.00; LP1-LP6 0.55-0.65 (99-100%); RP1 -0.63 (0.6%), RP2 -0.68 (0%), RP4 -0.72 (0%), RP5 -0.58 (0%), RP6 -0.52 (0.2%).
Error rate of the method: in the 8 control sheets the salmon-based test gave the correct sign for 99.5-100% of strongly changed genes; no control sheet falls below +0.19.

## Innocent explanations considered
(1) Labels of the time points swapped in RP sheets (so that numbers are right and column headers wrong): rejected, counts identical to those labelled the same in FP/LP sheets. (2) A documented reversed convention: the sheets' own note says the opposite; the authors' readme calls the RP comparisons "inverted". (3) Pipeline pseudo-count differences: cannot flip a rho of -0.9.

## Verdict
CONFIRMED (gene sheets: both DESeq2 and pipeline-transcriptome-de results, 5 of 5; m6A workbook: 5 of 5), and the authors' own repository acknowledges the inversion.

## Who appears to be wrong
The depositors' analysis (comparison direction inverted at run time for the RP comparisons), carried unchanged into NASA's processed workbooks; NASA's header notes then state the opposite direction.

## Correction to request
In both workbooks, sheets I4-RP1, RP2, RP4, RP5, RP6: multiply by -1 the columns "log2FC" (DESeq2), "log2FC" (pipeline-transcriptome-de) and "methylKit methylation difference, %" (m6A) (p and q values unchanged), or alternatively change Comparison and Data Notes to "(R+1) vs (R+x)" and say positive = higher at R+1. Ask the authors which they prefer and add the readme note to the study description.

## Five-minute check
Open I4-RP1 in Excel; take a gene with big change (e.g. sort log2FC); compare counts in the R+45 and R+1 columns of the four crew members: where R+45 counts are higher the log2FC is negative, although the note says positive = higher at R+45. Do the same in I4-LP1 where it works.

## Confidence
High.

## Scripts and outputs
`checks/m_head.py`, `m_hdr.py`, `m_extract.py`, `m_gene.py/.out/.csv`, `m_gene2.py/.out`, `m_m6a.py/.out/.csv`.
