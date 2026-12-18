# V6-E  Samples listed in the run sheet but missing from NASA's processed tables "with no note explaining the exclusion"

## Claim as given
Samples listed in the run sheet are missing from NASA's processed tables with no note explaining the exclusion: OSD-207, 235, 244 (3 samples), 246, 323, 506 (2), 515, 611 (2), 936, 423 (8), 462, 514.

## What I would see if it were false
Every run-sheet sample present in the normalised/VST/SampleTable/DE tables; or missing samples each explained in the study's own protocol text.

## What NASA's record says today
Local copy of `data/OSD-<n>/` (downloaded 17 Dec 2026). Live ISA investigation files were compared for the sample tables (identical, `live_vs_local.out`); I read the protocol text from the local `i_Investigation.txt` (identical zip contents on the live service for 207, 235, 244, 246, 323, 423, 462, 514, 611, 936 per `live_vs_local.out` for the `s_` tables; I did not diff `i_` files separately).

## What the original deposit and paper say
The raw read files and counts (RSEM, STAR) include every run-sheet sample. Quality-control metrics are in `GLDS-<n>_rna_seq_qc_metrics*.csv`.

## Method
`checks/e1_missing_samples.py` (+ `.out`): for every run sheet in each study, compare Sample Name against the columns of Normalized_Counts, RSEM and STAR counts, VST counts and SampleTable. `checks/e2_missing_reasons.py` (+ `.out`, `e2_qc_of_missing.csv`): qc_metrics rows of the missing samples. `checks/e3_exclusion_notes.py` (+ `.out`): the sentences about exclusion in each ISA `i_Investigation.txt` and, as a test of the stated reason, the fraction of reads counted by RSEM (sum of RSEM counts excluding ERCC / raw reads). `checks/e4_threshold_consistency.py` (+ `.out`): whether the stated threshold separates excluded from retained samples.

## Result (counts differ from the claim in places)
| study | run sheet | missing from normalised/VST/DE | present in RSEM/STAR | what the ISA protocol text says |
|---|---|---|---|---|
| OSD-207 | 32 | 1: KCNQ97_Female_Space_Flown-24 | yes | ">60% of reads ... unalignable to the transcriptome by RSEM, excluded from count normalization and differential expression" (names the sample). RSEM counted fraction 0.245, lowest of 32 |
| OSD-235 | 75 | 1: ..._LVR_CO2_C_DI_ext1_Rep1_M31 | yes | same sentence, names sample; counted fraction 0.10 (lowest of 75) |
| OSD-244 | 57 | 3: TMS_FLT_LAR_Rep1_F1, Rep8_F9, GC_LAR_Rep7_G8 | yes | same sentence, names all three; fractions 0.125, 0.071, 0.082 (3 lowest) |
| OSD-246 | 44 | 1: SPL_FLT_LAR_Rep5_F7 | yes | same sentence, names sample; 0.126 (lowest) |
| OSD-323 | 8 | 1: Flight_Infected_1-2 | yes | "For samples with technical replicates, only the first replicate was used for count normalization and differential expression analysis." (this is the second replicate of Flight_Infected_1) |
| OSD-506 | 28 | 4: GC_G5, VIV_V1, VIV_V9 (animals) + GC_G6_techrep2 | yes | the three animals named under the ">60% unalignable" sentence (fractions 0.067, 0.033, 0.040, the three lowest); G6_techrep2 covered by the techrep sentence. Claim said 2, actual 3 animals + 1 replicate |
| OSD-515 | 30 | 5: FLT_F2; FLT_F6 techrep1 and techrep2 (whole animal F6); GC_G1_techrep2; VIV_V1_techrep2 | yes | F2 and F6 named under ">60% unalignable" (0.120, 0.044, 0.044); G1/V1 techrep2 by the techrep sentence. Claim said 1, actual 2 animals + 3 replicate rows |
| OSD-611 | 12 | 2: Mouse_hippocampus_2, _5 | yes | named under ">60% unalignable" (0.004, 0.058); reads 12.9 M and 95,815 respectively, 0.63% and 0.06% of genes with >10 counts (qc_metrics) |
| OSD-936 | 8 FLT + 8 Ground | 2: 1g_48h_ISS_2 (flight run sheet), 1g_2 (ground run sheet) | yes | both named separately under ">60% unalignable" (0.084, 0.058). Claim said 1, actual 2. (The qc file for 1g_2 also shows 81.7% rRNA.) |
| OSD-423 | 20 (v1) / 12 (FOR_DGE) | 8: SLS-2_TMS_FLT_F15_Cut1_LibRep1-4, GC_G12_Cut1_LibRep1-4 | yes | Study description: Cut2 selected for all samples; Cut1 libraries (with four technical replicates) made only for F15 and G12; "filtered to limit normalization and differential gene expression to Cut2 samples only". A separate run sheet `..._FOR_DGE_bulkRNASeq_v1_runsheet.csv` lists the 12 retained |
| OSD-462 | UPX 46, mRNA 46, totRNA 49 | UPX 4 (F5 techrep2-5), mRNA 4 (F1 and G3 techrep2,3), totRNA 8 (B1, F1, G3, V1 techrep2,3) | yes | "For samples with technical replicates, only the first replicate was used..." (three times) and the F5 five-well sentence |
| OSD-514 | 24 | 0 in the `*_GLbulkRNAseq.csv` tables (all 24 present, VST/Normalized/SampleTable/RSEM/STAR). Older files `GLDS-514_rna-seq_Normalized_Counts.csv` and `..._SampleTable.csv` use sequencing-run names (e.g. `ug_M3_CRRA190004236-1a_HV3NWDSXX_L2`) not the run-sheet names | n/a | not applicable |

