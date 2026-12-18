# x2 second check: tissue-identity claims and their effect on NASA's results

Blind second check (first-check folders not opened, no earlier scripts reused, nobody contacted). Local data (downloaded 17 Dec 2026) compared with the live OSDR file list on 2026-12-18 13:26 UTC: every count, DE and sample table used here has the same size as the local copy (`checks/p0_live_check.out`); nothing changed. Method for Part 1: raw RSEM counts of named tissue-defining genes (CPM) against the study median/range, no mixture model; foreign fraction by simple per-gene ratio to pure-tissue references (validated by in-silico mixing: under-estimates by about 25%, spread +/-30%; 0.000 when nothing is mixed). Part 2: pydeseq2 re-implementation of NASA's DESeq2 step (all groups in one model).

## Claims table
| id | study | verdict | who is wrong | correction (one line) | confidence |
|---|---|---|---|---|---|
| X2-A | OSD-248 lung F3 / G6 / G9 | F3 CONFIRMED (liver ~50%); G6 CONFIRMED IN PART (lung ~15-21% of normal, lymphoid+fat+ liver ~20%); G9 CONFIRMED but minor (muscle ~7-8%, lung intact). NEW: G4 has no lung (Sftpc 4.7 vs 6,051 CPM) | dissection (lab); NASA carries unflagged | flag F3, G4, G6 (report); G9 note | high |
| X2-B | OSD-379 FI16/FI17/VI14; OSD-245 B8; OSD-236 M2 | CONFIRMED (muscle 6-18% by reference; B8 ~7%; M2 liver ~16%). The three named are not the worst in OSD-379 (NEW: GL5 ~46%, VL1 ~13%) | dissection (diaphragm carry-over for liver; liver in quad unexplained) | QC flag; report GL5, FI17, VL1, VI14, FI16, M2; B8 note | high (presence), medium (percent) |
| X2-C | OSD-274 M63, M41 liver; M34 heart | M63/M41 CONFIRMED (liver ~22%, my estimate higher than 13-15%); **M34 NOT CONFIRMED** (no cardiac-specific gene above background; typical profile) | lab handling for M63/M41; M34 claim is a model artefact (slow-muscle genes shared with heart) | flag M63, M41; nothing for M34 | high |
| X2-D | OSD-580 heart FY7 | CONFIRMED IN PART: highest globin (43% of usable reads) and lowest heart share of 78, but raw Hbb-bs is rank 3 and heart genes are present; 89% of the library is small RNA; not a label error | handling (blood retained in ISS-T carcass hearts) / library quality | optional QC note (also VIV_ISS-T_OLD_VO12, NEW) | high (numbers), medium (interpretation) |
| X2-E | OSD-759 optic nerve | CONFIRMED: 29/35 samples > 20% muscle reads (median 18-34% by reference), Myh13 100-500x limb muscle (eye muscle); retina of the same animals clean | dissection; description says pure nerve | note in study description/sample sheet; adjust for muscle in DE | high (presence), medium (percent) |
| X2-F | OSD-244, OSD-515 thymus | 244: CONFIRMED, the five are the five most thymocyte-depleted; 10 clear cases (T1) + 3 moderate; "eleven more" only with a lenient (60%-of-median) cut. 515: CONFIRMED IN PART (F7, F8 firm; F9 milder; V9 plausible; G7 and V7 borderline) | dissection; NASA unflagged | flag T1 samples | high (T1), medium (borderline) |
| X2-G | OSD-244 flight vs ground ~30 d | CONFIRMED IN PART: NASA publishes 5,027 (padj<0.05), my reproduction 5,573, 258 without the 2 named (22-51 without all depleted flight samples); the claim's 5,853 and 13 are not reproducible | not NASA arithmetic; inclusion of bad samples | re-run without T1 samples or caveat | high (direction), medium (counts) |
| X2-H | OSD-515 flight vs ground | CONFIRMED IN PART: NASA 3,947, mine 4,123 -> 368 without F7/F8/F9 (677 without the five); claim's 1,333 and 118 not reproducible | same | re-run without F7, F8, F9 or caveat | high / medium |
| X2-I | OSD-576 V1 | CONFIRMED IN PART: V1 is non-muscle (Myh4 0 vs 23,568 CPM); excluding it adds 1,900-2,500 genes (net +1,500 to +2,150); but 376-443 genes are lost in the vivarium contrasts and flight-vs-ground (not involving V1) gains +2,154 | lab/sample problem; all-groups model spreads it | re-run without V1 | high / medium |

