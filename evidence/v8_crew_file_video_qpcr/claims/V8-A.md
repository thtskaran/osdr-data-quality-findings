# V8-A  OSD-569 long-read RNA-seq file: sign of log fold change in the recovery sheets

## Claim as given
In the recovery sheets RP1, RP2 and RP4 of `GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx` the sign of the log fold change is opposite to the convention the file states, compared with the other sheets.

## What I would see if it were false
Recomputing "A over B" from the count columns of an RP sheet (A = later time point, B = R+1, as the sheet's own comparison line says) would give the same sign as the sheet's log2FC columns, as it does in the flight (FP) and late (LP) sheets; the recovery log2FC columns would correlate positively with my recomputation and with the FP sheets in the expected biological way.

## What NASA's record says today
- Live service looked at 2026-12-18 ~11:03 UTC: `https://osdr.nasa.gov/osdr/data/osd/files/569` lists the xlsx with size 123312037 and `date_updated` 1762845469.402 (2025-11-11) - identical to the 17 Dec 2026 local copy (saved `external/verification/v8_crew_file_video_qpcr/live_files_569.json`). Download URL still resolves (HTTP 302). So no correction has been made.
- The file has 13 sheets: I4-FP1, FP2, FP3, RP1, RP2, RP4, RP5, RP6, LP1, LP2, LP4, LP5, LP6 (note RP3, LP3 do not exist; naming follows the paper).
- Stated convention, cell B6 of every sheet ("Data Note 2"), e.g. I4-RP1!B6: "Positive logFC = higher abundance at (R+45); Negative logFC = lower abundance at (R+45)." and I4-RP1!B4 "Comparison: (R+45) vs (R+1)". Every sheet's B6 says positive = higher in the FIRST-named group. Columns: featureCounts counts, salmon counts, then DESeq2 (log2FC, p, adj p) then pipeline-transcriptome-de (edgeR) (log2FC, p, adj p).
- ISA assay file names this processed file; protocol text says DE was done with DESeq2/SARTools (featureCounts) and edgeR (pipeline-transcriptome-de).

## What the original deposit and paper say
- Paper: Grigorev et al., Nat Commun 15:4950 (2024), doi 10.1038/s41467-024-48929-3 (PMC11166648). Supplementary Data 1 (MOESM4, Table S1) defines I4-RP1 as control = R+1, treatment = R+45 (and RP2: R+1 vs R+82, RP4: R+1 vs R+194, RP5: R+1 vs R+82+R+194, RP6: R+1 vs R+45+R+82+R+194), i.e. the file's stated direction.
- Authors' own code repository, `eliah-o/inspiration4-omics`, `i4_direct_rna/readme.md` (last commit 2024-03-11, fetched 2026-12-18): "direction of comparisons (i.e. which is considered a control, and which is considered treatment) were originally inverted for all "postVrec" (I4-RP) comparisons", with a table marking I4-RP1, RP2, RP4, RP5, RP6 as "inverted" and FP1-3, LP1,2,4,5,6 as "normal". This is a first-party admission, found after my independent test.
- Paper Supplementary Data 2 (MOESM5, Springer static content) contains the same DESeq2 and edgeR log2FC values for 440 genes. My script a5 shows the paper's supplement and OSDR sheets are identical for every profile (Spearman 1.0, sign agreement 1.0), i.e. the inversion is in the original deposit and in the paper supplement, and NASA copied it.

## Method (including controls and error rate)
1. Streamed each sheet to TSV (checks/a0). 
2. Label integrity (a2): the 16-32 featureCounts columns are byte-identical wherever the same crew/time point appears in different sheets (368 column comparisons, 0 featureCounts mismatches; salmon columns differ slightly between sheets, 121 of 368, as re-quantified per run - irrelevant here). Total counts per labelled column correlate with the ISA read depth for the same sample (Spearman 0.85, log-Pearson 0.83; counts are on average ~0.6 of read depth). So the count-column labels are internally consistent and match the ISA sample table.
3. Direction from counts (a1, a3): median-of-ratios size factors (genes with all counts > 0), mean normalised count per group (groups parsed from the sheet's own Comparison line), log2(A/B) for genes with mean count >= 20 and both group means >= 5 (1,465-2,279 genes per sheet; thresholds are mine, chosen because below ~5 counts per sample the long-read counts are noise-dominated). Compared with each log2FC column.
4. Independent negative-binomial GLM (counts ~ crew + group, offset = size factor; b3) on the 3,000 most expressed genes for FP1, FP2, LP4, RP1, RP2, RP4. This replicates the SARTools design (blocking factor = astronauts). 
5. Cross-sheet logic using only log2FC columns (a2 part 3).
6. Positive/negative controls: the 8 LP sheets and 3 FP sheets act as controls (they share the same code path and, per authors, are "normal"); they must agree in sign - they do. Error rate of the sign call: in the controls, among genes with |my log2FC| > 0.5, edgeR sign agrees in 93-99% and DESeq2 (non-zero values) in 99-100% (a3); the RP sheets agree in 0-3%. The two populations do not overlap, so a mislabelled-sign call is not marginal.

## Result
Per-sheet fraction of well-expressed genes (|my log2(A/B)| > 0.5) whose sheet log2FC has the SAME sign as the stated direction (a3, `checks/a3_sign_calls.csv`):

| sheet | stated A vs B | edgeR agree | DESeq2 (non-zero) agree | reading |
|---|---|---|---|---|
| I4-FP1 | R+1 vs pre | 0.962 (n=372) | 1.000 (n=191) | as stated |
| I4-FP2 | R+1,45,82 vs pre | 0.952 (42) | 1.000 (17) | as stated |
| I4-FP3 | R+1..194 vs pre | 0.933 (30) | 1.000 (12) | as stated |
| I4-LP1 | R+45 vs pre | 0.968 (376) | 1.000 (390) | as stated |
| I4-LP2 | R+82 vs pre | 0.971 (484) | 0.998 (490) | as stated |
| I4-LP4 | R+194 vs pre | 0.931 (216) | 1.000 (82) | as stated |
| I4-LP5 | R+82,194 vs pre | 0.969 (161) | 0.994 (161) | as stated |
| I4-LP6 | R+45,82,194 vs pre | 0.989 (88) | 1.000 (67) | as stated |
| I4-RP1 | R+45 vs R+1 | 0.034 (704) | 0.000 (726) | INVERTED |
| I4-RP2 | R+82 vs R+1 | 0.016 (705) | 0.000 (727) | INVERTED |
| I4-RP4 | R+194 vs R+1 | 0.005 (406) | 0.000 (400) | INVERTED |
| I4-RP5 | R+82,194 vs R+1 | 0.013 (392) | 0.000 (406) | INVERTED |
| I4-RP6 | R+45,82,194 vs R+1 | 0.027 (377) | 0.000 (385) | INVERTED |

- GLM (b3): Spearman between my A-over-B log2FC and the sheet's edgeR log2FC: RP1 -0.868, RP2 -0.946, RP4 -0.957 versus FP1 +0.924, FP2 +0.862, LP4 +0.897. Against sheet DESeq2: RP1 -0.986, RP2 -0.976, RP4 -0.816.
- Worked example (five-minute check below): ENSG00000206172.8 (HBA1), sheet I4-RP1, featureCounts R+1 / R+45 per crew member: C001 260331 / 594991, C002 252817 / 601611, C003 48499 / 363798, C004 435984 / 1352800 (R+45 higher in all four), yet DESeq2 log2FC = -1.426 and edgeR log2FC = -1.786 where the sheet says negative = lower at R+45. ENSG00000244734.4 (HBB): featureCounts R+1 / R+45: C001 341074 / 651985, C002 473865 / 962510, C003 116403 / 570718, C004 869569 / 1539819 (R+45 higher in all four), log2FC -0.718 (DESeq2) and -1.487 (edgeR).
- Cross-sheet (a2 part 3), edgeR log2FC: FP1 (R+1/pre) vs RP1 rho = +0.598 (n=16,835); expected NEGATIVE if RP1 = R+45/R+1 and R+45 is near baseline, since RP1 should look like pre/R+1 = -FP1. LP1 (R+45/pre) vs RP1 rho = -0.726; expected POSITIVE (R+45 appears in the numerator of both) if RP1 were as stated. Same pattern LP2-RP2 -0.854, LP4-RP4 -0.788. All three tests say RP1 = R+1/R+45.
- Biological sanity (a3): erythroid genes (AHSP, ALAS2, HBA1, HBA2, HBB, HBD, SLC4A1) fall at R+1 (my FP1 log2 ratio -0.7 to -1.9; the paper text says erythrocyte O2/CO2 pathways decrease at R+1) and recover afterwards (my RP1 log2(R+45/R+1) = +1.3 to +2.5), but the RP1 sheet reports -1.5 to -2.6 for them.

## Innocent explanations considered
- Count columns mislabelled (instead of sign flipped): refuted - identical featureCounts columns across sheets, FP sheets (same columns) have the correct sign, and ISA read-depth correlation supports the labels. A label swap within RP sheets only would have required those columns to differ from the FP copies; they do not.
- Deliberate "reference" convention (treatment = R+1): refuted by the file's own statement and the paper's Table S1, both of which say R+45 is the treatment.
- Shrinkage or low counts causing sign noise: the DESeq2 columns of RP sheets are not shrunk to zero (73-97% non-zero) and 0% (not ~50%) of 700+ strong genes agree - a systematic reversal.
- It is documented by the authors: yes, in the GitHub readme, but not in the OSDR file, the ISA files or the paper; a user of the OSDR file would be misled.

## Verdict
CONFIRMED, with a wider scope than claimed: all five recovery sheets are inverted (RP1, RP2, RP4, RP5, RP6), in both the DESeq2 and the edgeR columns. FP and LP sheets are correct. It is a presentation/labelling error of direction (values are right, header says the opposite), not a calculation error.

## Who appears to be wrong
The depositing laboratory's analysis output (comparison labelling), which entered the published Supplementary Data 2 and which NASA copied unchanged into the processed file. Authors' repository admits the inversion. NASA's processing is not at fault but NASA's header (B6) is false for RP sheets.

## Correction to request
File `GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx`, sheets I4-RP1, I4-RP2, I4-RP4, I4-RP5, I4-RP6, either (a) multiply both log2FC columns (DESeq2 and pipeline-transcriptome-de, columns "log2FC") by -1 and keep B4/B6 as they are, or (b) rewrite B4 and B6 as the inverse (e.g. "(R+1) vs (R+45)"; "Positive logFC = higher abundance at (R+1)") and add a note. Option (a) matches the paper's Table S1. p-values need no change. The depositors (Mason lab; corresponding author listed on the paper) should confirm. Also ask them to correct paper Supplementary Data 2 / add an erratum note. NASA could meanwhile add a note to the study description. The same inversion applies to the companion m6A file `GLDS-561_directm6Aseq_..._Processed_Data.xlsx` (see summary, NEW-1), which should be corrected at the same time.

## Five-minute check
Open the xlsx, sheet I4-RP1, read B4/B6 ("(R+45) vs (R+1)", positive = higher at R+45). Use Find for ENSG00000206172.8 (HBA1). Compare the four R+1 columns with the four R+45 columns (featureCounts: C001 260331 vs 594991, C002 252817 vs 601611, C003 48499 vs 363798, C004 435984 vs 1352800): R+45 is higher in every pair. The DESeq2 log2FC column says -1.426 and the pipeline-transcriptome-de column -1.786, i.e. "lower at R+45". Repeat for ENSG00000244734.4 (HBB). Then do the same in I4-FP1 where the signs agree with the counts.

## Confidence
High. Three independent routes (counts, GLM, cross-sheet) plus the authors' repository. Nothing would change it; only the depositors can say whether (a) or (b) is preferred.

## Scripts and outputs
checks/a0_xlsx_to_tsv.py (+.out); a1_sign_and_zeros.py (+.out,.csv); a2_label_integrity.py (+.out); a3_sign_calls_and_anchor.py (+.out,.csv); a4_paper_supp.py (+.out); a5_supp_vs_osdr.py (+.out); b3_unshrunken_glm.py (+.out,.csv). Data: external/verification/v8_crew_file_video_qpcr/ (tsv/, paper/, gh/readme.md, grigorev.txt, live_files_569.json).
