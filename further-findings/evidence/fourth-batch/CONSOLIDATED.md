# Consolidated verification of the fourth batch (A01-A18, R01-R13) and the fifth leads (V1-V4)

Compiled 19 December 2026 from three sets of work: the first check of the repository-wide audit (`README.md`, `register.csv`, `verdicts.csv`, `claims/A01-A18`, `claims/R01-R13`, `checks/`), a blind second check of seven of its findings (`../fourth-batch-x8/`, claims E1-E7) and four leftover leads verified once (`../fifth-batch/`, claims V1-V4). The second check did not see the first check's work. Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Form follows `../third-batch/CONSOLIDATED.md`. Table of every candidate: `consolidated.csv` (same folder). Paths are relative to `fourth-batch/` unless they start with `../`. The work was done with Argus (argus.obvix.io), an AI-assisted research tool, under the written protocol. The scripts and outputs for this document are in `consolidation/checks/` (`r1_osd720_825.py`, `r2_osd61_455_871.py`, `r3_neither_samples.py`, `make_csv.py`, each with its `.out`); they read NASA's local copy of 17 December and the archive tables the checks already fetched; no new requests were made to outside services.

Tier: 1 = changes which group or condition a sample belongs to, or a processed result built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. The tiers below are applied by me under that definition. Where I changed a check's tier, section (vii) says so and why. The second check called all seven of its claims tier 1 by a definition of its own ("decided from archive records or raw data, row-exact, and repeatable by a curator"); that is not the standard and is not used. Where a candidate has a second check, FINAL is CONFIRMED only if both confirm. Where it has none, the table says "single check".

Mapping of the second check's sheets: E1 = A02 (OSD-61); E2 = A03 (OSD-29); E3 = A05 (OSD-720); E4 = A07 (OSD-871); E5 = A06 (OSD-825); E6 = A04 (OSD-455); E7 = A09 (OSD-391). V3 (OSD-720) is a third, independent route to the A05 fault and was not written with A05 in view.

## (i) Totals

35 candidates: A01-A18 (18), R01-R13 (13), V1-V4 (4).

| Final verdict | Tier 1 | Tier 2 | Tier 3 | Not given | Total |
|---|---|---|---|---|---|
| CONFIRMED | 7 | 6 | 6 | 0 | 19 |
| CONFIRMED IN PART | 1 | 1 | 1 | 0 | 3 |
| KNOWN (re-found, not counted: R01-R07) | - | - | - | 7 | 7 |
| NOT CONFIRMED (false alarms R08-R13) | - | - | - | 6 | 6 |
| All | | | | | 35 |

Notes on the counts.
- Tier 1 CONFIRMED (7): A01 (OSD-3, already T01 of the third batch: not new), and A02 OSD-61, A03 OSD-29, A04 OSD-455, A05 OSD-720, A06 OSD-825, A07 OSD-871 (six new). The one tier-1 CONFIRMED IN PART is V3 (OSD-720): it is the A05 fault seen from another side and is counted once, under A05. New tier-1 findings of this batch: six, in six studies. Because OSD-720 and OSD-825 share one mapping error, they count as two studies and one fault.
- Tier 2 CONFIRMED (6): A09 OSD-391, A10 OSD-36, A13 OSD-572, A14 OSD-683, A15 OSD-272, V1 OSD-379. V1 extends report finding B2 (five of its twenty samples were named there).
- Tier 3 CONFIRMED (6): A08 OSD-288, A11 OSD-137, A12 OSD-457, A16 OSD-296, A17 OSD-900, A18 OSD-434.
- CONFIRMED IN PART (3): V2 OSD-48 (tier 2), V3 OSD-720 (tier 1, counted under A05), V4 RR-6 animal G9 (tier 3; a true observation, no error in the record).
- Second checks exist for 7 of the 18 A candidates (A02, A03, A04, A05, A06, A07, A09), and all seven confirm. V1, V2, V4 are single checks; V3 and A05 confirm each other.
- No candidate is ALREADY CORRECTED. Every confirmed hit was re-fetched live on 19 December (ISA files and run sheets of 24 studies, `checks/live_check*.out`; the second check re-read OSD-61, 29, 720, 871, 825, 455, 391; the fifth leads read the file lists of OSD-379, 48, 720 at 13:53 UTC): the live copy equals the 17 December copy, with NASA's date_updated stamps unchanged (OSD-61 2024-07-20; OSD-29 2024-08-09; OSD-720 2026-04-23; OSD-871 2025-09-09; OSD-825 2026-04-22; OSD-455 2024-11-12; OSD-391 2021-12-30).
- New to the report of 18 December: all of A02-A18 and V1-V3 except where stated: OSD-379 (V1) extends B2; OSD-455 (A04) is of the class of report A7 (OSD-418); OSD-61, 29 are of the class of third-batch T01.
- Studies with a new confirmed finding in this batch: 18 (OSD-61, 29, 455, 720, 825, 871, 288, 391, 36, 137, 457, 572, 683, 272, 296, 900, 434, 379), of which 6 at tier 1.

### The audit's denominators (A01-A18 and R-items; from `README.md` and `checks/`)

All 650 studies were read from the local copy; 646 have an assay table (4 have none).

