# Consolidated verification of the third batch (T01-T27, TP01-TP11 and three new items)

Compiled 19 December 2026 from four sets of work: the first check of the non-plant candidates (`claims/`, `checks/`, `verdicts.csv`), the first check of the plant candidates (`plants/`), a blind second check of five non-plant claims (`x6/`, claims C1-C5) and a blind second check of three plant claims (`x7/`, claims D1-D3 and one new item). The second checks did not see the first checks' work. Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Form follows `../second-batch/CONSOLIDATED.md`. Table of every candidate: `consolidated.csv` (same folder). Paths are relative to `third-batch/` unless they start with `data/`. The work was done with Argus (argus.obvix.io), an AI-assisted research tool, under the written protocol; the consolidation scripts and outputs are in `consolidation/checks/`.

Tier: 1 = changes which group or condition a sample belongs to, or a processed result built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. Tiers are the first checks' unless stated. Where a candidate has a second check, FINAL is CONFIRMED only if both confirm. Where it has none, the table says "single check".

Mapping of the second checks' sheets: C1 = T01 (OSD-3); C2 = T11 (OSD-426); C3 = T10 (OSD-245); C4 = T12 (OSD-247); C5 = T27 (checksum lists); D1 = TP01 (OSD-38); D2 = TP02 (OSD-476); D3 = TP03 (OSD-510); NEW-1 of the plant check = the Apollo 11 part of OSD-476 (row X7-NEW-1). Naming trap: the x7 sheet "D3" (OSD-510) is not the report's finding D3 (OSD-147 and OSD-205 hold identical samples). In this document "report D3" means the latter.

Where the starting statements came from: all non-plant and plant leads came from a paper-to-table comparison that compared each published paper's claims with NASA's reprocessed tables. L1 to L5 and P1 to P7 are the groups of starting statements named in the `register.csv` files.

## (i) Totals

39 candidates were taken through the standard: T01-T27 (27), TP01-TP11 (11) and X7-NEW-1 (1). Five further items have no verdict (section vi).

| Final verdict | Tier 1 | Tier 2 | Tier 3 | Not given | Total |
|---|---|---|---|---|---|
| CONFIRMED | 6 | 4 | 3 | 0 | 13 |
| CONFIRMED IN PART | 0 | 1 | 9 | 0 | 10 |
| NOT CONFIRMED | - | - | - | 15 | 15 |
| NOT TESTED (T21, a plant lead) | - | - | - | 1 | 1 |
| All | | | | | 39 |

Notes on the counts.
- No candidate is ALREADY CORRECTED. For every file re-fetched live on 19 December (ISA files of OSD-3, 38, 147, 193, 205, 218, 281, 476, 510; run sheets, SampleTables, contrasts and the processed files read; md5 lists of OSD-3, 245, 247, 426; publication lists of 16 studies) the live copy equals the 17 December copy (`x6/claims/C1.md`).
- Of the 13 CONFIRMED, two are already in the report of 18 December: TP05 (= report D3; only new evidence is added) and TP09 (= report A1; tier 1). Eleven are new to the 42. Two of the 13 (T10, T12) are new studies of a class already in the report (foreign tissue in a sample, report section B and A4); T14, in the confirmed-in-part group, is an instance of second-batch N52 (OSD-512 F5 and G1 already named there).
- New tier-1 findings: five (T01, T11, TP01, TP02, TP03). With TP09 (already reported) the tier-1 count is six.
- NOT CONFIRMED includes T24 (OSD-323): no error, but a documentation caveat of tier 3. T07 is counted as CONFIRMED IN PART (the OSD-214 link) although its OSD-201 link is not confirmed.
- The tiers of TP05 and TP09 are set here under the stated definition; the plant first check gave "as D3" and "as A1". The tier of the Apollo 11 note (X7-NEW-1) is 3: the first check said 3 and the second said 2; 3 is kept because no value in NASA's record is wrong and the effect of keeping the plant is not larger than leaving out any other plant (section vii, item 6).

## (ii) Confirmed, tier 1: new findings (5)

Each is confirmed by the first check and by a blind second check. TP09 (OSD-217, six labels crossed) is tier 1 but is report A1, already sent.

### T01. OSD-3 (Drosophila, STS-121, GSE23880): all 18 array files are attached to another array's sample name, so flight and ground are exchanged in every processed table

