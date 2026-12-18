# x1 second (blind) check: recorded sex vs sex-gene expression, NASA OSDR

Checker x1, 2026-12-18. Live NASA service looked at 14:31 UTC (`checks/live_check.out`): for all 12 studies the sex fields on the live service are identical to the local copy of 17 Dec 2026 (nothing corrected yet). Method in every sheet: NASA's processed table, then the original deposit's raw files (raw reads from OSDR/ENA fastq, original CEL, Agilent feature files, Illumina probe summary), at least two independent sex markers (Xist plus Y genes), controls from the same platform, innocent explanations. Folders `v1_` to `v8_` were not opened.

## Verdicts

| id | study | verdict | samples | who appears wrong | correction in one line | confidence |
|---|---|---|---|---|---|---|
| X1-A | OSD-719 blood | CONFIRMED IN PART, different cause | processed columns 15, 16, 17 (M) female-like, 19, 20 (F) male-like; but raw reads of the files named for 16, 17, 19, 20 carry the RECORDED sex; read counts show 8 processed columns (16,17,18,19,20,22,23,24) hold other samples' data; only sample 15 is a genuine contradiction | NASA processing (sample-to-fastq association) for 8 columns; lab/record for sample 15 | re-associate processed columns (16->sample 18, 17->19, 18->20, 19->23, 20->24, 22->16, 23->17, 24->22) and recompute DE; ask lab about sample 15 (recorded Male, female) | high (observations), medium-high (permutation) |
| X1-B | OSD-539 donor cells | CONFIRMED | ADR4 = GSM6238903/904/905 male (Y reads, no XIST); data 4 M + 2 F donors | original deposit and paper (GEO says F, paper 3 + 3) | Sex F -> M for the 3 samples (donor 4), ask authors which donor | high |
| X1-C | OSD-516 | CONFIRMED | Source Name 79, 80 = Sample Name 367477, 367478: recorded Male/M2, female by XIST and absent Y (raw reads too) | NASA ISA record (lab sheet as deposited) | Sex M -> F, subject M2 -> F2 (paper Table 1 counts: M2 2, F2 2 in that cell, ISA has M2 4, F2 0) | high (sex), medium (donor F2) |
| X1-D | OSD-160 | CONFIRMED | GSM1499565 male-like in raw CEL (Y probes +1.3 to +1.8 log2, Xist absent); other 11 female | original deposit/lab (specimen); NASA agrees with paper | flag sample; ask authors which specimen it is | high |
| X1-E | OSD-148 | CONFIRMED IN PART | GSM1036010: Xist absent (z -3 to -9 vs 19 females) but Y not convincingly present; whole-array score in female range | undetermined (X0 or atypical sample) | note only, no value change | medium |
| X1-F | OSD-566 | CONFIRMED IN PART | sample 8 mixture confirmed (Xist 42 %, Y 41 %); sample 1 is not "probably male": Y 76 % of male, Xist 20 % of female, transcriptome 55 % male: a mixture too; barcodes exclude index hopping | laboratory (pooling/contamination), NASA label faithful | quality note, no value change | high |
| X1-G | OSD-949 | CONFIRMED IN PART | GSM7711944 Xist 149 counts (7.6 CPM, 1.7 % of female level; other males 0 to 23), Y at male level | nobody/minor technical leakage | none | high (small excess), low (origin) |
| X1-H | OSD-432 | CONFIRMED | no sex in NASA, GEO or paper; 20 female-like, 20 male-like arrays | metadata incomplete in deposit | add sex field or note (flagged inferred); list in osd432_calls.tsv | high |
| X1-I | OSD-202 M57, OSD-720 F38, OSD-881 F39 | CONFIRMED IN PART | all three: Xist male-level, no Y in processed and raw reads; not male; X0 female compatible | undetermined | note only; genotype | high (observation), low (error) |
| X1-J | OSD-152 | CONFIRMED | **40** of 50 arrays contradict (20 M-labelled female-like, 20 F-labelled male-like); GSM226033 is the single array separating 39 from 40 | original deposit (GEO GSE8917) | request donor/array records from the lab; note on study | high |

