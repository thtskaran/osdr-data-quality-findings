# Further record findings, fourth set

This is a fourth set of findings on records in NASA's Open Science Data Repository (OSDR). It has 8 entries and one question. The Studies fields of the entries and question identify 12 studies.

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool.

Ids such as R2-099 are findings of the second report. R4-004 is a question and stands near the end.

## At a glance

| What a curator can do | Items |
|---|---|
| Ask the depositor which label is right | R4-001 (OSD-927, OSD-929) |
| Confirm with the depositor and add a cross-reference | R4-002 (OSD-481, OSD-483) |
| Check one field against the kit, the protocol text and the counts | R4-003 (OSD-201), R4-005 (OSD-463) |
| Confirm and correct cells whose value increments row by row | R4-006 (OSD-100, OSD-102), R4-007 (OSD-245), R4-008 (OSD-321), R4-009 (OSD-832) |
| Question for the depositor | R4-004 (OSD-401) |

[corrections.csv](corrections.csv) lists 127 individual cells and two fields covering all sample rows (R4-003 and R4-005 to R4-009), with file, line, column, present value and the value to confirm.

## Seriousness

| Seriousness | Meaning | Entries |
|---|---|---|
| 1 | A credible apparent assignment error involving an analysis group, experimental condition or sample-to-file mapping. | 1 |
| 2 | A substantive disagreement between recorded values, or between a recorded value and the observed data, including counts. | 2 |
| 3 | A smaller inconsistency, omission or difference in description. | 5 |

"Stands" means that the discrepancy is present in NASA's files as we read them. It does not mean that we know which side is right. "Stands with a caveat" means that a limit applies, and the entry names it.

## How read files were examined

Entries R4-001 and R4-002 rest on raw read files. We did not download whole files. We read the first part of each file from NASA's service: the first 30 MB of the compressed file for R4-001 and the first 256 KB for R4-002. A cut gzip file can be read up to the cut.

The two checks can be repeated with [scripts/check_R4-001_R4-002.py](scripts/check_R4-001_R4-002.py), which needs only Python and reads the same parts of the same files from NASA's service.

## Copies of NASA's files

The sample, assay and investigation tables quoted in this set were downloaded from NASA's service on 29 December 2026 (UTC). Each was byte for byte identical to our copy of 17 December 2026. NASA's count and QC tables are from our copies of 17 December 2026; each has the same size in NASA's file listing of 29 December 2026, and their contents were not compared again. Read files were read in part from NASA's service on 29 December 2026 (UTC). The supporting values and source files are listed in [evidence.csv](evidence.csv), the entries and the question in [findings.csv](findings.csv), and the tables in [tables/](tables).

## Index

| Id | Seriousness | Finding |
|---|---|---|
| R4-001 | 1 | OSD-927 and OSD-929: three pairs of ground-control libraries recorded under different tissue names have matching cell barcodes |
| R4-002 | 2 | OSD-481 and OSD-483: each read file of OSD-481 begins with the same reads as a read file of OSD-483 |
| R4-003 | 2 | OSD-201 records ribo-depletion; its recorded kit and marker counts suggest poly-A selection |
| R4-005 | 3 | OSD-463 names an mRNA kit beside ribo-depletion; its protocol text names a total-RNA kit |
| R4-006 | 3 | OSD-100 and OSD-102: the sequencing instrument counts up from HiSeq 4001 to HiSeq 4011 in the whole-genome bisulfite assay tables |
| R4-007 | 3 | OSD-245: the sequencing instrument counts up from NovaSeq 6001 to NovaSeq 6006 in six rows, and NASA's QC table repeats it |
| R4-008 | 3 | OSD-321: the QA instrument counts up from Bioanalyzer 2101 to Bioanalyzer 2143 |
| R4-009 | 3 | OSD-832: the ontology code beside 'Not Applicable' counts up from C48661 to C48665 in five of six reference rows |
| R4-004 | question | OSD-401 records polyA enrichment; two non-polyadenylated RNA markers are unusually abundant in its counts |