1. **What the record says.** In the assay table `a_OSD-3_transcription-profiling_dna-microarray_affymetrix.txt` the sample names run in the reverse order of the extracts. The run sheet `GLDS-3_array_microarray_v0_runsheet.csv` (built from the assay table) has, in row 1, Sample Name `..._FLT_3rd-Instar-Larva_Rep1`, Source Name `GSM588931 1` and file `GLDS-3_microarray_GSM588948.CEL`. In all 18 rows the Source Name GSM number and the file GSM number differ (they add to 1,177,879). The study sample table `s_OSD-3.txt` is right and agrees with GEO. The SampleTable, contrasts, normalised tables and differential expression use the run sheet's attachment.
2. **What it should say.** Each sample name linked to its own array: flight larva Rep1-6 = GSM588931-36; flight adult Rep1-3 = GSM588937-39; ground larva Rep1-6 = GSM588940-45; ground adult Rep1-3 = GSM588946-48. The CEL files themselves are right.
3. **How we know.** (a) GEO's sample records for GSM588931-48 agree with `s_OSD-3.txt`. (b) The 18 CEL files NASA serves are byte-identical to GEO's, and NASA's processed probe columns correlate 1.000 with the CEL file the run sheet names, so the values were computed with the reversed attachment (`checks/l1_b_*`, `x6/checks/c1_map_output.txt`). (c) Larval and yolk marker genes (chosen before looking) classify the 18 arrays as GEO's stage says in 18 of 18 cases with GEO's labels hidden; against NASA's run sheet they agree for 6 of 18 (`checks/l1_c_stage_markers.out`, `x6/checks/c1_stage_output.txt`). (d) Raw intensities grouped by GEO's labels give the paper's direction for 36 of 36 genes of its Tables 1 and 2 (r 0.955); NASA's table has the opposite sign for 33 of the 36 (r -0.920) (`checks/l1_b_raw_cel.out`, `l1_a_paper_vs_nasa.csv`). (e) The scan job names written inside the raw CEL files (FL, F1 = flight; GL, G1 = ground) agree with GEO and disagree with NASA's run sheet (`x6/checks/c1_CEL_headers_GEO.txt`). Sheets: `claims/T01.md`, `x6/claims/C1.md`.
4. **How many.** 18 of 18 arrays attached to the wrong sample name. Flight and ground exchanged for 18 of 18. Developmental stage wrong for 12 of 18 (6 of the 12 columns named larva hold adults; all 6 named adult hold larvae).
5. **What it does to an analysis.** None of NASA's 12 contrasts has a probe set at adjusted p below 0.05, including adult against larva of the same condition (`checks/l1_d_consequence.out`). NASA's "larval flight v ground" fold changes correlate -0.920 with the paper's. NASA's "adult flight" columns are three control larvae and its "adult ground" columns are three flight larvae. Any meta-analysis that uses OSD-3 inherits reversed signs. Who is wrong: NASA's metadata (assay table), carried by NASA's processing. GEO and the paper are right.

Five-minute check: open the run sheet; row 1 has Source Name GSM588931 and file GSM588948; open GEO GSM588948 (control adults) and GSM588931 (larvae collected on the day of landing). In the expression table compare Yp1 (yolk protein) across columns: high only in the columns named "3rd-Instar-Larva Rep1-3", which should be larvae.

How it was found: the paper-to-table comparison compared the paper's fold changes for 33 named immune genes with NASA's table for the larval contrast and found them near mirror images (lead L1). Residual limit: that GEO's treatment label itself (flight against ground) is right cannot be shown from expression; it rests on GEO, the scan names in the CEL headers and NASA's own `s_` table agreeing.

### T11. OSD-426 (mouse muscle cells, SpaceX-17, nanoceria): library EU190 is not mouse and sits in NASA's processed group of three

1. **What the record says.** Sample EU190 (ENA run SRR13535298, GEO GSM5043468) is a column in NASA's count tables and a member of the group "Space Flight & 1G by centrifugation & with nanoceria" (EU188, EU189, EU190). The organism is Mus musculus. NASA's QC table `GLDS-426_rna_seq_qc_metrics_GLbulkRNAseq.csv` gives EU190 36,148,049 read pairs, 98.69% "unmapped: too short", 0.89% uniquely mapped (the other 17 libraries 37.1% to 65.0%) and 0.44% of genes above 10 counts. Its RSEM column total is 24,763 (others 3.4 to 14.6 million).
2. **What it should say.** EU190 flagged as not mouse RNA and excluded from the processed groups; the group has two usable libraries. The correct FASTQ files, if they exist, can come only from the depositing laboratory.
3. **How we know.** Reads fetched from the public archive by partial download: human Alu and human satellite III repeats are present (about 1% to 2% of reads each), mouse B1 and satellite repeats are absent or near zero; control mouse libraries show the reverse (`checks/l4e_eu190_reads.out`, `x6/checks/c2_repeats_output.txt`). BLAST of 15 evenly spaced reads: at least 9 are human genomic sequence (`x6/checks/blast3_out.txt`). The depositors' own count file in GEO also gives EU190 only 23,858 counts, so the fault is in the deposit, not in NASA's pipeline (`x6/checks/c2_geo_counts.txt`). Sheets: `claims/T11.md`, `x6/claims/C2.md`.
4. **How many.** 1 of 18 libraries; 1 of 3 in its group.
5. **What it does to an analysis.** The group mean and every contrast that uses the group are built on a column of near-zero counts; the dispersion for the group is inflated. Three weak comparisons of the paper-to-table comparison involve it, and removing EU190 raises the agreement between NASA's fold changes and its own group means from r 0.856-0.865 to 0.914-0.925. Who is wrong: the depositing laboratory or sequencing provider (wrong library); NASA kept it in the group and labels it Mus musculus.

Five-minute check: open the QC table and sort by `uniquely_mapped_percent`: EU190 0.89%, the next lowest 37%. Compare the column totals of the RSEM count table.

How it was found: lead L4. NASA's comparisons that involve this group had fold changes that disagreed with NASA's own group means; the disagreement came from one sample. Limits: which human sample it is cannot be told; its reads were not aligned to a human genome; the identity as human genomic DNA (rather than RNA) is medium-high in the second check.

