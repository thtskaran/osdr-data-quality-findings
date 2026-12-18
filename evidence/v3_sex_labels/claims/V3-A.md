# V3-A  "Only OSD-152 has recorded sex contradicting its sex genes; everything else agrees"

## Claim as given
Across ~85 studies with a recorded sex and an expression table, only OSD-152 has samples whose recorded sex contradicts their sex genes.

## What I would see if it were false
Samples recorded male with female-pattern (high Xist, no Y genes) or recorded female with male-pattern (Y genes, no Xist) in studies other than OSD-152, supported by several independent marker genes, not by one probe.

## What NASA's record says today
- Live service, queried 2026-12-18 about 11:20-12:55 UTC: `https://osdr.nasa.gov/osdr/data/osd/meta/<n>` for 37 studies (all studies named in V3-A..E plus OSD-148, 825, 787, 689). The recorded sex of every sample (Characteristics[Sex] or Factor Value[Sex]) is identical to the local copy: 1,748 samples, 0 differences (`checks/21_live_sex.out`, `21_live_sex_379.out`; json in `external/verification/v3_sex_labels/live/`). Nothing has been corrected.
- Files API `https://osdr.nasa.gov/osdr/data/osd/files/<n>`: date_updated OSD-719 and OSD-566 = 2026-12-02, OSD-539 = 2026-04-24, OSD-516 = 2026-04-25, OSD-160 = 2024-08-01, OSD-240 = 2026-07-23 (epoch values converted by me).
- Important: "recorded sex" is held in two places. Characteristics[Sex] (most studies) and, in 33 studies, ONLY as Factor Value[Sex] (`checks/01b_isa_factor_sex.out`). `catalogue/samples.csv` reads only the characteristic. A count that starts from the catalogue misses the factor-only studies.

## What the original deposit and paper say
OSD-539: its own ISA text says the cartilage was made from "three male (ages 57-64) and three female (ages 59-64) donors" (marrow aspirates). OSD-719/566: the description says 24-week-old male and female C57BL/6J mice. For the other studies below the GEO series (OSD-160, OSD-148) carry no sex field that I could read (GEO returned HTTP 500 for the sample page at the time; not retried).

## Method (own, built from scratch; details `checks/03-12`, `16`, `24`)
RNA-seq (RSEM counts from the GeneLab tables, 138 studies, 4,085 sample columns): library-size CPM. Mouse markers: Xist (female); Ddx3y, Eif2s3y, Kdm5d, Uty (Y-linked, expressed in nearly all somatic tissues; the four are mean-averaged as log2(CPM+1)). Human: XIST; DDX3Y, KDM5D, UTY, RPS4Y1, EIF1AY, ZFY. Rat: Ensembl rat annotation has no Xist, so the rat call uses the Y genes only. Thresholds come from the pooled score histograms (`04_rnaseq_wide.out`): mouse Y-score is bimodal with an almost empty gap (2,325 of 3,557 samples below 0.5; 12 samples between 0.5 and 3.0; the rest 3.0-6.5); valley 2.17, "high" >= 2.92, "low" <= 1.42 (Gaussian-KDE valley, +-0.75 log2 band). Xist valley 3.53 (low <= 2.78, high >= 4.28). Human: Y valley 2.66, XIST valley 2.76. A sample is: female = Y low and Xist high; male = Y high and Xist low; mixed = both high; no_signal = both low; ambiguous otherwise.
Microarrays (GeneLab normalized tables, 53 studies; GEO series matrices for 22 more): per-array percentile rank of every marker probe among all probes (platform independent). The Xist axis is bimodal on every chip (low <= 0.55, high >= 0.85). Y probes are accepted only if, inside their chip group, they separate "Xist-low" from "Xist-high" samples with AUC >= 0.97 (recorded sex NOT used; `11_array_xist_axis.out`); groups with no contrast, or no validated Y probes, are called on Xist alone and are labelled "weak". Y threshold = midpoint of the two 1-D k-means centres of the group.
Cases where the method cannot work and what I did: single-sex studies (no within-study contrast; I call against absolute thresholds, so they are still testable); cell lines/tumours (flagged, not counted as errors); rat arrays (only one Y probe, no Xist: undeterminable; OSD-271 would otherwise give 19 false "males"); OSD-972 (mouse whole-blood Agilent array: the Xist probe is in the same mid range for all 48 samples: undeterminable); two-colour ratio arrays (OSD-51, 340 recorded females: no Y probes validated: undeterminable); pooled samples (OSD-50: all four show BOTH Xist and Y high; sex "Not Available", consistent with pooled marrow from both sexes).
Error rate: no ground truth exists, so I use agreement in studies with both sexes recorded and an independent platform: OSD-155 (human Agilent, 47 F + 48 M) 95/95 agree; OSD-720 59/60 (+1 atypical), OSD-825 40/40, OSD-881 75/76 (+1 atypical), OSD-949 29/30 (+1 undeterminable), OSD-787 8/8, OSD-689 12/12. RNA-seq (119 studies with a recorded sex): 3,681 definite agreements and 10 definite contradictions, all 10 in the three studies where sex is a Factor Value (OSD-719, 539, 516); no contradiction in any of the studies with Characteristics[Sex]. The 12 contradictions outside OSD-152 each rest on 4-7 independent genes pointing the same way (tables below), so the false-call rate of the RNA-seq method is below roughly 1 in 3,700 (0 unexplained contradictions); for arrays I only claim it where probes were validated (OSD-148, OSD-160, OSD-152, OSD-155).