## Where my verdict differs from what was claimed
- **X2-C M34 (heart): not confirmed.** Myh6 13.5 CPM vs median 11.8, Nppa 0, Myl7 0, Tnnt2 5.8 (max of others 5.6); whole-profile Spearman 0.985, typical. Delete from any report.
- **X2-D FY7 "mostly blood":** only after discarding the 89% small-RNA reads is globin 43% of the rest; on raw CPM blood is not extreme; heart genes are present. Not an identity error; do not report as wrong tissue.
- **X2-A G6:** "little lung" true (15-21% of normal) but there is also ~20% liver; **G9** is minor.
- **X2-G, X2-H numbers:** neither 5,853 nor 1,333 appears in NASA's tables at any of 14 threshold combinations (NASA: 5,027 and 3,947 at padj < 0.05). The excluded-sample counts depend on the model (244: 258 all-groups, 75 two-group; 515: 368 / 466); the claimed 13 and 118 are not reproduced but the direction (about -95% / -90%) is.
- **X2-I:** "removes none" is false in the two vivarium comparisons, and the unrelated flight-vs-ground contrast changes as much.
- **X2-F:** the claimant's 16 for OSD-244 needs a lenient threshold; the firm set is 10.
- Magnitudes in X2-B and X2-C depend on the reference tissue (6-18% vs 12-19%; liver 22% vs 13-15%).

## Reproduction of NASA's DE (Part 2 control)
Unaffected studies: OSD-211 (spleen): log2FC Pearson 0.98, significant counts 473 vs 468 in the one contrast with many hits (Jaccard 0.75); OSD-421 (thymus): Pearson 0.97, 1,340 vs 1,434 (Jaccard 0.73). Affected studies with all samples: Pearson 0.96-0.99, counts 4-14% above NASA's. Cause not removed: NASA's length offsets are not public.

## Cross-mission thymus
Agreement between OSD-244 and OSD-515 flight-vs-ground fold changes (Spearman 0.56; 609 shared significant genes with the same sign) disappears when the affected samples are removed from both (0.01-0.11; 0-1 genes). The two missions without affected samples (OSD-421, OSD-289) agree with each other (Spearman 0.31-0.34; 439 genes). OSD-515 keeps part of its signal without F7-F9 (96 of 100 shared significant genes agree in sign with OSD-421), chiefly thymocyte-proliferation genes; OSD-244 keeps nothing.

## NEW findings (each verified to the same standard)
1. OSD-248 `LNG_GC_ISS-T_Rep4_G4`: effectively no lung (Sftpc 342 reads, 4.7 CPM vs median 6,051; minimum of 58); liver ~27%, fat, B cells (X2-A).
2. OSD-379 `RR8_LVR_GC_LAR_YNG_GL5` ~46% skeletal muscle, `VIV_LAR_YNG_VL1` ~13%, `VIV_ISS-T_OLD_VI16` ~9.5%, `BSL_ISS-T_YNG_BI16` ~8%; 20 of 141 samples at >= 1% (X2-B).
3. OSD-580 `VIV_ISS-T_OLD_VO12` resembles FY7 (87.7% small RNA, heart-to-blood ratio 0.13); two samples in different groups carry the name suffix VO12 (`RRRM2_HRT_VIV_ISS-T_OLD_VO12` and `..._VIV_LAR_OLD_VO12`; their counts are different, Spearman 0.88): not shown to be an error.
4. OSD-759: four samples (FLT03, FLT04, FLT18, FLT21) have almost no myelin genes, i.e. essentially no optic nerve (X2-E).
5. NASA's DE for OSD-244 uses 54 of 57 libraries and OSD-515 25 of 30 (the dropped libraries are listed in `checks/p2_03_samples.out`); the reason for the omissions is not stated in the files I read; none of the problem samples was dropped. Not an error claim.
6. In OSD-244 four of the seven ~30-day flight samples dissected after return are thymocyte-depleted (F2, F4, F5, F8 LAR) and none of the eight ground samples is (X2-G).

## Could not settle
- The claimant's own lists (the "eleven" in OSD-244; method behind 5,853/13/1,333/118/2,800), so only counts under defined thresholds could be compared.
- Which organ a mis-dissected sample actually is, and whether the cause is dissection, tube mix-up or pooling (needs the depositors' records); I did not read the FASTQ files or the papers.
- The contribution of NASA's length offsets to the difference between my reproduction and NASA's counts (not public).
- Whether the thymocyte loss in flight samples is partly biological (documented thymic involution in flight); the heart/lung/liver/muscle component is not.

## Files
`BRIEF.md`, `claims/X2-A.md` ... `X2-I.md`, `de_consequences.csv` (34 rows: claim x scenario x model, with NASA's own counts), `checks/` (all scripts with `.out`; tables in `checks/out/`), per-gene DE results in `external/verification/x2_tissue_second_check/de/`.