### TP01. OSD-38 (BRIC-20, Arabidopsis): NASA's ground-control group includes three samples of a separate RNAlater preservative test

1. **What the record says.** In `GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv` the group "Ground Control & RNALater" holds six samples: GC_G2S1-3 (BRIC-20 ground controls) and RNAlat_rl1-3. In `s_OSD-38.txt` the six rows carry identical factor values, and rl1-3 (and n2-1..3) are given the flight experiment's hardware (BRIC-PDFU), dates (10-13 Jan 2015) and 76 h growth.
2. **What it should say.** rl1-3 (and n2-1..3) belong to the laboratory preservation test (Kruse et al. 2017: ordinary Petri plates, 72 h, RNAlater against liquid nitrogen), which the BRIC-20 paper used only to exclude genes. Flight against ground is G1S1-3 against G2S1-3, three against three. The preservation samples need their own factor value.
3. **How we know.** Both papers' methods; NASA's own `GLDS-38_rna-seq_SampleIndex_controls.pdf` shows rl/n2 as a separate sequencing pool; rl1-3 against G2S1-3 differ in 2,185 genes while the other nine 3 v 3 splits of the six samples give 0 to 108 (first check); the group ranks first of 10 splits by PERMANOVA (second check; with six samples the smallest possible p is 0.10, so this rests on effect size and documents, not on the p value). A power control with the same n (flight against rl1-3) gives more genes, not fewer, so the extra genes are not a power effect. Sheets: `plants/claims/TP01.md`, `x7/claims/D1.md`.
4. **How many.** 3 of 6 samples in the group; 3 of 12 RNA-seq samples in the study.
5. **What it does to an analysis.** NASA's flight against ground (3 v 6) reports 5,639 genes. With the same method as NASA's design, 5,727 genes with rl1-3 and 4,342 without them (about one quarter fewer; reconciliation in section vii). Correlation of the two sets of log2 fold changes is 0.82. NASA's liquid-nitrogen contrast is also 3 v 6 instead of the preservation paper's rl against n2. Who is wrong: NASA's metadata and NASA's processing.

Five-minute check: open the SampleTable (six rows in one group, three named RNAlat); open the index PDF; read the Methods of the preservation paper.

How it was found: lead P1. The BRIC-20 paper reports a 3 v 3 comparison; NASA's group has six samples.

### TP02. OSD-476 (Apollo lunar regolith): four JSC-1A control plants from separate plates, marked "not used" by the depositor, are pooled with the paper's four

1. **What the record says.** The SampleTable group `JSC.1A.lunar.simulant` has 8 samples: GSM5691011, 015, 019, 023 and GSM5691027-030. Each Apollo site (4 samples) is contrasted with all 8. Nothing in the ISA files says that replicates 5-8 were not used.
2. **What it should say.** GEO describes GSM5691027-030 as P5J4JSC2 to P8J4JSC2, "Not included in the processed data spreadsheets (only used Replicates 1-4 for analyses)". The paper and NASA's own protocol text describe four plates and four JSC-1A controls. These four need their own group or exclusion; contrasts should use plates 1-4.
3. **How we know.** GEO sample descriptions (series GSE188852); the authors' own log fold-change columns are reproduced only with JSC plates 1-4; plates 5-8 against 1-4 differ in 8,543 genes (second check, joint model) to 12,660 genes (first check, two-group DESeq2), while the other splits of the eight give at most 167 (DESeq2) and 0 (Welch test). Sheets: `plants/claims/TP02.md`, `x7/claims/D2.md`.
4. **How many.** 4 of 8 JSC-1A samples; 4 of 20 in the study.
5. **What it does to an analysis.** NASA's contrasts (Apollo 11, 12, 17 against the 8) report 6,923, 2,141 and 3,631 genes. With the second check's method (which reproduces these within 1% to 3%): 7,017, 2,178, 3,741 with the 8, and 1,617, 127, 74 with plates 1-4 only; with plates 5-8 only (same n) 10,723, 8,583, 9,790. The size of the fall depends on how the model is laid out (section vii, item 3); the direction does not. Who is wrong: NASA's metadata and processing; GEO is right.

Five-minute check: open GEO GSM5691027 (description above); open the SampleTable (GSM5691027-030 sit in the JSC-1A group); open `s_OSD-476.txt` (replicates 5-8 have Growth Time 21 days and no leaf counts; replicates 1-4 20 days).

How it was found: lead P2. The paper says four controls and n = 4; NASA's group has 8. Not settled: why plates 5-8 exist is not documented anywhere either run found. The Apollo 11 note is item X7-NEW-1 in section (iv).

### TP03. OSD-510 (gamma-irradiation time course, Arabidopsis): the 24 mock samples have no collection time, so every contrast uses all 12 mocks

