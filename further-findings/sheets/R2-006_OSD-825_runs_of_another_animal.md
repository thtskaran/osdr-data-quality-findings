# R2-006, 11 of 40 OSD-825 samples are linked to another animal's sequencing run

*Finding R2-006 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-006 |
| Working id (needed only to find the evidence files) | A06 |
| Studies | [OSD-825](https://osdr.nasa.gov/bio/repo/data/studies/OSD-825) |
| Seriousness | 1 |
| Where the error is | NASA's record, on the depositors' record alone; to be confirmed by the depositor |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-825_runs_of_another_animal.py](../../verification-kit/OSD-825_runs_of_another_animal.py) |
| Evidence sheets | [A06.md](../evidence/fourth-batch/claims/A06.md), [LA21.md](../evidence/label-reading/verification_A/claims/LA21.md), [E5.md](../evidence/fourth-batch-x8/claims/E5.md) |

## What is wrong

For 11 of 40 samples NASA's run sheet and assay table name the sequencing files (by SRA sample accession, an SRS number) of another animal's run, and NASA's own quality table gives for each of them the read count of that other run. Eight of the 11 are four pairs of animals whose runs are exchanged with each other inside one diet group. Of the other three, GSM8394971 and GSM8394972 hold each other's runs and are in different diet groups of the run sheet, and GSM8394936 holds the run of GSM8394937, an animal of the other diet that is not among the 40 samples.

## Where

Study OSD-825 (its processed files are named GLDS-701). Run sheet GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Sample Name', 'Source Name', 'read1_path' and 'read2_path' (SRS number in the file name) and 'Factor Value[Diet]'; assay table column 'Raw Data File'; quality table GLDS-701_rna_seq_qc_metrics_GLbulkRNAseq.csv, columns 'sample', 'read_depth' and 'raw_total_sequences_f'. 11 of 40 rows: GSM8394930 (M9) and GSM8394931 (M10); GSM8394989 (F28) and GSM8394990 (F29); GSM8394992 (F31) and GSM8394993 (F32); GSM8394995 (F34) and GSM8394996 (F35); GSM8394936 (M15); GSM8394971 (F10) and GSM8394972 (F11).

## What NASA's record says

Run sheet 'read1_path' names SRS21984501 for GSM8394930, SRS21984502 for GSM8394931, SRS21984507 for GSM8394936, SRS21984542 for GSM8394971, SRS21984543 for GSM8394972, SRS21984560 for GSM8394989, SRS21984561 for GSM8394990, SRS21984563 for GSM8394992, SRS21984564 for GSM8394993, SRS21984566 for GSM8394995, SRS21984567 for GSM8394996. 'read_depth' in the quality table: GSM8394936 23,273,501; GSM8394971 23,833,896; GSM8394972 23,405,477; GSM8394992 22,641,417; GSM8394993 24,457,072; GSM8394995 23,475,732; GSM8394996 21,792,417; GSM8394930 19,742,987; GSM8394931 21,278,290; GSM8394989 24,812,444; GSM8394990 22,799,282. Factor Value[Diet]: GSM8394936 'Western Diet', GSM8394971 'Normal Diet', GSM8394972 'Western Diet'.

## What the independent source says

Gene Expression Omnibus (GEO) series GSE272168 and European Nucleotide Archive (ENA) project PRJNA1135248 (one run per sample; the SRS numbers below are the SRA sample accessions that ENA lists for those runs), read on 20 December 2026 (UTC). The archive gives GSM8394936 (M15) SRS21984508 (23,315,764 reads) and SRS21984507 (23,273,501 reads) belongs to GSM8394937 (M16, 'diet: Normal'); GSM8394971 (F10, 'diet: Normal') has SRS21984543 (23,405,477) and GSM8394972 (F11, 'diet: Western') has SRS21984542 (23,833,896), so these two are exchanged; GSM8394992 (F31) has SRS21984564 (24,457,072) and GSM8394993 (F32) SRS21984563 (22,641,417); GSM8394995 (F34) has SRS21984567 (21,792,417) and GSM8394996 (F35) SRS21984566 (23,475,732); GSM8394930 (M9) has SRS21984502 (21,278,290) and GSM8394931 (M10) SRS21984501 (19,742,987); GSM8394989 (F28) has SRS21984561 (22,799,282) and GSM8394990 (F29) SRS21984560 (24,812,444). GEO for GSM8394936 (M15): 'diet: Western'.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-006_OSD-825_run_links.csv](../tables/R2-006_OSD-825_run_links.csv).