## Seriousness 1

### R4-001. OSD-927 and OSD-929: three pairs of ground-control libraries recorded under different tissue names have matching cell barcodes

**Studies.** OSD-927, OSD-929

**Samples.** GSM8947894; GSM8947895; GSM8947896; GSM8947910; GSM8947911; GSM8947912

**Finding.** Three pairs of ground-control libraries recorded under different tissue names (myeloid cells of the cerebellum in OSD-927, of the hippocampus in OSD-929) show barcode and count concordance consistent with sequencing the same original libraries twice.

**What NASA's record says.** In `s_OSD-927.txt`, OSD-927 (title ending "Myeloid cerebellum data") lists seven samples with `Characteristics[Material Type]` `myeloid cerebellum`. In `s_OSD-929.txt`, OSD-929 (title ending "Myeloid hippocampus data") lists eight with `myeloid hippocampus`. The read files are named in the two assay tables (`a_OSD-927_transcription-profiling_single-cell-rna-sequencing_Illumina.txt` and the same for OSD-929). The six samples of this entry are recorded as `Ground Control`:

| Mouse (Source Name) | OSD-927 sample and forward-read file | OSD-929 sample and forward-read file |
|---|---|---|
| HC_LAR_19 | `GSM8947894`, `GLDS-755_scRNA-Seq_SRX28491902_R1_raw.fastq.gz` | `GSM8947910`, `GLDS-757_scRNA-Seq_SRX28491815_R1_raw.fastq.gz` |
| HC_LAR_10 | `GSM8947895`, `GLDS-755_scRNA-Seq_SRX28491903_R1_raw.fastq.gz` | `GSM8947911`, `GLDS-757_scRNA-Seq_SRX28491816_R1_raw.fastq.gz` |
| HC_LAR_20 | `GSM8947896`, `GLDS-755_scRNA-Seq_SRX28491904_R1_raw.fastq.gz` | `GSM8947912`, `GLDS-757_scRNA-Seq_SRX28491849_R1_raw.fastq.gz` |

OSD-927 has no sample of the fourth ground mouse, HC_LAR_09. OSD-929 has one (`GSM8947909`).

**What the data show.** In a 10x library the first 16 letters of the forward read are the cell barcode. We read the first 30 MB of nine forward-read files (about 1.5 million reads each): the six above, one more ground file of OSD-929 and one flown file of each study. Among the 2,000 most frequent barcodes of each file, the three pairs above share 1,835, 1,776 and 1,880. The other 33 file pairs shared at most 4 of their 2,000 most frequent barcodes ([tables/R4-001_shared_cell_barcodes.csv](tables/R4-001_shared_cell_barcodes.csv), which names all nine files). The exact numbers depend on how ties at rank 2,000 fall. The pairs also share molecules: counting the first 28 letters of a read (cell barcode and molecule tag together), the three pairs share 25,140, 17,381 and 34,333 distinct combinations, against 507 to 1,766 in three pairs of files that are not a pair ([tables/R4-001_shared_molecule_tags.csv](tables/R4-001_shared_molecule_tags.csv)). The read names of the OSD-927 files carry flow cell `HGVN3DSXY`, and those of the OSD-929 files `HGVM3DSXY`, so the two members of a pair come from two sequencing runs.

The count matrices that the depositors placed at GEO for the same six samples (series GSE295428; the matrix, barcode and feature files of GSM8947894 to GSM8947896 and GSM8947910 to GSM8947912) agree. 5,440 of 5,462, 7,578 of 7,627 and 5,248 of 5,330 cell barcodes of the hippocampus matrices are also in the cerebellum matrices of the same mouse. For the shared cells, counts per cell correlate at 0.9975 to 0.9995 between the two matrices, and almost no cell has the same total in both. The matrices differ in per-barcode totals, so they are not copies of one file. The pattern is consistent with one library sequenced twice to different depths.

**How it was checked.** Two sources (NASA's raw read files and GEO's count matrices) and two programs gave the same three pairs.