1. **What the record says.** Factor Value[Time of Sample Collection After Treatment] is "Not Applicable" for all 24 non-irradiated rows. NASA's SampleTable has one 12-sample mock group per genotype, and each irradiated time point is compared with that pooled group (12 contrasts).
2. **What it should say.** 20, 90, 180, 360, 720 or 1440 minutes, four mocks per time (two genotypes, two replicates). The time is in NASA's own Source Names (`..._20min_-y`) and in GEO ("treatment: mock; time after ir: 20min").
3. **How we know.** Time in Source Name and GEO agree for 24 of 24 mocks. Mocks differ by time: for wild type, mock at 3 h against mock at 20 min differs in 4,419 genes. Time-matched pairing ranks first and second of 10,395 possible pairings (p 0.0001 and 0.0002). Sheets: `plants/claims/TP03.md`, `x7/claims/D3.md`.
4. **How many.** 24 of 48 samples; 12 of 12 irradiated-against-mock contrasts.
5. **What it does to an analysis.** Wild type at 20 minutes: NASA's table 3,716 genes; with the 20-minute mocks as control, 1,154 (our recomputation with a method that matches NASA's counts within 2%); 2,790 of the 3,782 pooled-design genes are not significant against the matched mocks. At 90 minutes 6,903 against 4,284; at 24 hours 2,234 against 1,633. Part of each drop is power (2 mocks against 12); a power control with unmatched mock pairs (also n = 2) gives 4,140 to 5,964 at 20 minutes, so the drop is not power alone. Who is wrong: NASA's metadata and processing; GEO is right.

Five-minute check: open the run sheet; mock rows show "Not Applicable" for time but Source Names end in a time; open GEO GSM3072314.

How it was found: lead P3. The paper compares each irradiated time with a time-matched mock; NASA's table pools. Limits: the paper's Dataset S2 and SI were not read by either run, so the time-matched design is inferred from its per-time reporting; the sog1-1 genotype was not recomputed.

### Already reported, re-confirmed: TP09 (OSD-217)

Report A1: six root and leaf labels crossed, so "flight versus ground" compares leaves with roots. The plant first check took it through the standard again with independent markers (root columns carry RBCS1A at 590,879 to 727,758, leaf columns at 3,628 to 8,091; no duplicated columns). Nothing new.

## (iii) Confirmed, tier 2 and tier 3

| id | studies | what is wrong | rows affected | correct value or action | who is wrong | tier | instance of | evidence |
|---|---|---|---|---|---|---|---|---|
| T10 | OSD-245 (RR-6 liver) | Baseline carcass sample B8 carries skeletal-muscle transcripts, 1.1% of counted reads by a set of 14 genes fixed in advance (2.7% by an 18-gene set); it alone makes five NASA comparisons disagree with their group means; F5 carries 0.12% to 0.25% | 1 of 59 samples firm (B8); F5 borderline; F9 and G8 first check only | QC flag on B8 (and F5), or exclusion; no value to change | laboratory (dissection); NASA's processing includes them unflagged | 2 | class of report section B and A4, new study | `claims/T10.md`, `x6/claims/C3.md`, `consolidation/checks/r1_marker_sets.out` |
| T12 | OSD-247 (RR-6 colon) | Pancreatic transcripts in colon samples: F10 15.4%, B8 8.2%, B9 3.6% of counted reads (21-gene set; 14.4%, 7.7%, 3.4% by a 16-gene set) | 3 of 54 samples clear; B7, B2, B10 0.2% to 0.5% | QC flag on F10, B8, B9; consider exclusion | laboratory (dissection) | 2 | class of report section B, new study | `claims/T12.md`, `x6/claims/C4.md`, `consolidation/checks/r1_marker_sets.out` |
| TP10 | OSD-205 | The six HSFA2 rows cite GSM2152582-587 (five ARG1-knockout samples of another study's series, one deleted GEO record) in Source Name, Original Submitted Sample Name and run sheet | 6 of 16 rows | GSM2509682-687 (as in NASA's raw-file names and GEO GSE95388); processed data are right | NASA metadata | 2 | related to report D3 (same two studies), different fault; single check | `plants/claims/TP10.md` |
| TP11 | OSD-147 | All ten wild-type rows carry canister A1, the source description of row FA1 (including five ground rows) and a tissue source naming the ARG1 knockout line | canister 6 of 18 rows; source description 8; tissue source 10 | canister A2/B1/B2 for 6 rows; source and tissue text as in GEO; groups unaffected (tier 3 for the text) | NASA metadata | 2 | related to report D3, different fault; single check | `plants/claims/TP11.md` |
| T26 | OSD-172; PMC6358763; PMC6164947 | OSD-172 (GSE94253, inside the papers' GSE94256) does not list the two papers that analyse its data | 1 study, 2 papers | add the two links | NASA publication curation | 3 | no; single check | `claims/T26.md` |
| T27 | OSD-245, 511, 720, 759 | NASA's processed-md5 list disagrees with the file served for four files | 4 of 1,011 listed files with a local copy in 15 studies; 4 of 446 in these four studies | the md5 of the file served, or re-issue the file. OSD-245 RSEM counts: list 81369002118779c8099e45e46c97662a, file served 2129d411283f75718e4f572533d1e259; OSD-511 RSEM counts: list a59b223eb1015ea4998db611aeb8dd06, served ed1ba50b7d0d718e97ff2f4e80e4e156; OSD-720 (`GLDS-699_` QC table): list 24604e64da47c578d757e220e78f6a3d, served 21c789e6a7cb674e3841f8a686db843e; OSD-759 (`GLDS-665_` QC table): list 68256bad8b5e53c655b9bc09df081d6f, served 82867b22e3c4781486389e4493372e58 (all NASA's own files) | NASA (list or file; which is stale is not known) | 3 | no | `claims/T27.md`, `x6/claims/C5.md` |
| TP05 | OSD-147; OSD-205 | Ten identical wild-type arrays in two studies with no cross-reference; NASA's own md5 values for the ten shared files are identical | 10 arrays | shared-samples note in both | NASA metadata | 3 | yes: report D3 (new evidence only) | `plants/claims/TP05.md` |

