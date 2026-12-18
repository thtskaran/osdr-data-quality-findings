# X2-B  Skeletal muscle in liver (OSD-379, OSD-245) and liver in quadriceps (OSD-236)

## Claim as given
OSD-379 (liver): `FLT_ISS-T_OLD_FI16`, `FLT_ISS-T_OLD_FI17`, `VIV_ISS-T_OLD_VI14` carry 12-19% skeletal muscle. OSD-245 (liver): `LVR_BSL_ISS-T_Rep9_B8` carries skeletal muscle. OSD-236 (quadriceps): `Quad_Euth_I_RNAlat_Rep2_M2` carries liver. (Full names carry `RR8_LVR_` in OSD-379.)

## What I would see if it were false
Acta1, Ckm, Myh4, Myh1, Mylpf, Tnnt3, Myl1 at the 0-0.3 CPM level of the other liver samples (OSD-379 and OSD-245 medians 0.0-0.3 CPM); in M2, Alb/Apoa1/Ttr/Fgb at the 0.7-36 CPM of other quadriceps samples.

## What NASA's record says today
Live file list 2026-12-18 13:26 UTC: OSD-379 `GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` (22,520,654 B, updated 2025-09-09), OSD-245 (10,533,217 B, updated 2026-09-02), OSD-236 `GLDS-236_rna_seq_Unnormalized_Counts.csv` (older pipeline, files dated 2021-09-30): sizes identical to my local copies, no change. No flag on any sample.