**What it does not show.** Which tissue the three libraries are, or whether the sharing was intended. We found no reliable way to tell myeloid cells of the cerebellum from those of the hippocampus by expression. We did not read the files to their end.

**Context.** GEO's record of series GSE295428 carries a note dated 22 April 2026. It says that a sample annotation error was found after submission and that the tissue, age and treatment labels of a subset of samples were set to unknown. NASA lists 181 of the series' 229 samples, in 23 studies between OSD-904 and OSD-933. The six samples of this entry are among them and carry tissue labels at GEO as well.

**What NASA could check.** Whether each pair represents the same original library and, if so, which tissue label is correct, from the depositor's records; and whether the remaining labels of the series were verified again after the note of April 2026.

**Related findings already sent.** None on these studies.

**Status.** Stands with a caveat.


## Seriousness 2

### R4-002. OSD-481 and OSD-483: each read file of OSD-481 begins with the same reads as a read file of OSD-483

**Studies.** OSD-481, OSD-483

**Samples.** GSM5808428; GSM5808429; GSM5808430; GSM5808431; GSM5808432; GSM5808433; GSM5792297; GSM5792299; GSM5792312; GSM5792314; GSM5792321; GSM5792323

**Finding.** Each OSD-481 file shares every read sequence and read position in its first 256 KB (5,653 to 6,692 reads) with an OSD-483 file under a different sample name. Neither record names the other study.

**What NASA's record says.** OSD-481, "New insights into the role of lncRNA after spaceflight", has six samples: three subjects at two time points. OSD-483, "small-RNA sequencing of sEV isolated from plasma of astronauts", has 42: fourteen subjects at three time points. Both give the assay as RNA sequencing (`s_OSD-481.txt`, `s_OSD-483.txt` and the two assay tables). The `i_Investigation.txt` of OSD-481 names GEO series GSE193490 and that of OSD-483 names GSE193331. Neither names the other study or its series. The sample and source names differ between the two studies.

**What the data show.** We read the first 256 KB of every raw read file of both studies from NASA's service (6 and 42 files). For each file of OSD-481 every read in that piece (5,653 to 6,692 reads) has the same sequence and the same instrument, run, flow cell and position as the read at the same place in one file of OSD-483. No other pairing of the 6 and 42 files matches.

| OSD-481 file | bytes | OSD-483 file | bytes | position of the first read |
|---|---|---|---|---|
| `GLDS-481_rna-seq_GSM5808428_raw.fastq.gz` | 1,234,874,727 | `GLDS-483_rna-seq_GSM5792297_raw.fastq.gz` | 1,234,872,263 | `NB501069:208:HGL3WBGX9:1:11101:17824:1055` |
| `GLDS-481_rna-seq_GSM5808429_raw.fastq.gz` | 883,170,314 | `GLDS-483_rna-seq_GSM5792299_raw.fastq.gz` | 883,164,444 | `NB501069:208:HGL3WBGX9:1:11101:3900:1056` |
| `GLDS-481_rna-seq_GSM5808430_raw.fastq.gz` | 1,067,090,272 | `GLDS-483_rna-seq_GSM5792312_raw.fastq.gz` | 1,067,074,249 | `NB501069:198:HMK3TBGX7:1:11101:4385:1058` |
| `GLDS-481_rna-seq_GSM5808431_raw.fastq.gz` | 823,062,919 | `GLDS-483_rna-seq_GSM5792314_raw.fastq.gz` | 823,053,948 | `NB501069:198:HMK3TBGX7:1:11101:18283:1058` |
| `GLDS-481_rna-seq_GSM5808432_raw.fastq.gz` | 2,833,654,265 | `GLDS-483_rna-seq_GSM5792321_raw.fastq.gz` | 2,833,623,679 | `NB501069:190:HT2HMBGX7:1:11101:24555:1043` |
| `GLDS-481_rna-seq_GSM5808433_raw.fastq.gz` | 2,466,988,220 | `GLDS-483_rna-seq_GSM5792323_raw.fastq.gz` | 2,466,959,358 | `NB501069:190:HT2HMBGX7:1:11101:15155:1041` |