Five-minute checks. T10: in `GLDS-245_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` read Acta1 (ENSMUSG00000031972), Ckm (ENSMUSG00000030399), Myh1 (ENSMUSG00000056328) and Myh4 (ENSMUSG00000057003) in column `Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8`: 151,739, 54,114, 126,476 and 133,323; other columns have a median of 1 to 2 counts. T12: in the OSD-247 count table sort column `..._FLT_LAR_Rep10_F10` and read the trypsin and elastase genes (Try4, Try5, Prss2, Cela2a) near the top of a colon sample. TP10: run sheet row HSFA2-KO_FLT_Rep1 has Source Name GSM2152582 and file `GLDS-205_microarray_GSM2509682_...`; GEO GSM2152582 is titled as an ARG1 knockout. TP11: filter Wild Type in `s_OSD-147.txt` and read Canister and Position beside Original Submitted Sample Name. T26: open the two papers' data statements and the publication list of OSD-172. T27: `md5sum` the OSD-245 RSEM counts and compare with its line in `GLDS-245_rna_seq_processed_md5sum_GLbulkRNAseq.tsv`.

How they were found. T10 and T12: lead L4 (weak comparisons; one sample explains each). TP10 and TP11: found while checking TP05. T26: found while settling T02 and T03. T27: found while comparing local files with the live service for T10 to T12 and confirmed by a second check over the same four studies.

## (iv) Confirmed in part (10)

| id | studies | part confirmed | part not confirmed | tier | rows |
|---|---|---|---|---|---|
| T05 | OSD-25; PMC3777930 | The paper's thymus and spleen RT-PCR data are in no OSDR study; OSD-25 holds liver arrays | That the link is a data link gone wrong: it is a same-mission association. Supplementary data not opened | 3 | 1 link |
| T07 | OSD-201; OSD-214; PMC6336310 | OSD-214 (bone marrow of the same mice, not analysed) lists the paper | The OSD-201 link, which is right (the paper names GLDS-201) | 3 | 1 link |
| T13 | OSD-464 (RR-23 lung) | Muscle transcripts 0.5% to 0.7% of reads in G8, F8, V9; epithelial in V9 | Any mislabel; the effect is moderate. Single check | 3 | 3 of 28 |
| T14 | OSD-512 (RR-23 adrenal) | F5 and G1 carry gut-type genes at 0.004% to 0.006% of reads | A single outlier. Nothing beyond second-batch N52. Single check | 3 | 2 of 30 |
| T16 | OSD-511 (RRRM-1 mammary) | Hair-follicle keratins in VL9 (0.10% of reads), FL2, FL3 | A mislabel; GL16 is a biological outlier. No sample passes the 0.1% line. Single check | 3 | 3 of 43 |
| T17 | OSD-397 (RR-1 retina) | Lens or ocular-surface genes in M21, M22, M31 (M22 and M31 lens 1.8% to 2.2%) | A single outlier. Single check | 3 | 3 of 16 |
| T18 | OSD-255 (mouse eye) | Lens, cornea and muscle genes in three of 16 eyes | A single outlier. Single check | 3 | 3 of 16 |
| T19 | OSD-525 (RR-23 cerebellum) | Kidney genes at 0.005% of reads in F6 and V1 | The cause; a cross-library effect is not excluded. Single check | 3 | 2 of 29 |
| TP06 | OSD-281; OSD-218; OSD-193 | OSD-281 lists the CARA paper (PMID 28662188) instead of the sku5 paper (PMID 32194611) (tier 2); OSD-218 lists no paper (tier 3) | The starting statement that OSDR links the sku5 paper to OSD-218: it links it to OSD-193. Single check | 2 | 2 studies |
| X7-NEW-1 | OSD-476 | The paper used 3 Apollo 11 plants; GEO and NASA carry 4 unflagged; the unused one is GSM5691024 (NASA "replicate 4"), found by re-deriving the authors' log fold changes in both checks | Why it was excluded (the paper says no viable RNA, yet its sequencing QC is ordinary); the laboratory should confirm | 3 | 1 of 4 |

T13 to T19 are one class: foreign-tissue reads below about 1% of counted reads in a few samples of studies where NASA's comparisons were weak. In none is a group mislabelled. The foreign tissue named is an inference from gene names. The method was not validated on the four studies already in the report.

## (v) Not confirmed, one line each

The seven "paper linked to the wrong study" leads of the paper-to-table comparison are T02 to T08. Five are here (T02, T03, T04, T06, T08); the other two (T05, T07) are in section (iv) because a narrow part holds (a same-mission link whose data are in no OSDR study; a loose second link). None of the seven is a wrong data link in the sense of the starting statements. Two plant link leads (TP07, TP08) are also here.