| Check | Applied to | Hits | False alarms and other non-errors |
|---|---|---|---|
| A: accessions and sample keys, sample table against assay table | 646 studies; 313 carry an accession in either table; 276 have a same-family accession on both sides (8,614 rows compared); 549 had checkable sample keys | accession: 5 studies, 47 rows (OSD-3, 29, 288, 361, 793); sample key: 8 studies, 42 rows (OSD-3, 29, 36, 61, 137, 572, 683, 970); foreign-accession extras in 5 (OSD-157, 205, 434, 455, 457) | OSD-793 (different libraries), OSD-361 (placeholder), OSD-157 (platform sample appended) |
| B: sample name against file-name tokens | 618 studies with file names; 373 with at least 3 testable rows | 61 studies with any mismatch, 37 with half or more | nearly all naming conventions; real ones were found already by A (OSD-61, 683) |
| C: run sheet against ISA | 269 run sheets in 259 studies (7,347 rows); 16 run sheets (10 studies, 525 rows) use renamed sample names and could not be joined | source name 4 studies; files 2 (OSD-418, 719: known); factor values 6 (OSD-272, 296 real; 223, 253, 331 conventions; 245 known) | unit and wording differences; about 830 file-name rows renamed by NASA in 45 run sheets |
| D: processed tables against ISA | 231 SampleTables in 222 studies; 1,008 processed tables by header | 23 SampleTables with different column sets; 3 studies with a group missing an ISA value (OSD-272 real; 245 known; 214 wording) | technical-replicate columns, other designs, naming |
| E: order artefacts | 842 assay files (at least 5 rows) in 612 studies | 39 files flagged; OSD-3, 29, 288 only with order below 0.9 | reversed row order with correct attachment; conventions |
| F: duplicates | 650 studies; 372 with md5 lists | 107 studies one raw file on several samples; 19 one accession on several samples; 32 an animal tag across groups; 6 identical checksums under different names | bundled archives, two-colour arrays, pooled runs, processed rRNA-removed copies equal to unfiltered tables (not errors). Real hits among them: OSD-572, 683 |
| Archive comparison, GEO | 197 GEO series; 6,412 archive accessions in 237 studies; 5,124 informative (fit score at least 0.15) | OSD-3 (18 of 18), OSD-29 (3), OSD-36, OSD-288 and others | bare-accession sample names make the text uninformative: flags in OSD-1012, 722, 350, 972, 354, 990, 73, 136, 428, 993, 228, 519, 71, 295 were not followed up as errors |
| Archive comparison, BioSample | 25 studies with BioSample accessions (NCBI for SAMN; EBI BioSamples for SAMD, SAMEA) | OSD-288, 289 | NCBI efetch returned wrong records for SAMD, so EBI was used |
| ENA run-to-sample map | 14 studies, 506 rows | OSD-391 (46 rows) | none |
| Read counts, NASA QC against archive | 50 studies, 1,307 samples | 29 samples equal another sample's run (OSD-720 6 visible, OSD-825 10, OSD-871 13) | 6 equal neither: this was re-run (`consolidation/checks/r3_neither_samples.out`): 3 are OSD-720 GSM8394937, GSM8394971 and OSD-825 GSM8394936, whose partner run lies outside the study (explained, they are real hits); 3 are not explained (OSD-96 one sample, OSD-322 two samples), see (vi) |
| Label-free tests | OSD-455, 900, 719, 61, 29 | OSD-455 (identical columns); the others give no separation | OSD-61 genotype and OSD-29 osteo-induction markers cannot separate their groups |
| Live check | 24 studies | none changed since 17 Dec | |

Positive controls: OSD-3 was found by checks A, E and the archive comparison (18 of 18 rows). Known attachment errors re-found by the checks: OSD-3, 719, 418, 970, 205 (5 of 5). Known label errors OSD-289 and OSD-532 were found only by reading the archive records by eye (R05, R06); see (viii).

## (ii) Confirmed, tier 1: new findings (6)

All six have a second check (and OSD-720 a third). Each fault is in NASA's assay table or run sheet (the file or run that the table links to a sample name is another sample's) and the processed tables built from the run sheet inherit it. OSD-3 (A01) is the positive control and is described in `../third-batch/CONSOLIDATED.md` item T01.

### A02. OSD-61 (mouse skin, 6 arrays, E-MTAB-2871): every array is attached to another sample

1. **What the record says.** `s_OSD-61.txt` names each sample by the depositor's name (Source Name); `a_OSD-61_transcription-profiling_dna-microarray.txt` and `GLDS-61_array_microarray_v0_runsheet.csv` attach to the same sample a different extract and CEL file. Run sheet row 1: Sample `..._PTN-OSF1_FLT_Rep1`, Source Name "Flight Tg2", file `GLDS-61_microarray_Ground_t1_tail.CEL`. The SampleTable groups, the normalised tables and the contrasts follow the run sheet.
2. **What it should say.** Each sample with the file its own Source Name names (computed in `consolidation/checks/r2_osd61_455_871.out`):

| Sample (Mmus_C57-10J_SKN_...) | Source Name | NASA attaches | Should attach | Flight/ground | Genotype |
|---|---|---|---|---|---|
| PTN-OSF1_FLT_Rep1 | Flight Tg2 | Ground_t1_tail.CEL | Flight_t2_tail.CEL | wrong | right |
| PTN-OSF1_FLT_Rep2 | Flight Tg1 | Ground_t2_tail.CEL | Flight_t1_tail.CEL | wrong | right |
| WT_FLT_Rep1 | Flight WT3 | Flight_t2_tail.CEL | Flight_t3_tail.CEL | right | wrong (transgenic array under a WT label) |
| PTN-OSF1_GC_Rep1 | Ground Tg1 | Flight_t1_tail.CEL | Ground_t1_tail.CEL | wrong | right |
| PTN-OSF1_GC_Rep2 | Ground Tg2 | Ground_t3_tail.CEL | Ground_t2_tail.CEL | right | wrong (WT array under a transgenic label) |
| WT_GC_Rep1 | Ground WT3 | Flight_t3_tail.CEL | Ground_t3_tail.CEL | wrong | right |

3. **How we know.** NASA's own two tables contradict each other (a flight transgenic sample cannot have a "Ground Tg1" extract). The depositors' SDRF in ArrayExpress E-MTAB-2871 (second check) has source, extract and file identical for every sample (Ground Tg1 = Ground_t1_tail.CEL, and so on). The six raw CEL files carry the laboratory's own experiment names inside (Flight_t1_tail, Flight_t2_tail, Flight_wt_tail for the file Flight_t3, Ground_t1_tail, Ground_t2_tail, Ground_wt_tail for Ground_t3). NASA's processed probe columns match the CEL file the run sheet names at Spearman rho 1.0000 (next best 0.96), so the processed values were computed with the wrong attachment. Label-free: the three arrays named Flight_* are the tightest of all 20 possible triples (mean r 0.968, next 0.905); NASA's "flight" triple is not tight (0.788). Genotype has no expression test (the transgene is not expressed in skin, the authors say; Ptn probes do not separate Tg from WT), so the genotype half rests on the deposit and the file names. Sheets: `claims/A02.md`, `../fourth-batch-x8/claims/E1.md`.
4. **How many.** 6 of 6 arrays attached to another sample's array. Flight/ground wrong in 4 (rows 1, 2, 4, 6 of the table); genotype wrong in the other 2 (rows 3, 5); no row has both.
5. **What it does to an analysis.** Every group of NASA's design holds one or two arrays, and each group is built on the wrong attachment: NASA's flight-against-ground contrast compares {Ground_t1, Ground_t2, Flight_t2} with {Flight_t1, Ground_t3, Flight_t3}; the genotype contrast compares {Ground_t1, Ground_t2, Flight_t1, Ground_t3} with {Flight_t2, Flight_t3}. Neither is the contrast the factor labels say. Who is wrong: NASA's assay table, carried into the run sheet and every processed table. The `s_` table and the deposit are right.

