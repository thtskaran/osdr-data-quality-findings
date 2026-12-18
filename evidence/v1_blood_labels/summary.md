# v1 - blood biodosimetry labels (OSD-152, OSD-157, OSD-155): summary

Independent check, 18 Dec 2026. Live NASA service re-read the same day (meta JSON 11:16 UTC, visualization API 12:49 UTC): nothing corrected; live ISA zips and SampleTables are byte-identical to the 17 Dec local copies. Raw array files: all 50 of GSE8917 (OSD-152), 25 of the 48 h set of GSE44201 and 3 identity pairs, 6 of 95 of GSE23515 (OSD-155; NCBI throttled, the rest was verified from GEO's deposited values and NASA's table).

## 1. Verdicts

| id | study | verdict | who is wrong | correction in one line | confidence |
|---|---|---|---|---|---|
| V1-A | OSD-152 (and the 50 six/24 h arrays of OSD-157) | CONFIRMED: 40 of 50 arrays have recorded sex opposite to XIST/Y-gene expression | depositing lab's sample records (GEO GSE8917); copied by AE, paper counts, NASA | set Sex of the 40 arrays to the expression-derived sex (certain) and flag; donor ids need the lab's sheet | high |
| V1-B | OSD-152; OSD-157 | CONFIRMED for OSD-152 (20 of 50 dose labels unsupported; 6 of 10 labelled donors not monotone; 3 arrays labelled 0 Gy are 5-8 Gy-like, 4 labelled irradiated are control-like). OSD-157: CONFIRMED IN PART - true only for its 50 six/24 h arrays; its 48 h arrays are clean | same as V1-A | replace the 20 doses by `proposed_dose_gy` (4 arrays "5 or 8"); recompute DE tables | high (dose), medium (5 vs 8) |
| V1-C | OSD-155 | CONFIRMED: clean control (sex 95/95, dose monotone 24/24 donors, label-free reconstruction recovers 95/95) | nobody | none (one array, FSm6 2 Gy, absent in GEO as well) | high |
| V1-D | OSD-152 vs OSD-157 | CONFIRMED: 50/50 arrays identical (r = 1 to 1e-16; raw files identical; GEO says "Reanalysis of"); OSD-157 adds 25 48 h arrays | nobody (declared in GEO); missing cross-reference at NASA | add cross-reference and warn of non-independence | high |
| V1-E | deposit / paper | CONFIRMED IN PART: errors are in the original deposit, copied faithfully by NASA; the paper's dose classifier cannot have been run on the deposited dose labels (replication 38% vs 66% with reconstructed doses; paper 78%). Not true for sex: the paper's sex counts coincide with the deposit | depositing lab / GEO; not NASA's processing | lab supplies barcode-to-sample sheet; GEO GSE8917 and GSE44201 updated; NASA corrects after | high (location), low-medium (internal path) |

## 2. What is wrong, array by array (per-array evidence: `proposed_relabelling.csv`, `checks/09_raw152_per_array.csv`, `checks/23_per_array_dose_gene_evidence.csv`)

