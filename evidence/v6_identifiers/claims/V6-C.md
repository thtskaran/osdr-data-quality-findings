# V6-C  Strain names disagree between studies of the same animals (MHU-3; RR-1)

## Claim as given
The JAXA MHU-3 mice are `C57BL/6NCrl` in OSD-457 and `C57BL/6J` in OSD-690; the Rodent Research 1 mice are `C57BL/6NTac` in OSD-47 and `C57BL/6J` in OSD-489 and OSD-804.

## What I would see if it were false
Same strain string in all studies of one cohort; or, for RR-1, the studies concerning two different cohorts.

## What NASA's record says today
Live service = local copy for OSD-457, 690, 47, 489, 804 (`s_` and `i_` files identical, `live_vs_local.out`; zips fetched 2026-12-18 11:08-11:11 UTC; ISA date_updated 690: 1771483430, 47: 1771479692, 489: 1791343023, 804: 1738223673).
- OSD-457 (192 samples): `Characteristics[Strain]` = C57BL/6NCrl (all 192); Animal Source = Charles River Laboratories; Factor Genotype Nrf2KO/Wild Type. Same file's `Study Protocol Description`: "Nrf2-KO (Nfe212) and WT male mice in the C57BL/6J background were bred at Charles River Laboratories Japan for MHU3".
- OSD-690 (24 samples): Strain = C57BL/6J; Animal Source = Charles River Laboratories. Same Source Names (MHU3_FL01..12, MHU3_GC01..12) as OSD-457 (b3_scan: 24 animals, all differ in strain).
- OSD-47: C57BL/6NTac, Taconic Biosciences, age at launch 8 month, Source Names `RR-1_BSL_M1`..; OSD-489: C57BL/6J, Jackson Laboratory, 16 week, Source Names `RR1_BSL_M1`..; OSD-804: C57BL/6J, Jackson Laboratory, 16 week.
- GEO sample records: GSM4613959 (OSD-457): `strain: C57BL/6`, no substrain (`geo/GSM4613959.txt`); GSM7706822 (OSD-690): no strain field.

## What the original deposit and paper say
- MHU-3 paper (Suzuki et al., Commun Biol 2020, PMC7479603, methods): "Nrf2-KO (Nfe212tm1Ymk) and WT male mice in the C57BL/6J background were bred at Charles River Laboratories Japan for MHU3" (quoted via web fetch of the article).
- RR-1 had two cohorts on the same SpaceX-4 flight: the NASA validation cohort (ten 16-week female C57BL/6J, Jackson, 37 days, OSD-48/489/804 and others) and the CASIS cohort (ten 32-week female C57BL/6NTac, Taconic, dissected on orbit at 21/22 days, MuRF1 study, OSD-47). Source: published description of the two groups (Sci Rep 2020, doi 10.1038/s41598-020-58898-4; PMC9576569) via web search, and the OSD-47 description in the record itself ("RR-1 CASIS", "dissected on-orbit (21 or 22 days after launch)"). OSD-804 text: "16-week-old female C57BL/6J mice (Jackson Labs)... 37 days".

## Method
- Fields compared by `checks/b3_scan.py` (strain, animal source, age at launch across all rodent studies sharing Source Names).
- Substrain test: C57BL/6J carries a spontaneous deletion of Nnt exons 7-11 (Freeman 2006; not found in C57BL/6N substrains: JAX, Taconic technical notes via web search). `checks/c4_nnt_gene_level.py` and `c5_nnt_cpm_by_substrain.py`: gene-level Nnt counts do NOT separate substrains in the NASA tables (Nnt CPM is low and overlapping in 6J and 6N liver/kidney), so gene level is useless (documented negative result). Exon level: partial downloads (HTTP range, first 60-250 MB) of reads of thymus (Nnt expressed) from the NASA file server: three OSD-457 wild-type samples (GSM4614031, 33, 34; MHU3_FL03, FL05, FL06), controls of known substrain: 6J: RR-23 thymus (OSD-515, Jackson 6J) and RR-9 thymus (OSD-421, Jackson 6J), RR-23 liver (OSD-463); 6N: OSD-244 thymus (6NTac) and RRRM-2 kidney (OSD-771, 6NTac). Exact 27-mer matching (both strands, only k-mers unique to one exon) of the 17 exons of Ensembl Nnt-202 (ENSMUST00000099149, sequences fetched from rest.ensembl.org), `checks/c3_nnt_kmer.py`, `c3b_*`, `c3c_*`, pooled by `h1_nnt_stats.py`. Statistic: reads in exons 7-11 / (reads in exons 7-11 + reads in the 12 other exons), Fisher exact test between groups.