In each study the two files of a pair of rows above belong to one subject at 10 days before launch and 3 days after return. No file of OSD-481 is without a counterpart in OSD-483.

**How it was checked.** The pairs were first found in an earlier copy of the first 5 MB of three files of each study, and then confirmed on all files from NASA's live service.

**What it does not show.** Whether the files are identical to their end. The compressed sizes differ by 2,464 to 30,586 bytes; the reason for these differences is unknown. Nor does it show that anything is wrong with either study: the same libraries can be analysed twice for different RNAs.

**What NASA could do.** Confirm with the depositor whether the six samples of OSD-481 are six of the 42 of OSD-483. If so, a cross-reference in both records could help users avoid counting the same libraries twice.

**Related findings already sent.** None on these studies.

**Status.** Stands with a caveat.

### R4-003. OSD-201 records ribo-depletion; its recorded kit and marker counts suggest poly-A selection

**Studies.** OSD-201

**Samples.** all 32 rows of the assay table

**Finding.** The assay table of OSD-201 gives `ribo-depletion` as library selection in all 32 rows. The recorded kit and the low counts of two non-polyadenylated RNA markers support checking whether the selection field should read `polyA enrichment`.

**What NASA's record says.** In `a_OSD-201_transcription-profiling_rna-sequencing-(rna-seq).txt`, `Parameter Value[library selection]` is `ribo-depletion` in all 32 rows and `Parameter Value[Library Kit]` is `TruSeq RNA Sample Preparation kit v2`. The protocol text in `i_Investigation.txt` says that libraries were constructed "using the TruSeq RNA Sample Preparation kit v2 (Illumina, San Diego, CA)". That kit selects poly-A RNA.

**What the data show.** The RNAs of RNase P (Rpph1) and RNase MRP (Rmrp) have no poly-A tail. In the comparison studies below, libraries recorded as poly-A selected hold few of them and libraries recorded as ribo-depleted usually hold many. We summed their counts in NASA's RSEM count table of each study and divided by the library's total. In `GLDS-201_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` the median over the 32 libraries is 0.2 per million (highest library 36.4). For comparison we computed the same number for all 105 mouse studies with an RSEM count table in our copy. Leaving out the three studies of R4-003 to R4-005, 4 studies whose rows give both values and 2 without the field: in 72 studies whose assay table says ribo-depletion the study median lies between 81.9 (OSD-254) and 37,597.6 (OSD-506) per million, and in 24 whose table says polyA enrichment between 0.0 and 80.1 (OSD-611). The two groups come close at about 80, so the measure does not divide them cleanly there; the value of this study lies far from that edge. All 105 studies are in [tables/library_selection_and_non_polyA_RNAs.csv](tables/library_selection_and_non_polyA_RNAs.csv). OSD-141 and OSD-214 record the same kit with `polyA enrichment`, and their medians are 3.7 and 0.4. NASA's QC table of OSD-201 gives a median of 0.08% ribosomal RNA.

**How it was checked.** Two separate computations from NASA's count tables agree for the 44 studies that both covered, this one among them. The sheet was read again from NASA's live service on 29 December 2026.

**What it does not show.** Which field NASA's processing used, or whether any result changes. The protocol text says that fragments of 275 to 800 nucleotides were selected, which could also reduce these two short RNAs; the counts are support, not proof.

**What NASA could check.** The library selection of OSD-201. If poly-A selection is right, the field would read `polyA enrichment`.

**Related findings already sent.** None on this field.

**Status.** Stands with a caveat.


## Seriousness 3

### R4-005. OSD-463 names an mRNA kit beside ribo-depletion; its protocol text names a total-RNA kit

**Studies.** OSD-463

**Samples.** all 31 rows of the assay table