| id | studies | reason |
|---|---|---|
| T02 | OSD-188; PMC6358763 | Link right: OSD-188 is the paper's Jurkat sounding-rocket set inside its accession GSE94256 (the paper also analyses U937 arrays, GSE101309). |
| T03 | OSD-188; PMC6164947 | Same reason as T02. |
| T04 | OSD-318; PMC7002223 | Both of the paper's datasets (GSE126769 = OSD-266, GSE128930 = OSD-318) are linked. |
| T06 | OSD-352; PMC11166911 | The paper itself names OSD-352 for its spatial and multiomic data; the RR-10 smFISH is not claimed to be there. |
| T08 | OSD-689; PMC11166937 | The paper's deposit GSE218937 = OSD-689; reused sets are cited, not linked. |
| TP07 | OSD-223; Land et al. 2023 | Linked by DOI; only the PubMed ID is missing. |
| TP08 | OSD-37, 38, 17, 147, 205, 8 | The TOAST paper is a reuse paper, linked from OSD-37 and OSD-38; no link is expected from the others. |
| T09 | OSD-47; OSD-137; PMC6915713 | Two real datasets (RR-1 CASIS and RR-3); the slip is in the paper, which writes GLDS-47 for GLDS-137 in Results and in the RNA-seq methods. |
| T15 | OSD-540 | GSM6456097 is a macrophage- and immune-rich biopsy of the right tissue and sex; a biological outlier (medium confidence). |
| T20 | OSD-759 | The older-generation table was read; the current table has a minimum r of 0.918 over 20 contrasts. |
| T22 | OSD-720 | Runsheet, SampleTable and ISA agree for 60 of 60 samples; groups of 5 in all 12. |
| T23 | OSD-62 | 17 arrays consistent; flight sample FLO1 has 2 arrays in ISA and table alike. |
| T24 | OSD-323 | The flight-infected group is one culture with two technical replicates merged (group sizes 2, 2, 2, 1), flagged in NASA's run sheet. Documentation caveat, tier 3. |
| T25 | OSD-397 | 16 samples consistent with the RNA-seq assay; M39 is RRBS only. |
| TP04 | OSD-136; OSD-134 | Age is recorded in both; OSD-134 has no processed table like 10 of 23 Arabidopsis array studies. |

## (vi) Leads nobody has checked: UNVERIFIED

| lead | what is known | what is missing |
|---|---|---|
| OSD-379 (RR-8 liver): 21 of 141 samples flagged for muscle transcripts (up to 5.3%) | `x6/claims/C3.md`: counts only. Report B2 already names five samples of OSD-379 with muscle (GL5, FI17, FI16, VI14, VL1), so this extends B2 | which 21 samples; whether they include the five; sex and tissue markers; leave-one-out |
| OSD-48: 2 of 14 samples flagged for muscle | same file; counts only | the samples and the same checks. (OSD-48 appears in second-batch N13 for a different fault) |
| OSD-720: female GSM8394999 (gamma, 550 day) with Xist 0.17 and no Y transcripts | `claims/T22.md`: 29 of 30 females show Xist and no Y; this one shows neither | sex label, library quality, or biology; not investigated |
| RR-6 ground animal G9: almost no Xist and no Y transcripts in both liver (OSD-245) and colon (OSD-247) | `claims/T12.md` | same; the same animal in two tissues points away from a library effect, but this was not tested |
| OSD-565 (plant roots), lead T21 | weak pair comes from an older-generation table (`GLDS-558_rna_seq_differential_expression.csv`); passed over by the non-plant first check and not in the plant starting statements | the current-generation test; the same older-table trap as T20 may apply |
| OSD-510: mock GSM3072338 carries irradiation parameters ("gamma irradiator", 1.173:1.332 MeV) where the other 23 mocks have "Not Applicable" | read from the table only | a look at the ISA file and GEO; tier 3 if true |
| OSD-245 G8 (muscle markers 19 robust z above peers, below the 0.1% line) | `claims/T10.md` | nothing beyond a descriptive note |
| T01: whether GEO's flight/ground label itself is right | stage side proven label-free; treatment side rests on GEO, scan names and NASA's own `s_` table | the original sample sheet of the depositors |
| T11: which human sample EU190 is | not alignable from what was fetched | alignment to a human genome; the depositors' sample sheet |
| TP01: whether rl and n2 plates had BRIC-PDFU hardware, 76 h and January 2015 dates, as NASA's rows say, or Petri plates and 72 h | papers disagree with NASA's rows | the laboratory's sample sheet |
| TP02: why plates 5-8 exist; whether GSM5691024 had no viable RNA | not documented | the Ferl and Paul laboratory |
| TP03: the time-matched design of the paper | inferred | the paper's Dataset S2 and SI |
| T27: whether the list or the file is the stale one | both carry the same date_updated | NASA |
| T05: supplementary data of PMC3777930; OSD-168 publication list | the text states none; OSD-168's live metadata response was truncated on first fetch and its list was taken from the local dossier | a second look |
| Second-batch N68 ("paper's sample numbers do not match the deposit: left open") | not re-examined here (`plants/claims/TP07.md`) | as in the second batch |

## (vii) Reconciliations

For each item: why the numbers differ and the one number to quote. All gene counts recomputed from NASA's published count tables lack NASA's per-gene length offsets and can run high or low; only like-for-like comparisons are used, and NASA's own published counts are quoted for the as-published case. Scripts and outputs written for this section: `consolidation/checks/r1_marker_sets.py/.out`, `r2_r4_quoted_outputs.txt`, `r3_oSD476_model.py/.out`.