## Result
Table `../scan_by_study.csv`; per sample `../sex_calls.csv` (6,435 sample rows, 214 studies; 5,035 samples in 154 studies have a recorded sex).
Status counts for the 5,035: agree 4,132; weak agree (single axis) 387; undeterminable 420; DISAGREE (definite) 51; atypical pattern (both markers low or both high) 45.
Definite disagreements by study: OSD-152 39 of 50 (19 recorded female look male, 20 recorded male look female, 9 agree, 2 undeterminable; the separate checker's study); and outside OSD-152, **12 samples in five further studies**:
| study | sample (ISA name) | recorded | by genes | evidence |
|---|---|---|---|---|
| OSD-719 (mouse blood, RNA-seq; Factor Value[Sex]) | 15, 16, 17 | male | female | Xist 1765, 1540, 110 CPM; Ddx3y/Eif2s3y/Kdm5d/Uty all 0.00 |
| OSD-719 | 19, 20 | female | male | Xist 0.21, 0.20; Ddx3y 29.1/20.8, Eif2s3y 28.5/22.8, Kdm5d 25.3/19.0, Uty 37.5/32.8 CPM |
| OSD-539 (human cartilage; Factor Value[Sex]) | GSM6238903/4/5 (ScADR4a,b,c) | female | male | XIST 0.0-0.2 CPM; DDX3Y 98-149, KDM5D 28-35, UTY 16-17, RPS4Y1 188-213, EIF1AY 16-22, ZFY 9-17 |
| OSD-516 (human kidney chip; Factor Value[Sex]) | 367477, 367478 (source 79, 80) | male | female | XIST 23.3 and 14.2 CPM; RPS4Y1 0.08/0.10, all other Y genes 0 |
| OSD-160 (mouse 4T1 tumours, microarray) | GSM1499565 (shamIR_IsoCTRL_Rep1) | female | male | Ddx3y probe 1426438_at 8.90 log2 vs 3.13-3.66 in the other 11; Eif2s3y 8.22 vs 3.35-3.62; Uty 6.63 vs 3.68-3.92; Kdm5d 6.26 vs 3.27-3.68; Xist 3.70 vs 8.55-9.46 (probe 1427262_at), 6.36 vs 10.85-11.86 (1436936_s_at). Whole-array correlation with the other tumours 0.985 (they correlate 0.986 with each other): same tissue type |
| OSD-148 (mouse, Illumina, Factor Value[Sex]) | GSM1036010 (5355441026_B) | female | male | Y rank 0.76 (validated Y probes; the 21 recorded males 0.87-0.92, females <= 0.57), Xist rank 0.45 (females >= 0.89). Medium confidence: one sample, Y not at full male level |
Plus atypical (mixed) samples in recorded-sex studies (see V3-C and summary): OSD-566 sample 1 (recorded female, male-level Y genes plus Xist 203 CPM) and sample 8 (recorded male, Y at 71% of male level plus Xist 421 CPM); OSD-576 RR23_R-TA_VIV_V1.
The ~85 in the claim: my count of studies with a recorded sex AND a usable table is 154 (RNA-seq 119, GeneLab-processed arrays 22, GEO-derived arrays 13; some studies have two kinds), because I counted factor-recorded sex and GEO-derived tables.

## Innocent explanations considered
- Wrong marker or cross-hybridising probe: no, each case has >= 4 Y genes (RNA-seq) or validated probes, plus Xist, concordant. Where probes were not validated (rat OSD-271, many Agilent/Illumina chips) I did not count them.
- Mapping error of sample names (mine): names were mapped via ISA sample names and runsheet 'Original Sample Name'; 0 unmatched. For OSD-719/516 the expression-table column and the ISA row carry the same numeric name (15, 16, ..., 367477) so a mapping slip is unlikely; but a swap of IDs inside NASA's/the lab's tables cannot be excluded.
- Biology: a female cannot have DDX3Y/KDM5D/RPS4Y1 reads at male level, and a male cannot lack every Y gene. OSD-516 79/80 are the weakest RNA-seq case: XIST is only 14-23 CPM (lower than the other female cells of that study, which have higher values) but all Y genes are zero while the study's males have them, so female or Y-less cells; a male label is still unlikely to be right.
- Intended re-use, QC exclusion, detection limit: not applicable (Y genes absent/present at 20-150 CPM, far from the detection limit).
- A donor-level error (OSD-539) vs per-sample error: all three replicates of ADR4 are male, so it is the donor, not the replicate.

## Verdict
**NOT CONFIRMED.** OSD-152 is the largest case but not the only one: five further studies contain 12 samples whose recorded sex contradicts their sex genes (OSD-719 5, OSD-539 3, OSD-516 2, OSD-160 1, OSD-148 1), the last with medium confidence. Two further studies carry mixed (admixture-type) samples inconsistent with the recorded sex (OSD-566, OSD-576).

## Who appears to be wrong
OSD-539, OSD-719, OSD-516: NASA's record (or the deposit it copied): sex is a Factor Value that disagrees with the data; cannot tell if the lab's sheet or a sample swap is at fault. OSD-160 and OSD-148: the original GEO deposit (GSM sample) or the lab (swapped / wrong-sex tumour), copied into NASA's record unchanged.

## Correction to request
- OSD-719 (`s_OSD-719.txt`, Factor Value[Sex]): samples 15, 16, 17: male -> female; samples 19, 20: female -> male (or: ask the authors, since these are blood from irradiated mice and the same experiment's adrenal study OSD-566 has its own two discrepancies; an ID swap between the two studies cannot be excluded).
- OSD-539 (`s_OSD-539.txt`): ScADR4a/b/c Factor Value[Sex] female -> male, or flag "donor sex contradicts gene expression; paper states 3 male + 3 female donors" (data give 4 male + 2 female).
- OSD-516: samples 79 and 80 male -> female, or flag.
- OSD-160 GSM1499565 and OSD-148 GSM1036010: add a curator note "expression shows opposite sex; recorded sex possibly wrong"; the value cannot be corrected from public data (the lab must say which animal it was).

## Five-minute check
OSD-719: open `GLDS-641_rna_seq_Normalized_Counts_GLbulkRNAseq.csv` in a spreadsheet; find the rows for Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045); look at columns 15-20. Columns 15, 16, 17: Xist large, Ddx3y zero. Columns 19, 20: Xist ~0, Ddx3y large. Compare with the Factor Value[Sex] column of `s_OSD-719.txt`.
OSD-539: in the counts file find XIST (ENSG00000229807) and RPS4Y1 (ENSG00000129824): columns ScADR4a-c have RPS4Y1 ~200 and XIST ~0; ScADR5/6 the reverse; `s_OSD-539.txt` says ScADR4 = female.

## Confidence
High for OSD-719, OSD-539, OSD-516, OSD-160 (>= 4 concordant genes, effect sizes 20-200x). Medium for OSD-148 (one sample, partial Y signal). What would raise it: author sample sheets, or the raw CEL/FASTQ for those samples.

## Scripts and outputs
`checks/01b_isa_factor_sex.*`, `03`-`06`, `07`-`13`, `16a-c`, `22`, `24`, `25`; `../sex_calls.csv`, `../scan_by_study.csv`; live comparison `checks/21_live_sex.out`.