## What the original deposit and paper say
Not examined (decision made on NASA's own counts). OSD-236 is an older GeneLab pipeline (no `GLbulkRNAseq` file set), count table has 63 samples.

## Method (including controls and error rate)
As in X2-A (marker CPM vs study median/range; ratio estimate of foreign fraction; validation by in-silico mixing, error about -25%, spread +/-30%). Muscle reference was computed twice, from OSD-236 (quadriceps, fast) and OSD-576 (tibialis anterior, fast); the two references give different absolute fractions (the claim's 12-19% is matched by the tibialis reference). Whole-study screens of all 141 (OSD-379) and 59 (OSD-245) liver samples (`p1_06_fractions.py`).

## Result
OSD-379 (141 liver samples; muscle-panel median 2 CPM): raw counts / CPM
| sample | Acta1 raw | Acta1 CPM | Ckm CPM | Myh4 CPM | rank of Acta1 among 141 | muscle fraction (quad ref / TA ref) |
|---|---|---|---|---|---|---|
| FI16 | 132,048 | 2,922 | 1,181 | 2,112 | 5 | 6.5% / 9.8% |
| FI17 | 150,877 | 3,814 | 1,825 | 3,498 | 2 | 11.0% / 18.2% |
| VI14 | 118,714 | 3,526 | 1,641 | 1,150 | 3 | 8.7% / 11.2% |
Median of other samples: Acta1 0.2 CPM, Ckm 0.1, Myh4 0.1. Liver genes of all three remain normal (Alb 28,326 / 41,499 / 43,026 CPM vs median 54,200).
So the claim holds in direction (every muscle gene is 10,000x the study median) and its 12-19% is reproduced with the tibialis reference (10-18%); with the quadriceps reference 6.5-11%. The fraction is reference-dependent: say "about 6-18%".
**But these three are not the worst.** Same screen, whole study (TA ref): GL5 (`GC_LAR_YNG_GL5`) 46% (Acta1 far above all others), VL1 13%, FI17 18%, VI14 11%, FI16 10%, VI16 9.5%, BI16 8.3%, BL16 5.4%, GL3 4.4%, FI10 4.3% ... 20 of 141 samples >= 1%, 13 >= 2%, 8 >= 5%, 4 >= 10% (`checks/out/muscle_fraction_all_379.csv`). Heart markers rise together with muscle in the same samples (e.g. GL5 heart panel 499 CPM vs median 1), as expected if thoracic tissue (diaphragm with adjacent heart/lung) was carried.

OSD-245 (59 samples): B8 Acta1 151,739 raw = 1,827 CPM (others' max 284), Ckm 651 (max 104), Myh4 1,605 (max 88); muscle fraction 7.2% (quad ref) / 7.7% (TA ref); liver genes normal (Alb 57,629 CPM, 6th highest). Next samples F5 (1.0%) and F9 (0.6%).

OSD-236 (63 quadriceps samples): M2 Alb 607,919 raw = 7,306 CPM (median of others 35.7, max of others 2,892), Apoa1 420 vs 2.2, Ttr 531 vs 1.6, Fgb 368 vs 2.0, Serpina1a 421 vs 1.9; every liver gene ranks 1st of 63. Quad genes unchanged (Acta1 28,452 CPM vs median 25,405). Liver fraction 16% (IQR over genes 14-18%). Others in the same study show a gradient: M27 (liver panel 6,112 CPM), M15 (3,784), M21 (2,551), M18 (2,370) versus M2 14,956 and median 97, so M2 is the extreme of a contamination tail, not a unique event. Whole-profile Spearman of M2 against the median of the other quads: 0.938, lowest of 63 (median 0.980).

## Innocent explanations considered
- OSD-379/245: the diaphragm (skeletal muscle) is attached to the dorsal-superior surface of the liver and is routinely carried with it; the carcass dissection of ISS-T (frozen-thawed) animals makes it worse. This is an anatomical explanation for 1-10% but not for a 46% (GL5) admixture. Muscle in liver is therefore plausible as dissection carry-over, but it is still not pure liver and it is not documented in the record.
- Fibre-type: the quad/TA references differ in fibre type; the diaphragm is mixed fast/slow, so the true fraction lies between my estimates.
- OSD-236 liver in a leg muscle has no anatomical explanation. Candidates: bench/tool carry-over at dissection, pooling of tissue, sample mix-up of a small piece, or library cross-contamination. Index hopping gives <=1-2% and cannot give 16%.
- Tissue label mistakes: none; each sample is predominantly its labelled tissue (>=84% in M2).

## Verdict
- OSD-379 FI16, FI17, VI14: CONFIRMED (muscle 6-18% depending on reference); claim understated the problem because GL5 (~46%), VL1 (~13%), VI16 (~9.5%), BI16 (~8%) are comparable or worse (NEW).
- OSD-245 B8: CONFIRMED as muscle-containing (~7%) but this is minor; not recommended as a stand-alone report.
- OSD-236 M2: CONFIRMED (liver ~16%).

## Who appears to be wrong
Dissection in the laboratory (diaphragm carry-over for liver; liver in quad of unclear origin). NASA metadata is right at the level of the tissue label; NASA's processing keeps the samples with no flag.

## Correction to request
For each listed sample add a QC comment (`GLDS-379_rna_seq_SampleTable_GLbulkRNAseq.csv` / ISA sample sheet): "contains skeletal muscle transcripts (Acta1, Ckm, Myh4) at X% of reads; not pure liver". Recommended for report: OSD-379 GL5, FI17, VL1, VI14, FI16 (>=~10% on the tibialis reference); OSD-236 M2. Optional appendix: OSD-379 VI16, BI16, OSD-245 B8.

## Five-minute check
Open the OSD-379 count table, find rows Acta1 (`ENSMUSG00000031972`) and Ckm (`ENSMUSG00000030399`); sort columns: the three named samples have 100-150 thousand Acta1 reads while the median column has 8; GL5 has far more. For OSD-236 open `GLDS-236_rna_seq_Unnormalized_Counts.csv`, row Alb `ENSMUSG00000029368`: M2 = 607,919 reads vs a median of 2,854 for the other 62 samples (maximum of the others 272,505).

## Confidence
High for presence of muscle (FI16/FI17/VI14/B8) and liver (M2); medium for the percentages (reference dependent).

## Scripts and outputs
`checks/p1_03_screen.py`, `p1_04_evidence.py`, `p1_06_fractions.py`, `p1_07_validate.py`, outputs `checks/out/muscle_fraction_all_379.csv`, `muscle_fraction_all_245.csv`, `fraction_estimates_named.csv`, `panels_236.csv`, `panels_379.csv`, `p1_14_extra.out`.