- Fifty arrays = ten donors x five doses (0, 0.5, 2, 5, 8 Gy), established from the raw headers: ten groups of five arrays hybridised together (consecutive barcodes, same scan day). Independent of that, expression-only clustering within gene-sex reproduces the same ten groups exactly (ARI 1.0). Each group is sex-homogeneous and contains exactly one control-like array (FDXR <= 8.83 log2 vs >= 10.66 in all 40 irradiated).
- Sex label contradicts gene sex: 40/50 (GSM225984-GSM226003, 226004-05, 226009-18, 226026-33). Dose label unsupported: 20/50. Deposited donor block mixes arrays of two or three different people: 7 arrays (and 20 sit in the four displaced blocks). Arrays with sex, dose and grouping all right: 5 (GSM226019-23). At least one of those three labels wrong: 45/50. Time label wrong for 6/50 (if group A = 6 h) or 44/50 (if group B = 6 h) - see 4.
- OSD-157: same 50 arrays, same errors; its 25 48 h arrays (lab's file names `a/b/X/Y/Z_<dose>Gy`) agree with expression (sex 25/25).

## 3. Structure of the mislabelling and reconstruction

- Deposit labels = a perfectly regular template (blocks of five: 0, 0.5, 2, 5, 8 Gy; first 25 = 6 h, last 25 = 24 h; one donor per block) laid over the arrays in ascending barcode order (GSM225984 ... GSM226033 ascend with barcode 251239149561 ... 251239152028).
- Physical sets: P1 = 984-88, P2 = 989-93, P3 = 994-98, P4 = 999-1003, P5 = 226006-10, P6 = {226011-14, 226025}, P7 = {226015-18, 226024}, P8 = 226019-23, P9 = {226004, 226005, 226026-28}, P10 = 226029-33 (GSM225xxx/226xxx). Template blocks 1, 2, 3, 4, 8, 10 coincide with a set; blocks 5, 6, 7, 9 do not (members with barcodes outside their set's run land in neighbouring blocks). Not a global shift, not random, not confined to one time.
- Within sets: dose labels are the true doses rotated by two (P5, P6) or one (P7); P9 irregular; P2 has two arrays swapped (GSM225990 <-> 225992). Where the template and a set coincide and the hybridisation order was ascending, dose labels are right (P1, P3, P4, P8, P10, apart from the 5/8 order).
- Reconstruction (label-free): sex from XIST/Y (50/50), donor groups (50/50; ARI 1.0 against the barcode sets), doses by three independent estimators (profile, rank index, a-priori gene score): 46 arrays agree on all three; the 4 disagreements are 5-vs-8 Gy within a donor (GSM225997/98, 226018, 226024) - reported as "5 or 8". Validation on OSD-155 with labels hidden: 95/95 arrays recovered; scrambling audits detect 24/24, 18/18, 20/20, 95/95 changed arrays with 0 false alarms. Honest limit: on the 48 h arrays the same pipeline gives donor ARI 0.81 and dose 15-20/25, so the dose step is weaker when donors have flat responses; for OSD-152 the grouping is also confirmed by the barcodes.
- **Not reconstructable from public data**: (i) which 5-array set is which labelled person (age, study subject): within a class (sex x time) there are 2-3 candidates (e.g. 6 h female: ages 20, 35, 36); (ii) the 5-vs-8 Gy order in 4 arrays; (iii) the orientation of time (4).

## 4. Time orientation: the one unresolved point

The ten sets form two groups of five donors, A = {P1, P2, P3, P4, P9} (gene sex F, M, F, M, M) and B = {P5, P6, P7, P8, P10} (F, F, F, M, M). Time-in-culture separates them (leave-one-set-out 100% on 40 arrays; stable with batch-robust genes), but which is 6 h?
- S (A = 6 h, as deposited): then every one of the 10 donor sexes is inverted in the deposit - exact complement of the gene sexes in barcode order within each time group (permutation probability 0.0096, found after looking). Paper's counts would then be inverted too.
- T (B = 6 h): then the deposit's time labels are swapped for 44 arrays and the gene sexes reproduce the paper's "6 h: 2 male 3 female; 24 h: 3 male 2 female" exactly with no sex inversion; supported by two external references (OSD-155 6 h controls resemble B, rho 0.55-0.82; the 48 h arrays resemble A, rho -0.59 to -0.82; probes selected at |t| > 6, 8, 10) and by neutrophil transcripts (lower in A).
- I lean to T (about 2 : 1) but this is not proven; a one-line answer from the laboratory (barcode sheet) settles it. `proposed_relabelling.csv` gives both time columns.

## 5. Are sex and dose one problem?

Mostly yes. Donor grouping, dose and (via the donor's attributes) time and sex all derive from the template being laid over a different hybridisation order; one relabelling of arrays to (donor set, dose) fixes grouping and dose, and the arrays' own sex is certain from expression. Under T that single positional problem explains sex as well (no inversion needed); under S there is a second, independent problem (all ten donor sexes inverted). Either way the relabelling needs the lab's sheet for donor ids (age) and, under S/T, for time.

## 6. What to do today, and who must change what

- Users: do not use sex, age, donor, time or dose labels of OSD-152 or of the 6 h/24 h arrays of OSD-157 as recorded. For analysis, use `proposed_relabelling.csv` (sex, donor set, dose are reliable; pool 5 and 8 Gy in four arrays; treat 6 h vs 24 h as unresolved or run both ways). Do not treat OSD-152 and OSD-157 as independent. For training/validation use OSD-155 and the 48 h arrays of OSD-157, which are clean.
- NASA: add a curation note and warnings now; after the laboratory confirms, correct sample metadata (Sex, age, Study Subject, dose, time) in OSD-152 and OSD-157, regenerate SampleTables, runsheets, differential expression and contrasts (computed on wrong groups), add the OSD-152/OSD-157 cross-reference.
- Depositing laboratory: send NASA/GEO the barcode-to-sample sheet; update GSE8917 and GSE44201; consider an erratum for sex/time donor counts.

## 7. NEW (verified, outside the brief)

- N1. The live `/osd/data/osd/meta/<n>` JSON of OSD-152, OSD-157 and OSD-155 gives no value for the numeric factor values (dose, time) of any sample (all 50/75/95 samples; the unit is present). The ISA zip and the visualization API do carry them. Minor interface defect (script 05).
- N2. Within OSD-157 the 24 h arrays are listed in the order 0, 2, 0.5, 5, 8 Gy (GSM1080624-28), a re-keying in 2013 that kept each array's dose label from GSE8917 (GEO relations) - so the dose errors were copied, not recomputed.
- N3. Median age of the ten deposited ages is 37, paper says 36 (unverified, trivial).
- N4. 48 h OSD-157 raw files contain only the FEATURES block (no barcode, no scan date).

## 8. Could not settle
Pre-2013 GEO record; time orientation (S vs T); donor identity (ages); 5 vs 8 Gy for four arrays; raw files for 89 of 95 OSD-155 arrays (GEO deposited values and NASA table used).

## 9. Files
claims/V1-A..E.md; proposed_relabelling.csv; checks/ (scripts + .out); external/verification/v1_blood_labels/ (GEO soft, raw 8917/44201/23515 subsets, AE, NASA live copies).