| row_key_sample_name | source_name_animal | study | file | column | present_value | requested_value | sample_accession | run_nasa_attaches | archive_sample_that_owns_that_run | run_archive_gives_this_sample | srs_archive_gives_this_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GSM8394930 | M9 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984501 | SRS21984502 | GSM8394930 | SRR29811206 | GSM8394931 | SRR29811207 | SRS21984502 |
| GSM8394931 | M10 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984502 | SRS21984501 | GSM8394931 | SRR29811207 | GSM8394930 | SRR29811206 | SRS21984501 |
| GSM8394936 | M15 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984507 | SRS21984508 | GSM8394936 | SRR29811200 | GSM8394937 | SRR29811201 | SRS21984508 |
| GSM8394971 | F10 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984542 | SRS21984543 | GSM8394971 | SRR29811165 | GSM8394972 | SRR29811166 | SRS21984543 |
| GSM8394972 | F11 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984543 | SRS21984542 | GSM8394972 | SRR29811166 | GSM8394971 | SRR29811165 | SRS21984542 |
| GSM8394989 | F28 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984560 | SRS21984561 | GSM8394989 | SRR29811147 | GSM8394990 | SRR29811148 | SRS21984561 |
| GSM8394990 | F29 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984561 | SRS21984560 | GSM8394990 | SRR29811148 | GSM8394989 | SRR29811147 | SRS21984560 |
| GSM8394992 | F31 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984563 | SRS21984564 | GSM8394992 | SRR29811144 | GSM8394993 | SRR29811145 | SRS21984564 |
| GSM8394993 | F32 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984564 | SRS21984563 | GSM8394993 | SRR29811145 | GSM8394992 | SRR29811144 | SRS21984563 |
| GSM8394995 | F34 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984566 | SRS21984567 | GSM8394995 | SRR29811141 | GSM8394996 | SRR29811142 | SRS21984567 |
| GSM8394996 | F35 | OSD-825 | GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984567 | SRS21984566 | GSM8394996 | SRR29811142 | GSM8394995 | SRR29811141 | SRS21984566 |

Table file: [R2-006_OSD-825_run_links.csv](../tables/R2-006_OSD-825_run_links.csv)

## Where the error is, in our judgement

**NASA's record, on the depositors' record alone; to be confirmed by the depositor.**

Basis: NASA's record against the depositors' record alone.

## How we know

In all 40 rows NASA's read count equals the archive read count of the run NASA names; for 29 rows the named run is the sample's own, for 11 it is another GSM's. In NASA's run sheet the SRS number of every one of the 40 rows equals the GSM number plus 13,589,571; in the archive this holds for 29 of the 40 samples and not for these 11. This does not show which assignment is right. We take the archive's assignment as the reference; the limit that this sets is stated under Limits.

## What is built on it

