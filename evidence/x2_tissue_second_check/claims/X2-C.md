# X2-C  OSD-274 (soleus): liver in M63 and M41; heart in M34

## Claim as given
OSD-274 (soleus muscle): `WCar_CryoC_FirstSet_Rep3_M63` and `ThirdSet_Rep2_M41` carry 13-15% liver; `WCar_DI_CTRLSet_Rep1_M34` carries heart. (Full names carry `SLS_`.)

## What I would see if it were false
Alb, Apoa1, Ttr, Fgb at the study's 0-0.2 CPM; Myh6, Nppa, Myl7, Tnnt2, Nppb at the soleus background (Myh6 ~12 CPM, Nppa/Myl7 ~0).

## What NASA's record says today
Live file list (2026-12-18 13:26 UTC): `GLDS-274_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` 7,662,975 B, updated 2026-06-17, identical to my local copy; 41 samples; no flag.

## What the original deposit and paper say
Not examined.

## Method (including controls and error rate)
As X2-A. Heart reference = OSD-580 samples with Myh6 > 8,000 CPM; liver reference = OSD-379/245. Because soleus is a slow, oxidative muscle that shares Myh7, Myl2, Myl3, Mb, Tnnt1 and Atp2a2 with heart, I used only genes that are not expressed in slow skeletal muscle (Myh6, Nppa, Nppb, Myl7, Tnnt2, Myl4) as heart markers. In-silico mixing control: liver into soleus gives 3.7/6.8/13.6% for true 5/10/20% (under-estimate, wide spread; `p1_07_validate.py`).

## Result
| sample | gene | raw | CPM | study median CPM | max of others |
|---|---|---|---|---|---|
| M63 | Alb / Apoa1 / Apoa2 / Ttr / Fgb | 767,568 / 49,727 / 53,830 / 41,112 / 41,999 | 9,429 / 611 / 661 / 505 / 516 | 0.2 / 0.0 / 0.1 / 0.0 / 0.0 | 8,718 / 442 / 725 / 562 / 718 (the other contaminated sample) |
| M41 | Alb / Apoa1 / Apoa2 / Ttr / Fgb | 732,893 / 37,195 / 60,979 / 47,206 / 60,352 | 8,719 / 443 / 725 / 562 / 718 | same | 9,429 / 611 / 661 / 505 / 516 |
Muscle genes in both are normal (Acta1 19,108 / 17,764 CPM vs median 21,697). Liver fraction (ratio method): M63 21.8% (IQR over genes 19.7-24.1%), M41 22.4% (17.5-27.2%); with the validated under-estimate of ~25-30% the true share is probably 22-30%. The claim's 13-15% is therefore a low figure but the same message. A third sample, ThirdSet_Rep1_M31, has 0.2% liver (185 CPM panel): trace, not reportable. Whole-profile Spearman against the median of other samples: M41 0.933 (lowest of 41), M63 0.936 (second lowest), median 0.987.

M34 (heart claim): Myh6 1,058 raw = 13.5 CPM (study median 11.8, others' range 7.7-17.6); Nppa 0.0 CPM (max others 0.1); Myl7 0.0 (max 0.0); Nppb 0.0 (max 0.1); Tnnt2 5.8 CPM (median 3.9; others' max 5.6). Heart fraction by ratio to heart reference: 0.03% (IQR 0.00-0.06%). Whole-profile Spearman 0.985 (13th lowest of 41, median 0.987), i.e. a typical soleus. Its small excess over the study median is in slow/oxidative genes shared with heart (Mb 7,265 vs 5,158 CPM; Myl3 4,194 vs 2,978; Fabp3 1,709 vs 1,215; Tnnt1 3,636 vs 3,142) plus Acta1/Ckm/Tnnt3 that heart does not express, i.e. a muscle-rich, high-yield soleus (`p1_05_topgenes_FY7_M34.out`).

## Innocent explanations considered
- Liver in soleus: no adjacency; soleus sits in the calf. So it is not anatomical; bench or tool carry-over, a shared carcass step, or a library/sequencing-pool error are the candidates and the public tables cannot tell which. Both samples carry "CryoC" in their names (I did not look up what this denotes in the ISA sheet) and come from different sets (First, Third) with almost the same liver level, which hints at a common handling step, but this is speculation.
- Index hopping: <=1-2%, cannot give ~20%.
- Heart in M34: the apparent "heart" in a mixture model is expected for a slow muscle (shared Myh7/Myl2/Myl3/Mb). It does not survive the heart-only genes.

## Verdict
- M63 and M41: CONFIRMED (liver ~20-30% of reads; claim's 13-15% under-states by my estimate).
- M34: NOT CONFIRMED. No cardiac-specific transcript above background; sample profile typical.

## Who appears to be wrong
M63/M41: laboratory handling/contamination (dissection, cryosection or library). The "M34 = heart" claim came from the model, not from the sample.

## Correction to request
M63, M41: QC flag on the two samples in the SampleTable/ISA sheet ("~20% hepatic transcripts"); consider exclusion from DE of OSD-274. M34: nothing.

## Five-minute check
OSD-274 count table, row Alb `ENSMUSG00000029368`: M63 = 767,568 and M41 = 732,893 reads against a median of 14 and a maximum of 6,411 in the other 39 columns. Row Myh6 `ENSMUSG00000040752` for M34: 1,058 reads, in line with the others.

## Confidence
High (liver, M63/M41); high that M34 shows no heart signal; medium for liver percentage.

## Scripts and outputs
`checks/p1_04_evidence.py/.out`, `p1_05_topgenes.py`, `p1_05_topgenes_FY7_M34.out`, `p1_06_fractions.py/.out`, `p1_07_validate.py/.out`, `p1_14_extra.py/.out`.
