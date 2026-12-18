# X2-F  OSD-244 and OSD-515 (thymus): which samples are not ordinary thymus

## Claim as given
OSD-244: beyond five strongly affected samples (`BSL_LAR_Rep4_B4`, `FLT_LAR_Rep3_F4`, `FLT_LAR_Rep7_F8`, `BSL_ISS-T_Rep2_B2`, `FLT_ISS-T_Rep8_F8`), eleven further samples are not ordinary thymus. OSD-515: besides F7, F8, F9, the samples `GC_G7` and `VIV_V9` are also affected. I was asked to identify the affected samples blind and then compare.

## What I would see if it were false
Thymocyte genes (Rag1, Rag2, Dntt, Ptcra, Cd8b1, Cd8a, Cd4, Cd3e) at one level in all samples, and heart/lung/liver/muscle/blood/fat genes at the low background of the rest.

## What NASA's record says today
Live file list 2026-12-18 13:26 UTC: OSD-244 `GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` 10,694,116 B (updated 2025-07-18) and OSD-515 (6,159,278 B, updated 2025-06-17), identical to local. Material type "thymus"; no sample flag. NASA's DE analysis uses 54 of the 57 OSD-244 samples (GC_LAR_Rep7_G8, FLT_LAR_Rep1_F1, FLT_LAR_Rep8_F9 are in the count table but not in the SampleTable/DE) and 25 of 30 OSD-515 samples (F2, F6 and technical replicates F6-techrep1/2, G1_techrep2, V1_techrep2 not used; V1_techrep1 and G1_techrep1 used); my reading of `GLDS-244_..._SampleTable_GLbulkRNAseq.csv`; the reason for the dropped samples is not given in the files I read. None of the affected samples was among those dropped.
Mouse age/sex (ISA): OSD-244 female C57BL/6NTac, 36 weeks at launch (about 10 months at euthanasia); OSD-515 male C57BL/6J, 16-17 weeks at launch (about 5 months).

## What the original deposit and paper say
Not examined.

## Method (blind rule fixed before looking at the claimed names; `checks/p1_12_thymus_blind.py`)
1. Thymocyte core panel = Rag1, Rag2, Dntt, Ptcra, Cd8b1, Cd8a, Cd4, Cd3e, Cd1d1 (sum of CPM). Tier T1 = below 20% of the study median, T2 = 20-50%, T3 = 50%+ but a foreign-tissue panel above its floor.
2. Foreign panels (sum of CPM): skeletal muscle, heart, lung, liver, blood (globin/erythroid), fat. Positive if above max(floor, 5 x its median in the thymocyte-rich half): floors 1000/1000/1000/2000/8000/3000 CPM. Sensitivity with floors x0.5 and x2 reported.
3. Whole-transcriptome check: Spearman of log2 CPM (genes with median CPM > 5) against the median profile of the thymocyte-rich half (clean samples: 0.79-0.96, median 0.94 in OSD-244; 0.83-0.97, median 0.96 in OSD-515).
Controls: two flown thymus studies without anything flagged for the same rule: OSD-289 (18 samples, none flagged, rho >= 0.95) and OSD-421 (20 samples, 4 fat-only T3 flags, thymocyte >= 73% of median) (`p1_12_thymus_blind_421_289.out`).