A NASA processed result is built on it: GLDS-701_rna_seq_qc_metrics_GLbulkRNAseq.csv gives each of the 11 samples the read count of the other run (shown for 11 of 11 rows). The count tables (RSEM, STAR, normalized, VST) and the differential expression tables are produced from the same raw files; we infer that they hold the other animal's reads but did not recount. Three rows cross the diet group of the run sheet: GSM8394936 (Western Diet) holds the run of M16 (Normal diet in GEO), GSM8394971 (Normal Diet) holds the run of F11 (Western), GSM8394972 (Western Diet) holds the run of F10 (Normal); in a comparison of diets these three samples may therefore sit in the wrong group. The other 8 stay inside one 'Factor Value[Diet]' group, so group means do not change but animal identity does.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 11 of 40 samples name an SRS that the archive gives to another GSM; 29 of 40 agree. |
| Second, independent check | Confirmed (11 of 40). NASA's read depth equals the ENA read count of the NASA-named run in 40 of 40 rows and differs from the count of the sample's own run in the 11. |
| Defence review | Stands. The strongest objection is the same as for OSD-720: the archive, not NASA's table, may have exchanged the animals; NASA's own read counts equal the other sample's archive count to the read, and this cannot be tested further. |
| Read-level comparison | 11 of 11 disputed NASA raw files are identical, in order and sequence (4,000 reads, both mates, both the sample-named file and the run sheet's input file), to the archive run of a different sample, and 0.0% identical to the run the archive gives that sample; For the 29 correctly attached samples, 29 of 29 sample-named files are identical to their own run, and the run sheet's input file, read for 5 of them, is identical to their own run in 5 of 5. Unrelated runs are identical in at most 0.03% of reads. This shows that NASA's file for each sample is the archive's run of a different sample; it does not show which sample a run belongs to, which rests on the archive's record (GEO, BioSample and ENA). Only the first 350 KB of each file was compared (4,000 reads of read 1 from NASA; 1,000 to 4,000 from the archive), read by read in order. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: exactly 11 of the 40 run-sheet rows have an SRS different from the one ENA gives that GSM. |

## Limits

The archive's assignment of runs to samples (GEO, BioSample and ENA, which are records of one deposit) is the reference, and no line independent of it was available: read-level identity and read counts show what NASA's files contain, not which animal or sample the reads came from. The archive could therefore itself be in error. Only the first 350 KB of each file was compared, so a file could in principle differ after those reads.

## Check it yourself

1. In study OSD-825 open GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv, row 'GSM8394936' (Source Name 'M15'): 'Factor Value[Diet]' is 'Western Diet' and 'read1_path' contains SRS21984507.
2. On ENA open run SRR29811200 (an SRA run accession): its experiment title reads 'Illumina NovaSeq 6000 sequencing: GSM8394937: M16 Mus musculus RNA-Seq' and it belongs to SRA sample SRS21984507. On GEO, GSM8394937 says 'diet: Normal'.
3. On ENA open run SRR29811201: experiment title 'Illumina NovaSeq 6000 sequencing: GSM8394936: M15 Mus musculus RNA-Seq', SRA sample SRS21984508, 23,315,764 reads. So SRS21984507, which NASA's run sheet gives to M15, is M16's run in the archive.

## Correction requested

Rows are keyed by 'Sample Name'. In GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'read1_path' and 'read2_path', and in a_OSD-825_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt, column 'Raw Data File', the file names have the form 'GLDS-701_rna-seq_<SRS>_R1_raw.fastq.gz' and '_R2_raw.fastq.gz'. Change <SRS> from the present to the requested SRA sample accession: GSM8394930 SRS21984501 to SRS21984502 (run SRR29811207); GSM8394931 SRS21984502 to SRS21984501 (run SRR29811206); GSM8394936 SRS21984507 to SRS21984508 (run SRR29811201); GSM8394971 SRS21984542 to SRS21984543 (run SRR29811166); GSM8394972 SRS21984543 to SRS21984542 (run SRR29811165); GSM8394989 SRS21984560 to SRS21984561 (run SRR29811148); GSM8394990 SRS21984561 to SRS21984560 (run SRR29811147); GSM8394992 SRS21984563 to SRS21984564 (run SRR29811145); GSM8394993 SRS21984564 to SRS21984563 (run SRR29811144); GSM8394995 SRS21984566 to SRS21984567 (run SRR29811142); GSM8394996 SRS21984567 to SRS21984566 (run SRR29811141). Hosting, checked against the study's file list on 20 December 2026: for the 10 samples other than GSM8394936 (20 of 22 requested files, R1 and R2) the requested files are already hosted in OSD-825, so only the names in the run sheet and assay table change. For GSM8394936 (SRS21984508, run SRR29811201) the requested files, R1 and R2, are not in the study's file list, because that run belongs to an animal that is not among the 40 samples; NASA would have to obtain them from the archive and add them. We ask first that NASA confirm the assignment with the depositors, because the archive's assignment is our reference; if it is confirmed, apply the change. Then regenerate GLDS-701_rna_seq_qc_metrics_GLbulkRNAseq.csv, GLDS-701_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-701_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-701_rna_seq_Normalized_Counts_GLbulkRNAseq.csv, GLDS-701_rna_seq_VST_Counts_GLbulkRNAseq.csv, GLDS-701_rna_seq_differential_expression_GLbulkRNAseq.csv, and the rRNArm variants of the count and differential expression tables (for example GLDS-701_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv).

## Open for the depositing laboratory

Confirmation by the depositors (GEO series GSE272168) that the runs are assigned to the samples as listed in the archive: for example run SRR29811201 to sample GSM8394936 (M15, 'diet: Western') and run SRR29811200 to sample GSM8394937 (M16, 'diet: Normal').

## Script and evidence

Script on the live record: [OSD-825_runs_of_another_animal.py](../../verification-kit/OSD-825_runs_of_another_animal.py). Evidence sheets: [A06.md](../evidence/fourth-batch/claims/A06.md), [LA21.md](../evidence/label-reading/verification_A/claims/LA21.md), [E5.md](../evidence/fourth-batch-x8/claims/E5.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