Technical replicates: in 665/506/515/462 the Normalized/VST tables keep only `techrep1`; per the protocol text only the first replicate enters DESeq2 (I did not test this numerically), the unnormalised RSEM/STAR tables keep every replicate.

Stated reason vs data (`e3`, `e4`): in every study with the ">60% unalignable" sentence the named samples have the lowest RSEM counted fraction (rank 1-3 of 28-75) of the study, so the stated reason is borne out. Caveat: with my proxy (RSEM counted / raw reads, which also loses rRNA, adapters, unmapped reads) some retained samples also fall below 0.4 (OSD-235: 6; 244: 11; 246: 12; 506: 4; 611: 1) so the 60% rule is not the only discriminator as stated; I cannot reproduce RSEM's own "alignable" percentage from the files provided. This is a wording issue, not a data error.

## Innocent explanations considered
All of them apply: quality-control exclusion (documented), replicate policy (documented), design choice (423, documented), naming difference of legacy files (514).

## Verdict
NOT CONFIRMED as stated. Every exclusion I found (207, 235, 244, 246, 506, 515, 611, 936, 462, 423, 323) is explained in the study protocol text of the ISA investigation file ("Data processing" paragraph) with the sample name and the criterion; 514 has no missing sample in the current processed tables. Genuine residual points, all documentation:
1. The notes are only in the free-text protocol of `i_Investigation.txt`; the run sheet, SampleTable and processed-table README carry no per-sample flag (e.g. a column `used_in_DE = FALSE; reason`), so a user of the tables cannot see the exclusion without reading the ISA text.
2. The claim's counts for 506, 515, 936, 462 were too low (3 animals+1 replicate, 2 animals+3 replicates, 2 samples, up to 8 replicate rows).
3. OSD-514's legacy-named tables (`GLDS-514_rna-seq_Normalized_Counts.csv`, `rna-seq_SampleTable.csv`) use names that do not match the run sheet; the GLbulkRNAseq versions are fine.
4. The stated 60% rule cannot be reproduced from the deposited files alone (see caveat).

## Who appears to be wrong
Nobody for the data. NASA's documentation is discoverable only in the ISA protocol text.

## Correction to request
Optional: add a `Comment`/column in the run sheet and SampleTable (`excluded_from_normalization = yes, reason = ">60% reads unalignable by RSEM"` or `"technical replicate 2+, first replicate used"`), and deprecate the legacy-named 514 tables.

## Five-minute check
Open OSD-207's `i_Investigation.txt`, search "unalignable": the sentence names KCNQ97_Female_Space_Flown-24; compare the run sheet (32 rows) with `GLDS-207_rna_seq_Normalized_Counts_GLbulkRNAseq.csv` (31 data columns).

## Confidence
High that the notes exist (verbatim sentences in `checks/e3_exclusion_notes.out`); medium on the proxy test of the stated reason.

## Scripts and outputs
`checks/e1_missing_samples.py/.out`, `e2_missing_reasons.py/.out`, `e2_qc_of_missing.csv`, `e3_exclusion_notes.py/.out`, `e4_threshold_consistency.py/.out`. (The technical-replicate sum test in `e2` failed on an ERCC index mismatch and gave no output; not used.)