**Finding.** The assay table of OSD-463 gives `TruSeq Stranded mRNA Sample Preparation Kit` as library kit and `ribo-depletion` as library selection in all 31 rows. The protocol text names the TruSeq Stranded Total RNA Library Prep Gold kit.

**What NASA's record says.** In `a_OSD-463_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt`, `Parameter Value[Library Kit]` is `TruSeq Stranded mRNA Sample Preparation Kit` and `Parameter Value[Library Selection]` is `ribo-depletion` in all 31 rows. The protocol text in `i_Investigation.txt` says: "RNA ribo depletion and library preparation was done with Illumina TruSeq Stranded Total RNA Library Prep Gold". OSD-576, of the same mission, records `Illumina TruSeq Stranded Total RNA Library Prep Gold` as its kit.

**What the data show.** The RNAs of RNase P (Rpph1) and RNase MRP (Rmrp) have no poly-A tail. In the comparison studies below, libraries recorded as poly-A selected hold few of them and libraries recorded as ribo-depleted usually hold many. We summed their counts in NASA's RSEM count table of each study and divided by the library's total. In `GLDS-463_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` the median over the 31 libraries is 1,804.6 per million (lowest library 483.8). For comparison we computed the same number for all 105 mouse studies with an RSEM count table in our copy. Leaving out the three studies of R4-003 to R4-005, 4 studies whose rows give both values and 2 without the field: in 72 studies whose assay table says ribo-depletion the study median lies between 81.9 (OSD-254) and 37,597.6 (OSD-506) per million, and in 24 whose table says polyA enrichment between 0.0 and 80.1 (OSD-611). The two groups come close at about 80, so the measure does not divide them cleanly there; the value of this study lies far from that edge. All 105 studies are in [tables/library_selection_and_non_polyA_RNAs.csv](tables/library_selection_and_non_polyA_RNAs.csv).

**How it was checked.** The three fields were read again from NASA's live service on 29 December 2026.

**What it does not show.** Which kit was used.

**What NASA could do.** Please reconcile the assay kit field with the Total RNA Gold kit named in the protocol. The protocol names Total RNA Gold. The marker counts are compatible with ribo-depletion.

**Related findings already sent.** None on this field. Other findings concern other fields of this study.

**Status.** Stands.

### R4-006. OSD-100 and OSD-102: the sequencing instrument counts up from HiSeq 4001 to HiSeq 4011 in the whole-genome bisulfite assay tables

**Studies.** OSD-100, OSD-102

**Samples.** 11 of 12 rows of OSD-100; 11 of 12 rows of OSD-102

**Finding.** In the whole-genome bisulfite assay tables of OSD-100 and OSD-102 the sequencing instrument reads `Illumina HiSeq 4000` in the first row and `Illumina HiSeq 4001` to `Illumina HiSeq 4011` in the other eleven.

**What NASA's record says.** In `a_OSD-100_dna-methylation-profiling_whole-genome-bisulfite-sequencing.txt` (OSD-100) and `a_OSD-102_dna-methylation-profiling_whole-genome-bisulfite-sequencing_Illumina.txt` (OSD-102), `Parameter Value[sequencing instrument]` is `Illumina HiSeq 4000` in the first sample row. In table lines 3 to 13 it runs from `Illumina HiSeq 4001` to `Illumina HiSeq 4011` in both tables.

**What the other record shows.** The suffix increments by one in successive rows. Every affected cell, with its line, column number and present value, is listed in [tables/sheet_cells_counting_up.csv](tables/sheet_cells_counting_up.csv). The RNA sequencing assay tables of the same two studies give one instrument for all rows.

**How it was checked.** Read in our copy and again from NASA's live service on 29 December 2026.

**What it does not show.** Nothing about the data.

**What NASA could do.** Please confirm whether all 22 affected instrument cells should read `Illumina HiSeq 4000`.

**Related findings already sent.** None on this field.

**Status.** Stands.

### R4-007. OSD-245: the sequencing instrument counts up from NovaSeq 6001 to NovaSeq 6006 in six rows, and NASA's QC table repeats it