## Result
**OSD-244 (57 samples; thymocyte-panel median 5,017 CPM)**
T1 (<20% of median; 10 samples): BSL_LAR_Rep4_B4 (4.5%), FLT_LAR_Rep3_F4 (4.7%), BSL_ISS-T_Rep2_B2 (4.9%), FLT_LAR_Rep7_F8 (5.5%), FLT_ISS-T_Rep8_F8 (6.2%), GC_ISS-T_Rep4_G4 (6.5%), FLT_LAR_Rep4_F5 (8.4%), FLT_ISS-T_Rep4_F4 (15.6%), FLT_ISS-T_Rep2_F2 (16.9%), FLT_LAR_Rep2_F2 (17.4%).
T2 (20-50%; 3): FLT_ISS-T_Rep7_F7 (32%), BSL_ISS-T_Rep1_B1 (38%), BSL_ISS-T_Rep3_B3 (43%).
T3 (thymocytes retained but foreign tissue; 10): FLT_ISS-T_Rep1_F1, BSL_ISS-T_Rep9_B9, GC_LAR_Rep8_G9, BSL_LAR_Rep8_B8, FLT_LAR_Rep5_F6, FLT_ISS-T_Rep3_F3, BSL_ISS-T_Rep7_B7, BSL_LAR_Rep5_B5, GC_ISS-T_Rep3_G3, GC_ISS-T_Rep5_G5 (most are single-panel, small).
The five named samples are exactly the five lowest thymocyte values (224-309 CPM-sum vs 5,017), then G4 at 327, a gap to F5 (423) and a gradual continuum. The "5 + 11 = 16" of the claim is reproduced if the cut is placed at about 60% of the median thymocyte signal (that cut gives 16: the 13 of T1+T2 plus F1 ISS-T 51.6%, B9 ISS-T 54.9%, G9 LAR 59.3%); my own natural cut (a visible gap between 17% and 32%) gives 10 clearly affected. I cannot see the claimant's list of 11, so I cannot confirm names beyond the five and the T1 set.
Raw evidence for the six lowest (CPM; study median in last column; source: RSEM table of OSD-244):
| gene | B2 | B4 | F8 (ISS-T) | F4 (LAR) | F8 (LAR) | G4 | median |
|---|---|---|---|---|---|---|---|
| Rag1 | 30 | 35 | 55 | 66 | 23 | 139 | 2,849 |
| Dntt | 6 | 7 | 12 | 14 | 9 | 22 | 448 |
| Cd4 | 64 | 33 | 50 | 28 | 71 | 29 | 361 |
| Ms4a1 (B cells) | 530 | 85 | 243 | 81 | 499 | 159 | 31 |
| Igkc | 1,135 | 1,813 | 3,274 | 443 | 2,714 | 742 | 450 |
| Adipoq (fat) | 122 | 791 | 673 | 483 | 868 | 471 | 118 |
| Myh6 (heart) | 1,391 | 3,298 | 1 | 1,247 | 231 | 684 | 39 |
| Sftpc (lung) | 0 | 620 | 1 | 799 | 1 | 0 | 0 |
| Acta1 (muscle) | 283 | 11 | 91 | 2,056 | 1 | 1 | 1 |
| Alb (liver) | 470 | 16 | 8,738 | 4 | 6 | 429 | 7 |
| Hba-a1 (blood) | 97 | 4,153 | 2,565 | 723 | 271 | 203 | 87 |
Thymocyte genes are 40-120x below the study median in all six; every one is instead heart/lung/muscle/liver/blood and/or B-cell and fat: B4 = heart + lung + blood + fat (mediastinal block), F4 (LAR) = muscle + lung + heart, F8 (ISS-T) = liver + blood + B cells, F8 (LAR) and B2 = B cells (Ms4a1) + fat with heart/muscle (lymph node + fat, plus heart in B2). Whole-profile Spearman of T1 samples to the thymus core 0.53-0.81.

**OSD-515 (30 libraries; thymocyte median 6,553 CPM)**
T1: FLT_F8 (9.8%), FLT_F7 (11.0%). T2: FLT_F9 (24.6%), VIV_V9 (33.1%), VIV_V7 (45.9%), GC_G7 (49.4%). T3: VIV_V3, GC_G2 (small).
| gene | F7 | F8 | F9 | G7 | V9 | median |
|---|---|---|---|---|---|---|
| Rag1 | 317 | 295 | 895 | 1,689 | 978 | 3,676 |
| Dntt | 87 | 66 | 191 | 440 | 373 | 909 |
| Hba-a1 (blood) | 1,720 | 2,660 | 1,006 | 551 | 791 | 247 |
| Acta1 (muscle) | 280 | 852 | 653 | 550 | 15 | 1 |
| Ckm | 178 | 336 | 294 | 262 | 45 | 5 |
| Myh6 (heart) | 121 | 60 | 710 | 83 | 597 | 18 |
| Sftpc (lung) | 0 | 0 | 0 | 0 | 39 | 0 |
| Adipoq (fat) | 214 | 265 | 420 | 328 | 576 | 96 |
F7 and F8 are clear (thymocyte genes 8-10% of normal, blood 7-11x, muscle hundreds of x); F9 clear but milder (25%); V9 shows heart (33x), lung (Sftpc 39 CPM vs 0) and fat with 33% of thymocyte signal; G7 (muscle ~550x, blood 2x) sits within the continuum at 49%; VIV_V7 (46%; muscle 2,290, blood 11,910 panel sums) is of the same class as G7 and is not in the claim. The claimed F7, F8, F9, G7, V9 are all among the six lowest thymocyte values, so the claim is consistent with my ranking; what is arguable is whether G7 and V9 (and V7) deserve a different label than "normal variation".