**1. OSD-245 B8 muscle share (2.7% against 1.12%) and the flagged samples.** The data and the denominator are the same (RSEM counts of the sample, divided by the sum of all RSEM counts of that sample). The gene sets differ. The first check used 18 genes, chosen after listing the most discordant genes (Ttn, Cmya5, Ryr1, Obscn, Flnc, Mb, Tcap, Mybpc1, plus Tnni2, Mylpf, Acta1, Myh4, Myh1, Myh2, Ckm, Tnnt3, Tnnc2, Atp2a1). The second check used 14 genes fixed before looking (Acta1, Ckm, Myh1, Myh2, Myh4, Tnnt3, Tnni2, Tnnc2, Mylpf, Myl1, Atp2a1, Pvalb, Actn3, Casq1). The two sets share 10 genes. All four set definitions were recomputed on the same table (`consolidation/checks/r1_marker_sets.out`):

| gene set | B8 | F5 | F9 |
|---|---|---|---|
| first check, 18 genes | 2.724% | 0.245% | 0.256% |
| second check, 14 genes | 1.121% | 0.115% | 0.096% |
| the 10 genes common to both | 1.052% | 0.107% | 0.090% |
| union, 22 genes | 2.792% | 0.252% | 0.262% |

The median of all columns is 0.0001% to 0.0002% under every set. The extra genes of the first set (titin and other very long muscle genes) add 1.7 points to B8. Both flag rules are the same (above 10 times the median of the others and above 0.1%). Under the 14-gene set B8 and F5 are flagged and F9 (0.096%) is just below the line; under the 18-gene set all three are flagged. The second check's STAR-count version gives B8 1.448% and F9 0.128%. One number to quote: B8 carries 1.1% of counted reads from 14 classic skeletal-muscle genes (at least 1% under any set tried; 2.7% when eight more muscle genes including titin are added); F5 is at the threshold (0.11% to 0.25%); F9 is flagged only by the larger set. For OSD-247 the same difference applies (16 genes against 21): F10 14.4% against 15.4%, B8 7.7% against 8.2%, B9 3.4% against 3.6%; quote the 21-gene set fixed in advance: about 15%, 8% and 3.6%. The first check's list also flags B2, B7 and B10 at 0.2% to 0.4%; the second lists B7 0.47% and B2 0.29%.

**2. OSD-38 gene counts (5,072 and 3,783 against 5,727 and 4,342; NASA 5,639).** Same method (pydeseq2 on NASA's RSEM counts), different model layout. The first check fitted only the samples in each comparison (9 samples for flight against all six controls; 6 for flight against G2S1-3). The second check fitted all 12 samples in one model, as NASA's own design does, and read the contrasts from it. The second check's own saved output contains the first check's numbers as the two-group subset runs (5,072 and 3,783: `x7/checks/d1_c_chunks.out` lines 1 and 24), so the two agree when the layout is the same. The joint layout is closer to NASA's table (5,727 against 5,639, +1.6%; first check's layout 5,072, -10%). Both layouts give a fall of 24% to 25% when rl1-3 are removed (5,727 to 4,342; 5,072 to 3,783). One number to quote: NASA's own table reports 5,639 genes; by a recomputation that reproduces NASA's grouping (joint model of all 12 samples; 5,727) the figure is 4,342 without rl1-3, about a quarter fewer. Power control in the same model: flight against rl1-3 (n = 3 against 3) gives 7,248, so rl1-3 add genes through a difference that is not flight.