## Result
- MHU-3: CONFIRMED that two NASA records of the same 24 animals give different strains (OSD-457 6NCrl, OSD-690 6J). Which is right: see Nnt result below. The record OSD-457 contradicts itself (strain field 6NCrl vs its protocol text and the paper, 6J background).
- Substrain test, gene level (`checks/c5b_nnt_cpm_rsem.out`; RSEM counts, CPM excluding ERCC; median over samples). Nnt is expressed 3-6 times lower in 6J than in 6N in matched tissue (the truncated 6J transcript is less abundant): liver 6J 12.8 (OSD-463), 15.6 (OSD-242), 28.7 (OSD-48) vs 6N 107 (OSD-47, 6NTac), 112 (OSD-294, 6NCrl); kidney 6J 36.3 (OSD-513) vs 6NTac 177 (OSD-771); thymus 6J 13.4 (OSD-421), 21.3 (OSD-515) vs 6NTac 63.7 (OSD-244). OSD-457 wild-type: liver 57.9, kidney 40.4, thymus 41.0 (spleen 10.8); OSD-457 Nrf2-KO: liver 140, kidney 107, thymus 63, spleen 28. So the wild-type animals sit at the 6J end in kidney and between the two in liver and thymus, the knockout animals at the 6N end. Genotype may itself change Nnt expression (not known to me), so this does not give a substrain call. (An earlier gene-level attempt with the STAR count tables, `c5`, is invalid: STAR gene counts for Nnt in these tables are about 100 times lower than the RSEM/DESeq2 values, e.g. OSD-771 median 113 counts vs normalised 18,591; kept only as a documented dead end, `c6_nnt_sanity.out`.)
- Substrain test, exon level (`c3`, `c3b`, `c3c`, `c3d` + `h1`, `h2`): FAILED VALIDATION. In 6J controls the "deleted" exons 7-11 still collect reads: kidney (OSD-513, 785k reads) 7 reads in exons 7-11 vs 28 in the other exons (del fraction 0.20; 6NTac kidney 0.25); thymus 6J (OSD-515, OSD-421) 0.32 and 0.50 (6NTac thymus 0.30); only liver 6J behaves as expected (3 vs 47, 0.06). The depth available from partial downloads (0.3-6 million reads per sample, a few to a few hundred Nnt reads), the low abundance of Nnt in 6J, and unexplained background reads make the assay unable to separate 6J from 6N: error rate in positive controls 3 of 5 tissue/study groups wrong. OSD-457 results (thymus WT 3 samples: 69 reads in exons 7-11 vs 166 flank = 0.29; kidney WT 12 vs 19 = 0.39, KO 21 vs 56 = 0.27) are statistically indistinguishable from both the 6J and 6N controls (Fisher p 0.09-0.8, `h1_nnt_stats.out`, `h2_nnt_kidney_stats.out`). **I therefore cannot say from reads which substrain the MHU-3 animals are.**
- RR-1: NOT a strain conflict. OSD-47 and OSD-489/804 are different animal cohorts that happen to share Source Name stems (`RR-1_BSL_M1` vs `RR1_BSL_M1`); OSD-47 is 8 months (32 weeks), Taconic, 6NTac; OSD-489/804 are 16 weeks, Jackson, 6J (record fields internally consistent, and each agrees with its own description). The apparent conflict is produced by matching on name.

## Innocent explanations considered
- MHU-3: a different cohort in OSD-690 vs 457? Same Source Names and the same flight; OSD-690 (bone marrow) lists only a subset (12 WT + 12 KO ground/flight). Not different animals.
- Charles River nomenclature: C57BL/6NCrl is Charles River's name for the NIH-derived 6N line; C57BL/6J is the Jackson line; one cannot be a spelling variant of the other.
- RR-1: the shared name stem is the innocent explanation (naming collision between cohorts).

## Verdict
MHU-3: CONFIRMED as a conflict between two records of the same animals; CANNOT DETERMINE which is right from expression (see Result). On documents alone the C57BL/6J reading has more support (paper, OSD-457's own protocol text, OSD-690), but `C57BL/6NCrl` is Charles River's catalogue name for the N substrain and the Nnt abundance of the Nrf2-KO animals is 6N-like, so the question should go to the PI/JAXA. RR-1: NOT CONFIRMED (different cohorts, records correct). The RR-1 part should not go to NASA as a strain error. A smaller point for NASA: the same Source Name stem in OSD-47 and OSD-489/804 for different animals is confusing; a cohort tag (CASIS vs NASA validation) in Source Name would prevent it.

## Who appears to be wrong
MHU-3: one of the two NASA records (undetermined which); the PI's GEO deposit says only "C57BL/6", the paper says "C57BL/6J background", so the substrain field was filled in by NASA curators, differently in the two studies.

## Correction to request
Ask the PI team / JAXA (Charles River Japan supply record) for the exact substrain of the MHU-3 WT and Nrf2-KO mice. Until then NASA should make OSD-457 and OSD-690 agree and could record `C57BL/6` plus a comment, the substrain not being established by a primary source. If the paper is right (6J): OSD-457 `Characteristics[Strain]` (all 192 rows) C57BL/6NCrl -> C57BL/6J (this also matches OSD-457's own protocol text). If the N substrain is right: OSD-690 (24 rows) C57BL/6J -> C57BL/6NCrl. Do not report RR-1.

## Five-minute check
Open `s_OSD-457.txt` and `s_OSD-690.txt`, column `Characteristics[Strain]`, compare MHU3_GC03 rows; then read the protocol text in `i_Investigation.txt` of OSD-457 ("C57BL/6J background"). For RR-1 compare `Characteristics[Age at Launch]` (8 month vs 16 week) and `Animal Source` (Taconic vs Jackson) of OSD-47 and OSD-489.

## Confidence
MHU-3 conflict: high. Which substrain: low (undetermined). Would raise: deep (10 M+ reads) RNA-seq of a high-Nnt tissue from OSD-457/690 WT and KO animals plus same-depth 6J/6N controls, or a genomic PCR/vendor record.

## Scripts and outputs
`checks/b3_scan.py`, `c3_nnt_kmer.py`, `c3b_nnt_kmer_thymus.py`, `c3c_nnt_kmer_515thymus.py`, `c4_nnt_gene_level.py`, `c5_nnt_cpm_by_substrain.py`, `h1_nnt_stats.py` (+ .out); reads under `external/verification/v6_identifiers/nnt/reads/`; Ensembl exon sequences in `nnt/`.