**Studies.** OSD-245

**Samples.** Mmus_C57-6T_LVR_GC_LAR_Rep4_G5; Mmus_C57-6T_LVR_GC_LAR_Rep5_G7; Mmus_C57-6T_LVR_GC_LAR_Rep6_G8; Mmus_C57-6T_LVR_GC_LAR_Rep7_G9; Mmus_C57-6T_LVR_GC_LAR_Rep8_G2; Mmus_C57-6T_LVR_GC_LAR_Rep9_G3

**Finding.** In the assay table of OSD-245 the sequencing instrument reads `Illumina NovaSeq 6000` in 53 rows and `Illumina NovaSeq 6001` to `Illumina NovaSeq 6006` in six adjacent rows. NASA's QC table carries the same six values.

**What NASA's record says.** In `a_OSD-245_transcription-profiling_rna-sequencing-(rna-seq)_Illumina NovaSeq 6000.txt`, `Parameter Value[sequencing instrument]` is `Illumina NovaSeq 6000` in 53 of 59 rows. In table lines 15 to 20 (samples `Mmus_C57-6T_LVR_GC_LAR_Rep4_G5` to `Mmus_C57-6T_LVR_GC_LAR_Rep9_G3`) it runs from `Illumina NovaSeq 6001` to `Illumina NovaSeq 6006`.

**What the other record shows.** The suffix increments by one in successive rows. Every affected cell, with its line, column number and present value, is listed in [tables/sheet_cells_counting_up.csv](tables/sheet_cells_counting_up.csv). In `GLDS-245_rna_seq_qc_metrics_GLbulkRNAseq.csv` the column `sequencing_instrument` holds the same six values for the same six samples.

**How it was checked.** The assay table was read in our copy and again from NASA's live service on 29 December 2026. The QC table was read in our copy of 17 December 2026.

**What it does not show.** Nothing about the data.

**What NASA could do.** Please confirm the instrument model and, if appropriate, correct both the assay and derived QC tables.

**Related findings already sent.** Other findings concern other fields of this study (dates, spike-in mix).

**Status.** Stands.

### R4-008. OSD-321: the QA instrument counts up from Bioanalyzer 2101 to Bioanalyzer 2143

**Studies.** OSD-321

**Samples.** 43 of 44 rows: GSM4486032 to GSM4486074

**Finding.** In the assay table of OSD-321 the QA instrument reads `Agilent Bioanalyzer 2100` in the first row and `Agilent Bioanalyzer 2101` to `Agilent Bioanalyzer 2143` in the other 43.

**What NASA's record says.** In `a_OSD-321_transcription-profiling_rna-sequencing-(rna-seq).txt`, `Parameter Value[QA Instrument]` is `Agilent Bioanalyzer 2100` in the first sample row (`GSM4486031`). In table lines 3 to 45 it runs from `Agilent Bioanalyzer 2101` to `Agilent Bioanalyzer 2143`.

**What the other record shows.** The suffix rises by one with the sample number; lines 14 and 15 (`GSM4486044` with 2113, `GSM4486043` with 2112) stand in exchanged order. The first cell ends in a space (`Agilent Bioanalyzer 2100 `). Every affected cell, with its line, column number and present value, is listed in [tables/sheet_cells_counting_up.csv](tables/sheet_cells_counting_up.csv). The protocol text in `i_Investigation.txt` says that RNA quality was "assessed with Agilent Bioanalyzer 2100".

**How it was checked.** Read in our copy and again from NASA's live service on 29 December 2026.

**What it does not show.** Nothing about the data.

**What NASA could do.** Please confirm the instrument model and, if appropriate, correct the 43 cells.

**Related findings already sent.** R2-066 and R2-073 concern other fields of this assay table.

**Status.** Stands.

### R4-009. OSD-832: the ontology code beside 'Not Applicable' counts up from C48661 to C48665 in five of six reference rows

**Studies.** OSD-832