## Innocent explanations considered
- Involuted thymus = fat and lymphoid remnants: OSD-244 mice were ~10 months old females, at which age the thymus is partly involuted. This legitimately explains fat (Adipoq) and B-cell/lymph-node-like content with fewer thymocytes (F8 LAR, B2, G4). It does not explain heart, lung, liver or muscle genes: Myh6 is 30-85x the study median CPM in B4/F4/B2, Alb 1,200x in F8 ISS-T, Sftpc and Acta1 > 800x in F4 LAR. It also cannot apply to the 5-month-old males of OSD-515.
- Adherent anatomy: thymus lies on the pericardium/great vessels; some fat, lymph node, heart-wall, lung and thoracic muscle are carried with a lobe. A few percent is normal; the T1 samples have lost >80% of thymocyte signal.
- Blood content: the thymus carries blood, but blood alone would not remove Rag1/Dntt; F7/F8 of OSD-515 have blood 7-11x.
- Small thymus size/low yield: a tiny involuted thymus makes surrounding tissue dominate; that is a handling explanation, not a biological one.
- Index hopping: cannot create heart, lung or muscle content of this size.

## Verdict
- OSD-244: CONFIRMED. The five named samples are the five most thymocyte-depleted samples (4.5-6.2% of the study median), identified independently. Ten samples are clear cases (T1), three more depleted (T2); a "16" is obtained only with a 60%-of-median cut. For the claimant's "eleven further" I find eight further samples with clear or moderate depletion (T1: G4, F5 LAR, F4 ISS-T, F2 ISS-T, F2 LAR; T2: F7 ISS-T, B1 ISS-T, B3 ISS-T) and three more only at the 52-59% edge (F1 ISS-T, B9 ISS-T, G9 LAR). So eleven is attainable only with a lenient cut; five (T1) are firm, three more are moderate.
- OSD-515: CONFIRMED IN PART. F7, F8 (T1) and F9 are right. V9 is plausibly affected (T2); G7 is a borderline member of the continuum; V7 deserves the same treatment as G7.

## Who appears to be wrong
Laboratory dissection (mediastinal tissue taken in place of or together with a small/involuted thymus). NASA's record and processing keep the samples unflagged (and NASA's DE uses them: see X2-G, X2-H).

## Correction to request
Add a sample-level flag in both studies' SampleTable/ISA for the samples below; for the DE tables, either remove them and re-run, or publish a second set of results.
Recommended for report (a curator agrees from three numbers, e.g. Rag1, Dntt, Cd4 at <= 5% of the study median together with a foreign-tissue marker at > 20x): OSD-244 B4, F4 (LAR), B2, F8 (LAR), F8 (ISS-T), G4, F5 (LAR) and probably F4 (ISS-T), F2 (ISS-T), F2 (LAR); OSD-515 F7, F8 (and F9). Not recommended as errors: OSD-244 T2/T3 samples, OSD-515 G7, V7 (note only), V9 (note).

## Five-minute check
OSD-244 count table, rows Rag1 `ENSMUSG00000061311` and Myh6 `ENSMUSG00000040752`: Rag1 reads of the five named samples are 1,821-4,913 (the study minimum is 1,821, the median 116,246, the maximum 247,128), while Myh6 for B4 is 280,821 reads against a study median of 1,259 (`checks/out/evidence_thymus_named.csv`).

## Confidence
High for T1 membership; medium for the borderline T2/T3 class (a continuum with no natural cut). Would be raised by flow/histology data from the depositors.

## Scripts and outputs
`checks/p1_11_thymus_view.py/.out`, `p1_12_thymus_blind.py/.out`, `p1_12_thymus_blind_421_289.out`, `p1_13_thymus_evidence.py/.out`, `checks/out/thymus_blind_244.csv`, `thymus_blind_515.csv`, `thymus_blind_289.csv`, `thymus_blind_421.csv`, `evidence_thymus_named.csv`.