**3. OSD-476 gene counts for the Apollo comparisons.** Same method, two layouts. The first check fitted each site with the JSC-1A plants it was compared with (12 samples for NASA's grouping, 8 for plates 1-4 only). The second check fitted one model of 20 samples (16 for the plates-1-4 run), as NASA does. The first check's layout was re-run and it reproduces its numbers (`consolidation/checks/r3_oSD476_model.out`):

| contrast (Apollo 11 / 12 / 17) | NASA's table | second check, joint | first check (re-run here), two-group |
|---|---|---|---|
| all 8 JSC-1A (NASA's grouping) | 6,923 / 2,141 / 3,631 | 7,017 / 2,178 / 3,741 | 5,675 / 2,624 / 4,742 (first check: 4,743) |
| JSC-1A plates 1-4 only | not in NASA's table | 1,617 / 127 / 74 (16 samples); 2,361 / 166 / 151 (20 samples, plates 1-4 and 5-8 separate) | 1,644 / 1,075 / 868 |
| JSC-1A plates 5-8 only (same n) | | 10,723 / 8,583 / 9,790 (16 samples) | |

The joint layout reproduces NASA's counts within 1% to 3%; the first check's layout is 18% below (Apollo 11) to 31% above (Apollo 17), as the first check states. Without plates 5-8 the fall is 2.4 to 5.5 times in the two-group layout and 4 to 50 times in the joint layout; for Apollo 12 the layout alone moves the count between 1,075 and 127 to 166. It was not established why the layout matters this much. Ranges for the Apollo comparisons therefore reflect layout, not disagreement about the data. What both agree on: plates 5-8 differ from plates 1-4 in thousands of genes (8,543 joint; 12,660 first check's DESeq2; 10,861 Welch) where all other splits of the eight give 0 to 167. One number to quote: NASA's own counts as published (6,923, 2,141, 3,631); for the effect of the four extra plants, "plates 5-8 differ from plates 1-4 in 8,543 genes (same model layout as NASA's), against 0 to 167 for any other split of the same eight plants". Do not quote a single without-plates-5-8 count without the layout. (Apollo 11 identification, both checks name GSM5691024: the correlation with the authors' log fold change is 0.932 for the first check and 0.9967 for the second, because the scripts add different pseudocounts to the mean expression before the ratio, 0.5 against 0.01; in both, every other leave-one-out set and the all-four set fit worse, 0.743 to 0.789 and 0.812 against 0.813 to 0.856 and 0.880. Not re-run here.)

**4. OSD-510 at 20 minutes (3,716 and 1,154 against 4,337 and 1,083).** Again layout. The first check fitted all 48 samples in one model as NASA does: pooled mocks 3,782 (NASA 3,716, +1.8%), time-matched 1,154. The second check's headline runs fitted only the 24 wild-type samples: pooled 4,337, time-matched 1,083. Its own run of the 48-sample layout gives 3,782 pooled, equal to the first check's (`x7/checks/d3_b_deseq.out`). The 24-sample layout is 17% above NASA's table and is the less like-for-like. One number to quote: NASA's table reports 3,716 wild-type genes at 20 minutes; the 48-sample recomputation (validated within 2% of NASA's counts at all six times, log2 fold change r 0.999) gives 1,154 against the time-matched mocks, about a third as many; 2,790 of the 3,782 genes found with pooled mocks are not significant against them. The second check's 24-sample figure (1,083) agrees in direction and size. Time-matched mocks are n = 2, so part of the drop is power; unmatched mock pairs of the same size give 4,140 to 5,964.

**5. OSD-3 wrong-label counts (both agree).** Stated the same way in both sheets: 18 of 18 arrays attached to the wrong sample name (in no row do the Source Name and CEL GSM numbers agree); flight and ground exchanged for 18 of 18 (every flight-labelled column holds a ground array and conversely); developmental stage wrong for 12 of 18. The second check's sentence "the 6 columns named Larva Rep1-3 (FLT and GC) are adults" is the same count as the first check's list (GSM588931-33 and 940-42 are larvae listed as adults; GSM588937-39 and 946-48 are adults listed as larvae): of the 12 columns named larva, 6 hold adults; all 6 columns named adult hold larvae. Quote: "18 of 18 arrays attached to the wrong sample name; flight and ground exchanged for 18 of 18; stage wrong for 12 of 18". The treatment side is not label-free (see T01, section ii).

**6. OSD-476 Apollo 11 tier.** The first check counted it as tier 3 (deposit-level note), the second as tier 2. Tier 3 is kept: NASA's record copies the deposit and no value in it is wrong; the second check itself states the effect of keeping GSM5691024 is not clearly larger than leaving out any other plant (1,617 genes with all four; 1,056 without it; 1,152, 1,414, 4,796 without each of the others).

**7. OSD-426, EU190 repeat percentages.** The first check counted exact motifs in the first 183,000 read-1 sequences: human Alu 1.0% and 1.9% (two motifs), human satellite III 1.7%, mouse B1 0 and 5 reads. The second counted different cores in 80,000 read pairs: Alu 0.88%, satellite III 1.17%, mouse B1 0%. Different motifs and samples of reads; not a conflict. Quote: "human Alu and satellite III repeats at about 1% to 2% of sampled reads each; mouse B1 at 0 to 5 reads in 183,000". The count totals 24,763 (NASA's RSEM table) and 23,858 (the depositors' featureCounts file) come from two counting programs on the same reads.

**8. Checksum lists (4 of 1,011 against 4 of 474).** The same four files with the same listed and served md5 values in both. The first check's denominator is all list entries with a local file in 15 studies (1,011); the second check's is the files it hashed in the four affected studies (446 list entries, 442 matching, plus 28 per-sample files all matching, 474 in all). Quote: "4 files, one in each of four studies; 4 of 1,011 listed files with a local copy in 15 studies, 4 of 446 in the four studies themselves". The large BAM and FASTQ entries were not hashed by either.

## (viii) What this batch shows about method

These errors were found because published papers and NASA's tables were compared claim by claim. In each case a run held a number from a paper (a fold change, a group size, a control that should be time-matched, a dataset accession) beside NASA's table, and the two disagreed. A check of the records alone, which looked at fields and files inside one study, had not caught them: the OSD-3 assay table is internally tidy, the OSD-38 and OSD-476 groups look like ordinary groups of six and eight, and the OSD-510 mock rows carry a legal value. Only the paper says a group should have three, four or time-matched members. The same comparison also produced a large number of leads that were wrong: none of the seven "paper linked to the wrong study" leads was a wrong data link (five not confirmed, two confirmed only as a loose or missing link), because the paper's data are held under another accession, and several outlier leads came out not confirmed because the discordance sat in an older-generation table or in a biological outlier. Each lead therefore needed its own check from primary data, and the second blind check agreed with the first in all eight cases where it was done. The causes found were of two kinds: NASA's own curation or processing (OSD-3, 38, 476, 510) and faults in the deposit or the laboratory that NASA's processing carried without a flag (OSD-426, foreign tissue in OSD-245 and 247). Both kinds are visible only against an external reference: the paper, GEO, or the sequence archive.