Five-minute check: open the run sheet; row 1 has Source Name "Flight Tg2" and file `Ground_t1_tail.CEL`. Open the ArrayExpress E-MTAB-2871 SDRF: "Flight Tg2" is `Flight_t2_tail.CEL`.

How it was found: check A (sample key): the sample table and assay table disagree in 6 of 6 rows.

### A03. OSD-29 (mouse bone-marrow stromal cells, GSE17696): three arrays rotated among three sample names

1. **What the record says.** In the assay table and run sheet, `Mmus_C57-6CR_BMSC_FLT_1G_os-ind` (Source GSM424838) has file GSM424841; `..._GC_not-ind` (Source GSM424841) has GSM424843; `..._GC_os-ind` (Source GSM424843) has GSM424838. The other five rows agree.
2. **What it should say.**

| Sample | Source (= GEO title) | NASA attaches | Should attach |
|---|---|---|---|
| FLT_1G_os-ind (flight, 1g centrifuge, osteo-induced) | GSM424838 (BOI-FC) | GSM424841.CEL | GSM424838.CEL |
| GC_not-ind (ground, not induced) | GSM424841 (BMSC-GC) | GSM424843.CEL | GSM424841.CEL |
| GC_os-ind (ground, osteo-induced) | GSM424843 (BOI-GC) | GSM424838.CEL | GSM424843.CEL |

3. **How we know.** GEO's sample records for the three GSM numbers (titles BOI-FC, BMSC-GC, BOI-GC; osteo-induced yes/no; flight or ground) agree with NASA's `s_` table and not with the attached files. The second check compared every column of NASA's processed table with GEO's series matrix (35,556 probe sets): each column equals exactly one GSM at rho 1.000, and in these three rows it is the attached GSM, not the sample's own. Hardware batch behaves as GEO says (GSM424838 correlates best with the other flight-hardware arrays, 0.973 to 0.983; the two ground arrays with the ground arrays, 0.989 and 0.990). Osteo-induction markers are noisy and were not used. Sheets: `claims/A03.md`, `../fourth-batch-x8/claims/E2.md`.
4. **How many.** 3 of 8 arrays (one array per group, so 3 of 8 groups).
5. **What it does to an analysis.** NASA's "ground os-ind" column is the flight-centrifuge osteo array, its "ground not-ind" column is the ground osteo array, and its "flight 1G os-ind" column is the ground non-induced array. The 1g-centrifuge against microgravity contrast, the study's purpose, uses a ground array. Who is wrong: NASA's assay table and run sheet; GEO is right.

Five-minute check: open GEO GSM424838 (BOI-FC, osteo-induced, flight control); open the run sheet row for `FLT_1G_os-ind`: it lists GSM424841, which GEO shows as BMSC-GC (not induced, ground control).

How it was found: check A (accession): 3 of 8 rows disagree between the two tables (offsets -5, +2, +3).

### A04. OSD-455 (mouse blood, Agilent arrays, GSE124612, 248 samples): two processed columns are exact copies of a neighbour's

1. **What the record says.** The run sheet and assay table give GSM3537693 the file `GSM3537692_S_252665510220_..._1_3_2D_3Gy_9_.txt.gz` and GSM3537708 the file `GSM3537707_S_252665510284_..._1_3_2D_10Gy_14_.txt.gz`. These two file names each occur twice in the 248-row run sheet; no other does. In `GLDS-455_array_normalized_expression_GLmicroarray.csv` (44,397 rows) column GSM3537693 equals column GSM3537692 and column GSM3537708 equals GSM3537707 in every row (maximum absolute difference 0); no other pair of the 248 columns is closer than r 0.9966.
2. **What it should say.** GSM3537693 with `GLDS-455_microarray_GSM3537693_S_252665510220_S01_GE1_107_Sep09_1_4_2D_3Gy_11_.txt.gz` and GSM3537708 with `GLDS-455_microarray_GSM3537708_S_252665510191_S01_GE1_107_Sep09_1_1_3D_10Gy_5_.txt.gz`: their own files, which are on NASA's file list and unused.
3. **How we know.** GEO has separate records, barcodes and scan dates for each GSM; the raw files differ (per-probe correlation 0.943 and 0.839); NASA's duplicated columns correlate best with the lower-numbered neighbour's raw file (0.976 against 0.926; 0.938 against 0.827), so the neighbour was duplicated and the other sample's data are absent. Sheets: `claims/A04.md`, `../fourth-batch-x8/claims/E6.md`.
4. **How many.** 2 of 248 samples. By NASA's SampleTable (the check of this consolidation, `consolidation/checks/r2_osd61_455_871.out`): GSM3537693 and GSM3537692 are both in "Cesium-137 gamma radiation & 3 gray & 2 day" (same group, one array counted twice); GSM3537708 is in "10 gray & 3 day" and holds the data of GSM3537707 ("10 gray & 2 day"), so it crosses a group.
5. **What it does to an analysis.** The Day 2, 3 Gy group has one independent array fewer and its variance is understated; the Day 3, 10 Gy group contains one array that belongs to Day 2, and Day 2, 10 Gy has a duplicate. Who is wrong: NASA's run sheet and assay table (wrong file for two samples); GEO is right.

Five-minute check: in the processed table subtract column GSM3537693 from GSM3537692 (all zero) and GSM3537708 from GSM3537707 (all zero); in the run sheet filter "Array Data File Name" for GSM3537692: two rows.

How it was found: label-free comparison of columns after check A flagged a foreign accession in the assay table. Tier 1 rests on GSM3537708 (section vii).

### A05. OSD-720 (mouse left ventricle, radiation, GSE272168): 8 of 60 samples are linked to another animal's sequencing run