Claims whose verdict differs from the first checker: **X1-A** (cause: processed columns shifted, not reversed labels; only 15 is a true label problem), **X1-F** (sample 1 is a mixture, not male), **X1-E** (Xist-null but not male), **X1-I** (anomaly real, record error not shown), **X1-G** (true but trivially small), **X1-B/C** (confirmed, with extra evidence: paper counts for C).

## Error rate of the sex call
RNA-seq: all 3,590 NASA RNA-seq samples (`checks/all_rnaseq_sex.tsv`), 3,349 with a recorded sex: Y-gene CPM at least 10 and Xist below threshold = male; Xist above threshold and Y below 10 = female. Opposite calls 10 (0.3 %): OSD-516 x2, OSD-539 x3, OSD-719 x5 (all supported by both markers); 'none' 58 (neither marker, mostly females in low-Xist tissues; not male); 'mixed' 8. Raw reads (`checks/raw_controls_summary.out`): Y-gene k-mer reads were 0 in each of 18 control female files and 6 to 68 (5.4 or more per 200k reads) in each of 14 control male files, so Y reads separate the sexes without overlap at about 200k reads; Xist (blacklisted k-mers) gave 154 to 311 reads per 220k in female controls of OSD-566 and OSD-719 and 0 to 2 in male controls, but is too weak in heart and muscle to be used at that depth (hence 700k-read scans for OSD-720/881). Arrays: sign of Y minus XIST: 0 discordant in 14 other array studies (364 arrays), 2 of 248 in OSD-455. The whole-transcriptome male-fraction score works in adrenal (OSD-566: reference males 0.86 to 1.13 vs reference females -0.23 to 0.15) but is unusable in soleus (OSD-949) and weak in OSD-148 (females 0.16 +/- 0.35, males 0.86 +/- 0.43).

## NEW (beyond the brief)
1. OSD-719 (verified, details in X1-A): processed column names do not correspond to the raw files named in the runsheet for 8 of 12 samples; read-count match 0.3 % for the permutation vs 16 % for identity, all 8 sex patterns agree. NASA's QC table is internally inconsistent (rRNA % follows file names, read counts follow the permuted association). This is probably the most important item for NASA.
2. OSD-152: dose-response genes (p53 targets) follow the labelled dose in only 5 of 10 donor blocks; two blocks (6 h replicate 5, 24 h replicate 4) contain arrays of both sexes. So array-to-donor assignment is inconsistent, beyond sex labels (X1-J).
3. OSD-516: the ISA donor counts per condition differ from the paper's Table 1 by exactly the two mis-sexed samples (supports the F2 correction, X1-C).
4. Leads from the all-study screen, processed tables only, NOT verified with raw reads: OSD-240 `Mmus_BAL-TAL_DSKN_FLT_Rep8_F8` (recorded F; Xist 1203 CPM and Y 35.6 CPM: mixture), OSD-576 `RR23_R-TA_VIV_V1` (recorded M; Xist 270, Y 67: mixture), OSD-759 `MHU-8_ON_HGC_HGC07` (recorded M; Xist 21 vs other males at most 1.9; Y 278: minor female share), OSD-455 arrays GSM3537626 and GSM3537649 (recorded Male, gap Y minus Xist negative; not examined). OSD-783/784 'mixed' calls are an artefact of my human XIST threshold (other males there also show 5 to 9 CPM).

## Not settled
- X1-A: exact read counts of the raw files (1 to 1.8 GB each) were too slow to download here; the permutation rests on read-count estimates from four positions per file and on sex agreement. The GeneLab pipeline log would settle it.
- Origin of the mixtures (F, G), of Xist-null/Y-null animals (E, I): genotyping by the labs.
- Which donor of the OSD-539 paper table is the mis-sexed one.

## Files
Claim sheets: `claims/X1-A.md` to `X1-J.md`. Scripts with saved outputs: `checks/`. Large downloads: `external/verification/x1_sex_second_check/` (raw_cache about 1 GB of partial fastq, raw152 320 MB, CEL files, GEO files, papers, live JSON).