**Samples.** QC NIST SRM 1950 metabolites 1; QC NIST SRM 1950 metabolites 2; QC NIST SRM 1950 metabolites 3; QC NIST SRM 1950 metabolites 4; QC NIST SRM 1950 metabolites 5

**Finding.** In the sample table of OSD-832, 50 term-accession cells in five of the six rows of the reference plasma samples (1 to 5) hold `NCIT_C48661` to `NCIT_C48665`. Elsewhere in the table the same value has `NCIT_C48660`.

**What NASA's record says.** In `s_OSD-832.txt`, table lines 63 to 67 are the rows `QC NIST SRM 1950 metabolites 1` to `5`. In each of them ten `Term Accession Number` cells, each beside a cell reading `Not Applicable`, hold `http://purl.obolibrary.org/obo/NCIT_C48661` in the first row, rising by one per row to `NCIT_C48665` in the fifth.

**What the other record shows.** The suffix increments by one in successive rows. Every affected cell, with its line, column number and present value, is listed in [tables/sheet_cells_counting_up.csv](tables/sheet_cells_counting_up.csv). In the same file 243 cells end in `NCIT_C48660`, including three other cells in each of these five rows and the row of the sixth reference sample (`QC NIST SRM 1950 metabolites 6`, line 68). These rows are reference plasma, not study subjects.

**How it was checked.** Read in our copy and again from NASA's live service on 29 December 2026.

**What it does not show.** Nothing about the data. We have not assessed downstream effects.

**What NASA could do.** Please verify that each affected accession corresponds to its adjacent term and restore `NCIT_C48660` wherever the intended term is 'Not Applicable'.

**Related findings already sent.** None on this study.

**Status.** Stands.


## Question

### R4-004. OSD-401 records polyA enrichment; two non-polyadenylated RNA markers are unusually abundant in its counts

**Studies.** OSD-401

**Samples.** all 12 rows of the assay table

**Question.** The assay table of OSD-401 gives `polyA enrichment` as library selection in all 12 rows. The two marker counts are unusually high relative to our poly-A comparison studies, warranting confirmation of the recorded preparation method.

**What NASA's record says.** In `a_OSD-401_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt`, `Parameter Value[Library Selection]` is `polyA enrichment` in all 12 rows. No library kit is recorded. The protocol text in `i_Investigation.txt` says only that libraries were prepared "using standard Illumina protocols". GEO's record of the first sample of the sheet, GSM5398358, gives its molecule as "polyA RNA", which may be where the field comes from; we read that one GEO record only.

**What the data show.** The RNAs of RNase P (Rpph1) and RNase MRP (Rmrp) have no poly-A tail. In the comparison studies below, libraries recorded as poly-A selected hold few of them and libraries recorded as ribo-depleted usually hold many. We summed their counts in NASA's RSEM count table of each study and divided by the library's total. In `GLDS-401_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` the median over the 12 libraries is 971.6 per million (lowest library 647.3). For comparison we computed the same number for all 105 mouse studies with an RSEM count table in our copy. Leaving out the three studies of R4-003 to R4-005, 4 studies whose rows give both values and 2 without the field: in 72 studies whose assay table says ribo-depletion the study median lies between 81.9 (OSD-254) and 37,597.6 (OSD-506) per million, and in 24 whose table says polyA enrichment between 0.0 and 80.1 (OSD-611). The two groups come close at about 80, so the measure does not divide them cleanly there; the value of this study lies far from that edge. All 105 studies are in [tables/library_selection_and_non_polyA_RNAs.csv](tables/library_selection_and_non_polyA_RNAs.csv).

**How it was checked.** Two separate computations from NASA's count tables agree for this study. The sheet was read again from NASA's live service on 29 December 2026.

**What it does not show.** The method that was used. An unusual or degraded poly-A preparation is not excluded.

**What NASA could check.** The library preparation of OSD-401, from the depositor.

**Related findings already sent.** R2-099 concerns the age of the mice of this study, not this field.

**Status.** Question.