1. **What the record says.** In `GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv` and the assay table (read1/read2 paths, 60 of 60 identical), each GSM is linked to an archive sample (SRS) as if SRS numbers followed GSM order one by one (SRS = GSM + 13,589,571). For 52 rows this is right. For 8 the archive's own sample alias says the SRS is another animal's.
2. **What it should say** (the archive's SRS for each GSM; computed in `consolidation/checks/r1_osd720_825.out`):

| GSM | Animal | NASA's SRS | SRS the archive gives that GSM | NASA's SRS is the run of | Same NASA group? |
|---|---|---|---|---|---|
| GSM8394930 | M9 | SRS21984501 | SRS21984502 | GSM8394931 (M10) | yes (male sham 440 d) |
| GSM8394931 | M10 | SRS21984502 | SRS21984501 | GSM8394930 (M9) | yes |
| GSM8394937 | M16 | SRS21984508 | SRS21984507 | GSM8394936 (M15) | NO: M15 is a sham, Western-diet male, not in OSD-720 (in OSD-825); M16 is in "male cesium-137 gamma 440 day" |
| GSM8394971 | F10 | SRS21984542 | SRS21984543 | GSM8394972 (F11) | NO: F11 is a Western-diet female, not in OSD-720 (in OSD-825); F10 is in "female sham 440 day" |
| GSM8394989 | F28 | SRS21984560 | SRS21984561 | GSM8394990 (F29) | yes (female sham 550 d) |
| GSM8394990 | F29 | SRS21984561 | SRS21984560 | GSM8394989 (F28) | yes |
| GSM8394998 | F37 | SRS21984569 | SRS21984570 | GSM8394999 (F38) | yes (female gamma 550 d) |
| GSM8394999 | F38 | SRS21984570 | SRS21984569 | GSM8394998 (F37) | yes |

3. **How we know.** Three checks. (a) A05: GEO series GSE272168 gives each GSM its SRX; ENA read-run records give each SRX its run, SRS, sample alias (the GSM) and read count; NASA's QC read count of each of the 8 samples equals the archive read count of the other animal's run (for example GSM8394930: 19,742,987 = reads of GSM8394931's run; its own run has 21,278,290). (b) E3: the same chain for all 60 GSMs (GEO's SRX equals ENA's SRX in 60 of 60; NASA's read depth equals the ENA read count of the SRS in NASA's own row in 60 of 60, so NASA's QC and processing were done on the other animal's reads; the SRS differs in exactly these 8). (c) V3 (a separate lead, the one female with no Xist): the depositors' own counts matrix (GSE272168) has Xist 120 CPM in animal F38 and 0.1 CPM in F37, while NASA's column GSM8394999 has 0.12; NASA's read depth for GSM8394999 is 20,149,937, the archive's count for F37's run (F38's is 23,846,528); the depositors' assigned-to-read ratio falls in the normal band (0.65 to 0.75) only for the archive's pairing (0.722, 0.717), not NASA's (0.849, 0.610). The three checks give the same 8 rows. Not done by any of them: reading the sequences of the reads. NASA's FASTQ md5 values match no ENA md5 (renamed, re-compressed copies), so that route was not usable. Sheets: `claims/A05.md`, `../fourth-batch-x8/claims/E3.md`, `../fifth-batch/claims/V3.md`.
4. **How many.** 8 of 60 rows: three crossed pairs inside one group each (6 rows: M9/M10, F28/F29, F37/F38) and two rows whose partner is outside the study (M16, F10). The other 52 agree.
5. **What it does to an analysis.** The six within-group rows leave group means unchanged but exchange the identity of animals (depth, RIN, sex-gene checks, any per-animal analysis). M16 (GSM8394937) is recorded as a gamma-irradiated male at 440 days but its data are those of a sham animal: one sample of an irradiated group is a sham. F10 (GSM8394971) holds the data of a Western-diet female inside a normal-diet sham group; diet is not a factor of OSD-720 but is in OSD-825. NASA's QC table, counts, normalised and differential-expression tables follow the run sheet. It also explains the lead behind V3: the "female with no Xist and no Y" is NASA's column GSM8394999, which holds F37's reads (F37 is the animal without Xist; whether F37 is XO cannot be told from expression). Who is wrong: NASA's run sheet and assay table. GEO, ENA and the depositors' matrix agree with each other.

Five-minute check: take GSM8394930 in the run sheet (file name contains SRS21984501); in ENA, SRS21984501 has sample alias GSM8394931; GEO GSM8394930 leads to SRX25310336 and SRS21984502. Compare NASA's QC `read_depth` for GSM8394930 (19,742,987) with ENA's read count for SRS21984501 (19,742,987) and SRS21984502 (21,278,290). For V3's route: in the RSEM count table row ENSMUSG00000086503 (Xist), GSM8394998 has 2,157 counts and GSM8394999 has 2.

How it was found: first check: a read-count check of 50 studies; independently the fifth lead V3 (Xist) and the second check E3.

### A06. OSD-825 (mouse heart, same GSE272168, 40 samples): the same mapping fault in 11 samples

1. **What the record says.** `GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv` and the assay table (40 of 40 identical) use the same GSM-to-SRS rule. 29 rows are right; 11 are not.
2. **What it should say** (`consolidation/checks/r1_osd720_825.out`):

| GSM | Animal, NASA group | NASA's SRS | Archive's SRS for the GSM | NASA's SRS is the run of |
|---|---|---|---|---|
| GSM8394930 | M9, male 530 d normal diet | SRS21984501 | SRS21984502 | GSM8394931 (M10) |
| GSM8394931 | M10, same | SRS21984502 | SRS21984501 | GSM8394930 (M9) |
| GSM8394936 | M15, male 530 d Western diet | SRS21984507 | SRS21984508 | GSM8394937 (M16, an OSD-720 gamma-irradiated normal-diet male) |
| GSM8394971 | F10, female 530 d normal diet | SRS21984542 | SRS21984543 | GSM8394972 (F11, Western diet) |
| GSM8394972 | F11, female 530 d Western diet | SRS21984543 | SRS21984542 | GSM8394971 (F10, normal diet) |
| GSM8394989 | F28, female 640 d normal diet | SRS21984560 | SRS21984561 | GSM8394990 (F29) |
| GSM8394990 | F29, same | SRS21984561 | SRS21984560 | GSM8394989 (F28) |
| GSM8394992 | F31, female 640 d Western diet | SRS21984563 | SRS21984564 | GSM8394993 (F32) |
| GSM8394993 | F32, same | SRS21984564 | SRS21984563 | GSM8394992 (F31) |
| GSM8394995 | F34, female 640 d Western diet | SRS21984566 | SRS21984567 | GSM8394996 (F35) |
| GSM8394996 | F35, same | SRS21984567 | SRS21984566 | GSM8394995 (F34) |

3. **How we know.** As for OSD-720: GEO's SRX equals ENA's SRX in 40 of 40; NASA's read depth equals ENA's count for NASA's named SRS in 40 of 40 and for the GSM's own run in 29 of 40 (E5). The first check's read-count check saw 10 of the 11 (see section vii for GSM8394936). Sheets: `claims/A06.md`, `../fourth-batch-x8/claims/E5.md`.
4. **How many.** 11 of 40 rows. Rows that change group: the F10/F11 pair (diet is the factor of this study, at 530 days) and M15, which carries a gamma-irradiated male's reads inside a Western-diet group: 3 rows. The other 8 rows are within a group. The fault is the same one as in OSD-720: 20 GSMs are in both run sheets, 5 of them are wrong in both (GSM8394930, 931, 971, 989, 990), and GSM8394936 (OSD-825) and GSM8394937 (OSD-720) hold each other's runs across the two studies, so 14 distinct GSMs are affected in all.
5. **What it does to an analysis.** The diet contrast at 530 days in females is built on a normal-diet and a Western-diet animal exchanged; the other rows exchange animals. Who is wrong: NASA's run sheet and assay table.

Five-minute check: GEO GSM8394971 (F10, normal diet) leads to ENA run for SRS21984543; NASA's run sheet names SRS21984542, which ENA labels GSM8394972 (F11, Western diet).

How it was found: read-count check (first check); run-level check (E5).

### A07. OSD-871 (human iPSC dopaminergic organoids, GSE259421, 23 samples): 13 samples carry another sample's run

1. **What the record says.** `GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv` and the assay table (23 of 23 identical) name an SRS per GSM; the SRS the archive gives the GSM equals NASA's in 10 of 23 rows.
2. **What it should say** (E4's table, `../fourth-batch-x8/checks/e4_rows.csv`):

| GSM | Sample (GEO title) | NASA's SRS | Archive's SRS for the GSM | NASA's SRS is the run of |
|---|---|---|---|---|
| GSM8115914 | Subject 3 ground, with microglia, Ground2 | SRS20597275 | SRS20597276 | GSM8115915 |
| GSM8115915 | Subject 3 ground, with microglia, Ground3 | SRS20597276 | SRS20597275 | GSM8115914 |
| GSM8115918 | Subject 4 ground, without microglia, Ground3 | SRS20597279 | SRS20597281 | GSM8115919 |
| GSM8115919 | Subject 4 ground, without microglia, Ground4 | SRS20597280 | SRS20597279 | GSM8115920 (with microglia) |
| GSM8115920 | Subject 4 ground, with microglia, Ground1 | SRS20597281 | SRS20597280 | GSM8115918 (without microglia) |
| GSM8115921 | Subject 4 ground, with microglia, Ground2 | SRS20597282 | SRS20597283 | GSM8115922 |
| GSM8115922 | Subject 4 ground, with microglia, Ground3 | SRS20597283 | SRS20597282 | GSM8115921 |
| GSM8115924 | Subject 3 flight, without microglia, LEO2 | SRS20597285 | SRS20597286 | GSM8115925 |
| GSM8115925 | Subject 3 flight, without microglia, LEO3 | SRS20597286 | SRS20597285 | GSM8115924 |
| GSM8115930 | Subject 4 flight, without microglia, LEO3 | SRS20597307 | SRS20597310 | GSM8115932 (with microglia) |
| GSM8115931 | Subject 4 flight, without microglia, LEO4 | SRS20597308 | SRS20597309 | GSM8115933 (with microglia) |
| GSM8115932 | Subject 4 flight, with microglia, LEO1 | SRS20597309 | SRS20597307 | GSM8115931 (without microglia) |
| GSM8115933 | Subject 4 flight, with microglia, LEO2 | SRS20597310 | SRS20597308 | GSM8115930 (without microglia) |

The 10 correct rows are GSM8115911-13, 16, 17, 23, 26-29.

3. **How we know.** First check: NASA's QC read counts of the 13 samples equal the archive's counts of other GSMs, and GEO titles give the microglia condition. Second check: GEO's SRX equals ENA's SRX in 23 of 23; NASA's read depth equals the ENA count of NASA's named SRS in 23 of 23 and of the GSM's own run in 10 of 23; the ENA sample alias of each SRS gives the sample owner. The two sets of 13 agree. Reads not downloaded. Sheets: `claims/A07.md`, `../fourth-batch-x8/claims/E4.md`.
4. **How many.** 13 of 23 rows (five two-row swaps, one three-cycle 918, 919, 920 and one four-cycle 930, 932, 931, 933). Six rows hold a run from the opposite microglia condition: GSM8115919, 920, 930, 931, 932, 933 (`consolidation/checks/r2_osd61_455_871.out`).
5. **What it does to an analysis.** Subject 4's with-against-without microglia and spaceflight contrasts use mixed groups; with 23 samples this is about a quarter of the design. Who is wrong: NASA's run sheet and assay table.

Five-minute check: GEO GSM8115919 ("without microglia, Ground4") leads to SRS20597279; NASA names SRS20597280, which ENA says is GSM8115920 ("with microglia, Ground1"); NASA's QC read depth for GSM8115919, 47,381,771, equals the ENA count of GSM8115920's run.

How it was found: read-count check of 50 studies.

### Already counted: A01 (OSD-3)
Re-found by checks A, E and the archive comparison (18 of 18). Not new; its description is third-batch T01.

## (iii) Confirmed, tier 2 and tier 3 (12)

| id | study | what is wrong | rows affected | correct value or action | who is wrong | tier | instance of | checks | evidence |
|---|---|---|---|---|---|---|---|---|---|
| A09 | OSD-391 (63 bacterial isolates) | For 46 of 63 isolates the sequencing run attached to the isolate belongs, per ENA, to another isolate; all displaced runs are of the same species | 46 of 63 (17 correct, listed in `consolidated.csv`) | the SRR the archive links to each isolate's BioSample (`../fourth-batch-x8/checks/e7_rows.csv`) | NASA assay table; NASA's own BioSample column agrees with the archive in 63 of 63 | 2 | no | 2 (first, E7); archive relations only, reads not read | `claims/A09.md`, `../fourth-batch-x8/claims/E7.md` |
| A10 | OSD-36 | Control arrays Rep1_C1 and Rep2_F1 are attached to each other's files (F1.CEL, C1.CEL) | 2 of 21 | Rep1_C1 with C1.CEL, Rep2_F1 with F1.CEL | NASA assay table and run sheet | 2 | no | single | `claims/A10.md` |
| A13 | OSD-572 | Metatranscriptome row of C001_Swab_R+45_OAC repeats the files of C004_Swab_R+45_OAC | 1 row | C001's own files, if they exist | NASA assay table | 2 | no | single | `claims/A13.md` |
| A14 | OSD-683 (proteomics) | NG2 (normal-gravity control) is attached to LSMMG-2's raw file | 1 of 12 | an NG-2 file (NG1, NG3, NG4 have `GLDS-614_proteomics_NG-1/3/4.raw`) | NASA assay table | 2 | no | single | `claims/A14.md` |
| A15 | OSD-272 | Factor Value[Order of Preservation] rotated by one position in 15 samples of the sample table; run sheet and SampleTable follow the names | 15 rows | the value written in the sample name | NASA sample table | 2 | no | single | `claims/A15.md` |
| V1 | OSD-379 (RR-8 liver) | Skeletal-muscle transcripts in 20 of 141 liver samples (9 above 0.5%, 6 above 1%, maximum 5.3%); muscle genes are 264 of 1,157 (23%) of NASA's significant genes for old on-orbit-arm carcass ground against flight, 254 of 423 (60%) for ground against vivarium, 46 of 163 (28%) for young live-return ground against flight | 20 of 141 samples (BL13 is a further flag, for pancreas, 0.155%) | quality flag on the 20 (graded), a note on the affected contrasts; no value to change | laboratory (dissection); NASA's processing includes them unflagged | 2 | extends report B2 (five of the 20); class of T10, T12 | single | `../fifth-batch/claims/V1.md` |
| A08 | OSD-288 | Extract Name (BioSample accession) runs in reverse order for all 9 spleen samples | 9 of 9 (extract column only) | SAMD00159563 (ag1) to SAMD00159571 (gc3) in the sample's own row | NASA assay table | 3 | no | single | `claims/A08.md` |
| A11 | OSD-137 | Extract names of G5, G6, G7 carry G7, G5, G6 (file names are right) | 3 of 18 | matching extract names | NASA assay table | 3 | no | single | `claims/A11.md` |
| A12 | OSD-457 | Three mandibular-bone rows name the raw files of brown-adipose samples GSM4614025/26/27 (run sheet is right) | 3 of 192 | files GSM4613925/26/27 | NASA assay table | 3 | no (other issue is report C11) | single | `claims/A12.md` |
| A16 | OSD-296 | UV-B regime exchanged (305/345 nm) between two cop1 samples in the sample table | 2 rows | value matching the sample name | NASA sample table | 3 | no | single (confidence medium) | `claims/A16.md` |
| A17 | OSD-900 | Run sheet row RR10_LNG_VIV_WT_V2 points to files named KO_V2, which are not on NASA's file list | 1 row | WT_V2 file names | NASA run sheet | 3 | no | single (confidence medium) | `claims/A17.md` |
| A18 | OSD-434 | Labeled Extract Name "GSM4848948 LE" in the rows of 8 other samples | 8 rows | each sample's own accession + " LE" | NASA assay table | 3 | no (report C10 is different) | single | `claims/A18.md` |

Five-minute checks. A09: assay table row "179-I 9D2 HS" gives SRR14491921; in ENA that run's sample alias is "179-D 10A1 HS"; BioSample SAMN19102897 (NASA's own for 179-I 9D2 HS) has run SRR14491894. A10: run sheet rows `..._MCC_1G_no-cold_Rep1_C1` and `..._Rep2_F1`: the Array Data File Name and the Source Name columns name opposite files. A13: the last two rows of the metatranscriptome assay table name the same `..._C004_R+45_OAC_R1/R2` files. A14: assay table of OSD-683, Raw Spectral Data File of NG2 equals that of LSMMG-2. A15: `s_OSD-272.txt`, sample `..._FirstSet_Rep4_M4` carries "Second set". V1: RSEM count table of OSD-379, rows Myh4 (ENSMUSG00000057003) and Acta1 (ENSMUSG00000031972): study median 3 and 8; GL5 287,111 and 444,722; FI17 138,367 and 150,877; VL1 55,056 and 149,495; VI14 38,714 and 118,714; FI16 95,471 and 132,048; VI16 33,684 and 81,028. A08: `a_OSD-288` and `s_OSD-288` give the same sample opposite SAMD numbers; EBI BioSamples titles SAMD00159563 "spleen_ag1". A11: the extract names of Rep4_G5, Rep5_G6, Rep6_G7. A12: assay rows GSM4613925-27 list files GSM4614025-27. A16: sample table values for cop1_345nm Rep1 and cop1_305nm Rep3. A17: the run sheet read1 path, then NASA's file list for OSD-900. A18: the Labeled Extract Name of the rows GSM4848949 to 956.

## (iv) Confirmed in part (3)

| id | study | what holds | what does not or is not shown | tier | checks |
|---|---|---|---|---|---|
| V2 | OSD-48 (RR-1 liver) | Two of 14 samples carry muscle transcripts: M32 (control, fresh dissection) 0.762% of counted reads and M21 (flight, fresh) 0.147% (study median 0.0003%). Dropping M32 takes the muscle genes among the significant genes of the carcass-against-fresh ground contrast from 314 to 26; dropping its clean sibling M31 leaves them at 335 | The link to route is not shown: both flagged samples are in the freshly dissected arm and none of the 10 carcass samples (2 of 4 against 0 of 10, Fisher p 0.066). With groups of two no like-for-like control exists. Correction: a flag on M32 (and M21); a re-run is not advisable | 2 | single |
| V3 | OSD-720 | The observation is true of NASA's column GSM8394999: Xist 0.12 CPM (other females 94.6 to 228.4), no Y; the library is normal otherwise (14,006 genes, 77.7% uniquely mapped) | It is not a property of animal F38 and not a sex-label error: NASA's runsheet crosses F37 and F38 (A05). F37 is the animal without Xist; XO cannot be shown from expression (escapee dosage z -2.0 against females) | 1 (2 rows), 2 (6 rows); counted under A05 | single route, same fault as A05 and E3 |
| V4 | RR-6 ground animal G9 (OSD-243 to 248) | Live-return ground G9 has Xist 0.26 to 5.9 CPM and no Y in all six tissue studies (peers' minimum 285 to 2,365 CPM) | Not an error in the record: the animal is the live-return ground G9; the on-orbit G9 is normal. Cause possibly XO; not shown. Effect on RR-6 comparisons not measured | 3 | single |

## (v) Known and not confirmed, one line each

Known, re-found by the audit and not counted as new:
- R01 OSD-719: eight file rows use other samples' files (report A10).
- R02 OSD-418: one row uses another sample's files (report A7).
- R03 OSD-970: Extract Name shifted for 8 rows (report C13).
- R04 OSD-245: basal Duration 0 against 1 day; this is taken to be second-batch N20 (the sheet does not name it).
- R05 OSD-289: MHU-2 flight labels exchanged (second-batch N04); found only by reading archive titles.
- R06 OSD-532: MG6 recorded as 1G on Earth (second-batch N01); found only by reading GEO beside the table.
- R07 OSD-205: sample table GSM2152582-87 against assay files GSM2509682-87 (third-batch TP10).

Not confirmed:
- R08 OSD-793: the two tables list different libraries (targeted RNA-seq against RRBS), not an error.
- R09 OSD-361: placeholder accession DRR000000000 in one row.
- R10 OSD-356: SRX ascending against SRR descending looks like OSD-3; ENA confirms the mapping for 88 of 88.
- R11 OSD-8, 76, 329: two-colour arrays, one file shared by two samples.
- R12 OSD-37, 223, 253, 331, 87, 246, 270: naming conventions, unit wording, a stray word in a run sheet Source Name.
- R13 OSD-157: file names carry two accessions because NASA appended the platform sample.

## (vi) Unverified leads

| lead | what is known | what is missing |
|---|---|---|
| OSD-96 (1 sample) and OSD-322 (GSM4368996, GSM4369002): NASA's QC read count equals neither the sample's own archive run nor another sample's | `consolidation/checks/r3_neither_samples.out`: OSD-96 sample Dmel_Can-S_wo_FLT_5th-gen-FLT-der_1.5hr (GSM2350421) 6,180,524 against 11,402,856 archive reads; GSM4368996 20,447,232 against 32,278,179; GSM4369002 27,148,288 against 32,749,059 | an explanation (read filtering, several runs, a different library); not followed |
| 14 studies with archive-text flags from sparse sample names (OSD-1012, 722, 350, 972, 354, 990, 73, 136, 428, 993, 228, 519, 71, 295) | flagged by the text comparison; read as sparse NASA names, not contradictions | a second reading if wanted |
| 10 studies (525 rows, 16 run sheets) with renamed sample names | could not be joined row by row to the ISA | a join by file or accession |
| OSD-871: read content | run-level archive relations by two runs; reads not read | optional |
| OSD-720, 825, 871: the correct runs | not fetched or aligned | optional |
| OSD-720 F37: XO or other | expression only | the depositors |
| OSD-61 genotype | only the deposit and file names; no archive record of the lab sheet beyond E-MTAB-2871; no expression test | the depositors' sample sheet |
| OSD-379, OSD-48: lane or flow cell of the muscle-contaminated libraries; dissector | not in NASA's record; index hopping cannot be excluded for samples at 0.1% to 0.3% | raw read headers |
| RR-6 G9: effect on RR-6 comparisons | not measured | a re-run without G9 |
| Items of earlier lists still open | OSD-565, OSD-510 mock GSM3072338, OSD-245 G8, which side of four md5 entries is stale, third-batch and second-batch items | see their sections |

Closed by the fifth leads: third-batch section vi items OSD-379 (21 of 141 flagged), OSD-48 (2 of 14), the OSD-720 female and the RR-6 ground animal G9.

## (vii) Reconciliations

For each item: where the checks differ, why, and the one statement to quote. Scripts and outputs written for this section: `consolidation/checks/r1_osd720_825.py/.out`, `r2_osd61_455_871.py/.out`, `r3_neither_samples.py/.out`.

**1. OSD-825: 10 of 40 rows (first check) against 11 of 40 (second check).** The 10 are five pairs: GSM8394930/931, 971/972, 989/990, 992/993, 995/996. The eleventh is GSM8394936 (M15), which holds the run of GSM8394937. The first check compared NASA's QC read count of each sample with the archive counts of the other samples of the same study (that is how the check works); GSM8394937 belongs to OSD-720, not to OSD-825, so GSM8394936's count equalled "neither" and it was not flagged as a swap (it is one of the 6 "neither" of the audit; see below). The second check used the whole archive project. Recomputed from NASA's run sheet and the ENA table: 11 rows, the 10 plus GSM8394936 (SRS21984507 in NASA's row; the archive gives SRS21984508, and SRS21984507 belongs to GSM8394937). Quote: 11 of 40; the first check's 10 are the within-study pairs. The first check's tier 2 also changed (item 4).

**2. OSD-720: which rows cross groups, and how the three checks describe the two out-of-study animals.** All three checks give the same 8 rows (recomputed: GSM8394930, 931, 937, 971, 989, 990, 998, 999). Descriptions: A05 says "4 exchanged pairs" in one sentence and "8 rows (930/931, 989/990, 998/999 two rows each; 937 and 971 hold animals NASA excluded)" in the next; the first is loose wording, the arithmetic is 3 crossed pairs (6 rows) plus 2 rows. E3: "three within-group swaps and two rows whose partner lies outside the study", M15 and F11 both Western-diet animals found in OSD-825. V3: "three crossed pairs" plus M16 holding M15 and F10 holding F11. The rows that cross a group of NASA's table by a recorded factor: only GSM8394937 (M16, gamma 100 cGy male in "male cesium-137 gamma 440 day", data of M15, a sham, 0 cGy, Western-diet male: crosses the radiation factor). GSM8394971 (F10) holds F11's run: F11 is a Western-diet sham female, F10 a normal-diet sham female in "female sham 440 day"; diet is not a factor of OSD-720, so the row stays in its recorded group but its data are those of an animal with another diet. A05's "2 cross treatment/diet" is therefore right in substance for M16 (treatment and diet) and for F10 (diet only). The six other rows are inside a group (checked: the groups of each pair are identical in the run sheet). GEO characteristics checked by the checks: M15 "diet Western, field Sham, dose 0 cGy"; F11 "diet Western, field Sham, dose 0 cGy"; M16 normal diet, 100 cGy gamma. Quote: 8 of 60 rows; 2 rows (GSM8394937, GSM8394971) hold the run of an animal that is not in the study and of a different condition (one by radiation and diet, one by diet); 6 rows are exchanges inside a group.

**3. OSD-61: which rows are wrong on flight/ground and which on genotype.** The first check (A02) and the second check (E1) agree on every row; E1's "wider than claimed" refers to the starting statement's wording, not to A02, which already said 6 of 6. Recomputed from the run sheet (`consolidation/checks/r2_osd61_455_871.out`): flight/ground wrong in 4 (PTN-OSF1_FLT_Rep1, PTN-OSF1_FLT_Rep2, PTN-OSF1_GC_Rep1, WT_GC_Rep1); genotype wrong in 2 (WT_FLT_Rep1 holds a transgenic flight array; PTN-OSF1_GC_Rep2 holds the wild-type ground array); no row has both; all 6 rows hold another sample's array. The genotype half cannot be tested by expression (E1, A02), so for those 2 rows the evidence is the deposit and the embedded file names; for flight/ground it is the same plus the weak label-free triple test (1 chance in 20).

**4. Tiers.** First check, second check, this consolidation:

| id | first | second check | mine | reason |
|---|---|---|---|---|
| A02 OSD-61 | 1 | 1 | 1 | group and genotype of 6 of 6 arrays wrong in processed tables |
| A03 OSD-29 | 1 | 1 | 1 | 3 of 8 groups hold another group's array |
| A04 OSD-455 | 2 | 1 | 1 | GSM3537708 crosses the day group (item 5); the other row is within a group |
| A05 OSD-720 | 1 | 1 | 1 | M16 crosses the radiation group (2 rows cross a condition) |
| A06 OSD-825 | 2 | 1 | 1 | 3 rows cross the diet group (F10, F11, M15); the first check counted only F10/F11 |
| A07 OSD-871 | 1 | 1 | 1 | 6 rows cross the microglia condition |
| A09 OSD-391 | 2 | 1 | 2 | no group or condition involved; isolate-level data wrong for 46 of 63; no processed result tested |
| A10 OSD-36 | 3 | none | 2 | a wrong data file is attached to two samples of one group and the processed tables follow it; no group changes; single check, confidence medium |
| A14 OSD-683 | 2 | none | 2 | NG2 holds a microgravity file, but the study has no processed table in the local copy |
| A15 OSD-272 | 2 | none | 2 | only the ISA factor is wrong; NASA's processed groups follow the names |
| V1 OSD-379 | 1 for named contrasts, 2 for flags | none | 2 | an admixture of 0.1% to 5.3% in 20 liver samples, not a wrong library or label (T10 and T12 are tier 2; T11, a wrong library, is tier 1); the check's tier 1 rests on three contrasts where 23% to 60% of significant genes are muscle genes, and its control is not clean for the young live-return contrast; tier 2 is kept and the contrast effect is stated |
| V3 OSD-720 | 1 (2 rows), 2 (6 rows) | (E3: 1) | 1 | as A05 |
| others | as in `consolidated.csv` | none | first check's | |

Rule applied across these: a wrong data file under a sample name is tier 1 when it changes a group or condition or sits in a processed table that NASA publishes by group, tier 2 when it stays inside a group; an extract or file name wrong in the assay table while the data file, run sheet and processed tables are right (A08, A11, A12) is tier 3; two factor values of medium confidence with no external source (A16) is tier 3.

**5. OSD-455: both duplicated rows inside one group (A04) against one crossing a group (E6).** A04 says "both inside one dose/day group each". NASA's SampleTable (`GLDS-455_array_SampleTable_GLmicroarray.csv`) puts GSM3537692 and GSM3537693 in "Cesium-137 gamma radiation & 3 gray & 2 day" (same group), but GSM3537707 in "10 gray & 2 day" and GSM3537708 in "10 gray & 3 day". E6 is right: GSM3537708's file is GSM3537707's, so it crosses the day group. Quote: 2 samples; one within a group, one across a day group.

**6. OSD-871: "single signal" (A07) against run level (E4).** Same 13 rows, same 6 crossing rows. E4 closes the first check's stated limit by following GEO's SRX to ENA's SRS and sample alias for all 23.

**7. OSD-720 and OSD-825 are one fault.** 20 GSMs are in both run sheets; 5 are wrong in both (GSM8394930, 931, 971, 989, 990, same wrong run in both); GSM8394936 and GSM8394937 hold each other's runs across the studies. Distinct GSMs affected: 8 + 11 - 5 = 14 (recomputed). A05, E3 and V3 (OSD-720) are three routes to one finding and are counted once; E5 is the second check of A06.

**8. OSD-379: 21 flagged (earlier count) against 20 (V1).** The earlier count came from the third batch's second check's count; V1 found that one of the 21 (BL13, 0.155%) is flagged for the pancreas gene set, not muscle. 20 for muscle. V1's extra detail beyond B2: B2 names five (GL5, FI17, FI16, VI14, VL1), the five largest; 15 more are new.

**9. A01 and third-batch T01.** One finding (OSD-3), found a second time by the audit as a positive control. Counted once, in the third batch.

**10. The audit's "6 equal neither".** Recomputed: 3 are the out-of-study rows of OSD-720 (GSM8394937, GSM8394971) and OSD-825 (GSM8394936), which are real hits explained in items 1 and 2; 3 remain (OSD-96, OSD-322 x2) and are in section (vi).

## (viii) What the audit could not see

The audit tests whether the two NASA tables, the sample names, the file names and an archive record agree with one another. It cannot see an error that is the same in every place it looks, or one that needs a source it did not read.

- **Known misses.** OSD-289 and OSD-532 were not found by the automated methods. In OSD-289 the accessions agree in both ISA tables and the text comparison flagged 3 of the 6 wrong samples (reading the EBI BioSamples titles gives all 6); in OSD-532 one sample (GSM6594654, "MG_6 Microgravity" in GEO, "1G on Earth" in NASA's table) was not flagged at all. Both were found only by reading the archive record beside the sample table by eye. Of seven earlier errors of attachment or label type that the audit could have met (OSD-3, 719, 418, 970, 205, 289, 532), the checks re-found the five attachment errors and missed the two label errors. OSD-702, OSD-561/562 and OSD-217 were not tested against the audit's methods; they belong to the same class as the two it missed (a label wrong against an outside source, consistent inside NASA's tables).
- **The class that stays invisible.** A wrong factor value or label (flight/ground, treatment, location, tissue) that is written the same way in NASA's sample table, assay table, run sheet and processed tables, with no accession or file-name token that disagrees. It shows up only against an outside reference (the archive record, the depositors' sheets, the paper, expression data). Within it: sample-level label errors with similar descriptions (text-token methods miss swaps between samples that read alike); studies whose sample names are bare accessions; a swap that is already in the original deposit and copied faithfully; wrong dates, weights and tags; control groups that are not the paper's (needs the paper); libraries that are not the stated organism and tissue admixtures (needs expression).
- **Where the tables carry no external key.** 337 studies have no embedded accession and can be caught only by checks B to F; 10 studies (525 rows) with renamed run sheet names were not joined; 4 studies have no assay table. OSD-61 was caught only because NASA's own sample table keeps the depositor's names; without that column and E-MTAB-2871 it would have been invisible.
- **What it does not test.** No processed-table values were opened beyond the label-free tests listed, so an attachment error that is the same in the assay table and the run sheet is found only when an archive record or a name token disagrees. An attachment error between samples of the same group is found by archive records or read counts only, not by group-level analysis.
- **What was not verified beyond the archive.** Reads were not read for A05-A07 or A09; all rest on archive relations and NASA's own QC read counts. The NASA FASTQ md5 values match no ENA md5 (renamed, re-compressed copies), so that route was not available.
