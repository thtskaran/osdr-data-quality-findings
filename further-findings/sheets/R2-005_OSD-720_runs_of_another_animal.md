# R2-005, 8 of 60 OSD-720 samples are linked to another animal's sequencing run

*Finding R2-005 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-005 |
| Working id (needed only to find the evidence files) | A05 |
| Studies | [OSD-720](https://osdr.nasa.gov/bio/repo/data/studies/OSD-720) |
| Seriousness | 1 |
| Where the error is | NASA's record, on the depositors' record alone; to be confirmed by the depositor |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-720_runs_of_another_animal.py](../../verification-kit/OSD-720_runs_of_another_animal.py) |
| Evidence sheets | [A05.md](../evidence/fourth-batch/claims/A05.md), [V3.md](../evidence/fifth-batch/claims/V3.md), [E3.md](../evidence/fourth-batch-x8/claims/E3.md) |

## What is wrong

For 8 of 60 samples NASA's run sheet and assay table name the sequencing files (by SRA sample accession, an SRS number) of a different animal, and NASA's own quality table gives for each of them the read count of that other run, not of the sample's own run. Six of the 8 are three pairs of animals whose files are exchanged inside one group of the run sheet (same 'Factor Value[Sex]', 'Factor Value[Ionizing Radiation]' and time); two are samples whose files belong to an animal that is not among the 60 samples of this study.

## Where

Study OSD-720 (its processed files are named GLDS-699). Run sheet GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Sample Name', 'Source Name', 'read1_path' and 'read2_path' (the SRS number in the file name); assay table column 'Raw Data File'; quality table GLDS-699_rna_seq_qc_metrics_GLbulkRNAseq.csv, columns 'sample', 'read_depth' and 'raw_total_sequences_f'. 8 of 60 rows: GSM8394930 (M9) and GSM8394931 (M10); GSM8394989 (F28) and GSM8394990 (F29); GSM8394998 (F37) and GSM8394999 (F38); GSM8394937 (M16); GSM8394971 (F10).

## What NASA's record says

Run sheet 'read1_path' for GSM8394930 names SRS21984501 ('GLDS-699_rna-seq_SRS21984501_R1_raw.fastq.gz'), for GSM8394931 SRS21984502, GSM8394937 SRS21984508, GSM8394971 SRS21984542, GSM8394989 SRS21984560, GSM8394990 SRS21984561, GSM8394998 SRS21984569, GSM8394999 SRS21984570. The quality table gives 'read_depth' 19,742,987 for GSM8394930, 21,278,290 for GSM8394931, 23,315,764 for GSM8394937, 23,833,896 for GSM8394971, 24,812,444 for GSM8394989, 22,799,282 for GSM8394990, 23,846,528 for GSM8394998 and 20,149,937 for GSM8394999. Run-sheet factors: GSM8394937 is 'Male', 'cesium-137 gamma radiation', '440 day'; GSM8394971 is 'Female', 'sham-irradiated', '440 day'.

## What the independent source says

Gene Expression Omnibus (GEO) series GSE272168 and European Nucleotide Archive (ENA) project PRJNA1135248 (one run per sample; the SRS numbers below are the SRA sample accessions that ENA lists for those runs), read on 20 December 2026 (UTC). The archive gives GSM8394930 (title M9) SRS21984502 and 21,278,290 reads, and gives SRS21984501 to GSM8394931 (M10, 19,742,987 reads). In the same way: GSM8394937 (M16) has SRS21984507 (23,273,501 reads) and SRS21984508 belongs to GSM8394936 (M15, 23,315,764 reads); GSM8394971 (F10) has SRS21984543 (23,405,477) and SRS21984542 belongs to GSM8394972 (F11, 23,833,896); GSM8394989 (F28) has SRS21984561 (22,799,282) and SRS21984560 belongs to GSM8394990 (F29, 24,812,444); GSM8394998 (F37) has SRS21984570 (20,149,937) and SRS21984569 belongs to GSM8394999 (F38, 23,846,528). GEO records for the two samples outside the study: GSM8394936 (M15) 'diet: Western', 'field: Sham', 'dose: 0 cGy'; GSM8394972 (F11) 'diet: Western', 'field: Sham', 'dose: 0 cGy'. GSM8394937 (M16) is 'diet: Normal', 'field: Gamma', 'dose: 100 cGy'; GSM8394971 (F10) is 'diet: Normal', 'field: Sham', 'dose: 0 cGy'.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-005_OSD-720_run_links.csv](../tables/R2-005_OSD-720_run_links.csv).

| row_key_sample_name | source_name_animal | study | file | column | present_value | requested_value | sample_accession | run_nasa_attaches | archive_sample_that_owns_that_run | run_archive_gives_this_sample | srs_archive_gives_this_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GSM8394930 | M9 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984501 | SRS21984502 | GSM8394930 | SRR29811206 | GSM8394931 | SRR29811207 | SRS21984502 |
| GSM8394931 | M10 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984502 | SRS21984501 | GSM8394931 | SRR29811207 | GSM8394930 | SRR29811206 | SRS21984501 |
| GSM8394937 | M16 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984508 | SRS21984507 | GSM8394937 | SRR29811201 | GSM8394936 | SRR29811200 | SRS21984507 |
| GSM8394971 | F10 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984542 | SRS21984543 | GSM8394971 | SRR29811165 | GSM8394972 | SRR29811166 | SRS21984543 |
| GSM8394989 | F28 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984560 | SRS21984561 | GSM8394989 | SRR29811147 | GSM8394990 | SRR29811148 | SRS21984561 |
| GSM8394990 | F29 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984561 | SRS21984560 | GSM8394990 | SRR29811148 | GSM8394989 | SRR29811147 | SRS21984560 |
| GSM8394998 | F37 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984569 | SRS21984570 | GSM8394998 | SRR29811138 | GSM8394999 | SRR29811139 | SRS21984570 |
| GSM8394999 | F38 | OSD-720 | GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS21984570 | SRS21984569 | GSM8394999 | SRR29811139 | GSM8394998 | SRR29811138 | SRS21984569 |

Table file: [R2-005_OSD-720_run_links.csv](../tables/R2-005_OSD-720_run_links.csv)

## Where the error is, in our judgement

**NASA's record, on the depositors' record alone; to be confirmed by the depositor.**

Basis: NASA's record against the depositors' record alone.

## How we know

For 52 of 60 samples the SRS number in NASA's run sheet is the one the archive gives that sample, and in all 60 NASA's read count equals the archive read count of the run NASA names. For the 8 samples above the named run is the archive's run of another GSM. In NASA's run sheet the SRS number of every one of the 60 rows equals the GSM number plus 13,589,571; in the archive this holds for 52 of the 60 samples and not for these 8. This does not show which assignment is right. We take the archive's assignment as the reference; the limit that this sets is stated under Limits.

## What is built on it

A NASA processed result is built on it: GLDS-699_rna_seq_qc_metrics_GLbulkRNAseq.csv gives each of the 8 samples the read count of the other run (shown for 8 of 8 rows). The count tables (RSEM, STAR, normalized, VST) and the differential expression tables are produced from the same raw files; we infer that they hold the other animal's reads but did not recount. For six of the samples (three pairs inside one group of the run sheet) the group means do not change but the identity of the two animals does. GSM8394937 is labelled 'cesium-137 gamma radiation' but its reads are those of GSM8394936, a sham-irradiated animal in GEO. GSM8394971 is labelled sham, as is F11 whose run it holds, but GEO gives them different diets, and diet is not a factor of this study's run sheet.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 8 of 60 samples name an SRS that the archive gives to another GSM; 52 of 60 agree. |
| Second, independent check | Confirmed (8 of 60). For all 60 samples NASA's read depth equals the ENA read count of the run NASA names; for the 8 it differs from the read count of the sample's own run. For example GSM8394930: NASA 19,742,987, archive run of GSM8394930 21,278,290, archive run of GSM8394931 19,742,987. |
| Defence review | Stands. The strongest objection is that the archive, not NASA's table, may have exchanged the animals; NASA's own read counts equal the other sample's archive count to the read, and this cannot be tested further. The 6 exchanges inside one group do not change group means; GSM8394937 and GSM8394971 are the ones that matter. |
| Reprocessing with corrected labels | Could not decide. GSM8394937 and GSM8394971 were predicted to be among the 5 samples of 60 farthest from their labelled group; they ranked 22 and 13. A diet signature cannot be built because NASA's table holds no undisputed Western-diet animal, and the radiation signature gave a leave-one-out error of 3 of 7, above the limit of 35% fixed in advance. |
| Read-level comparison | 8 of 8 disputed NASA raw files are identical, in order and sequence (4,000 reads, both mates, both the sample-named file and the run sheet's input file), to the archive run of a different sample, and 0.0% identical to the run the archive gives that sample; For the 52 correctly attached samples, 52 of 52 sample-named files are identical to their own run, and the run sheet's input file, read for 10 of them, is identical to their own run in 10 of 10. Unrelated runs are identical in at most 0.03% of reads. This shows that NASA's file for each sample is the archive's run of a different sample; it does not show which sample a run belongs to, which rests on the archive's record (GEO, BioSample and ENA). Only the first 350 KB of each file was compared (4,000 reads of read 1 from NASA; 1,000 to 4,000 from the archive), read by read in order. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: exactly 8 of the 60 run-sheet rows have an SRS different from the one ENA gives that GSM. |

## Limits

The archive's assignment of runs to samples (GEO, BioSample and ENA, which are records of one deposit) is the reference, and no line independent of it was available: read-level identity and read counts show what NASA's files contain, not which animal or sample the reads came from. The archive could therefore itself be in error. Only the first 350 KB of each file was compared, so a file could in principle differ after those reads.

## Check it yourself

1. In study OSD-720 open GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv, row 'GSM8394930' (Source Name 'M9'): 'read1_path' contains SRS21984501.
2. On ENA open run SRR29811207 (an SRA run accession): its experiment title reads 'Illumina NovaSeq 6000 sequencing: GSM8394930: M9 Mus musculus RNA-Seq', it belongs to SRA sample SRS21984502, and it has 21,278,290 reads.
3. On ENA open run SRR29811206: experiment title 'Illumina NovaSeq 6000 sequencing: GSM8394931: M10 Mus musculus RNA-Seq', SRA sample SRS21984501, 19,742,987 reads. So SRS21984501, which NASA's run sheet gives to M9, is M10's run in the archive.
4. On GEO open GSM8394937: title M16, 'field: Gamma'. The run sheet gives it SRS21984508, which on ENA is run SRR29811201 of GSM8394936 (M15, 'field: Sham' on GEO).

## Correction requested

Rows are keyed by 'Sample Name'. In GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'read1_path' and 'read2_path', and in a_OSD-720_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt, column 'Raw Data File', the file names have the form 'GLDS-699_rna-seq_<SRS>_R1_raw.fastq.gz' and '_R2_raw.fastq.gz'. Change <SRS> from the present to the requested SRA sample accession: GSM8394930 SRS21984501 to SRS21984502 (run SRR29811207); GSM8394931 SRS21984502 to SRS21984501 (run SRR29811206); GSM8394937 SRS21984508 to SRS21984507 (run SRR29811200); GSM8394971 SRS21984542 to SRS21984543 (run SRR29811166); GSM8394989 SRS21984560 to SRS21984561 (run SRR29811148); GSM8394990 SRS21984561 to SRS21984560 (run SRR29811147); GSM8394998 SRS21984569 to SRS21984570 (run SRR29811139); GSM8394999 SRS21984570 to SRS21984569 (run SRR29811138). Hosting, checked against the study's file list on 20 December 2026: for GSM8394930, GSM8394931, GSM8394989, GSM8394990, GSM8394998 and GSM8394999 (12 of 16 requested files, R1 and R2) the requested files are already hosted in OSD-720, so only the names in the run sheet and assay table change. For GSM8394937 (SRS21984507, run SRR29811200) and GSM8394971 (SRS21984543, run SRR29811166) the requested files, R1 and R2, are not in the study's file list, because they are runs of animals that are not among the 60 samples; NASA would have to obtain them from the archive and add them. We ask first that NASA confirm the assignment with the depositors, because the archive's assignment is our reference; if it is confirmed, apply the change. Then regenerate GLDS-699_rna_seq_qc_metrics_GLbulkRNAseq.csv, GLDS-699_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-699_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-699_rna_seq_Normalized_Counts_GLbulkRNAseq.csv, GLDS-699_rna_seq_VST_Counts_GLbulkRNAseq.csv, GLDS-699_rna_seq_differential_expression_GLbulkRNAseq.csv, and the rRNArm variants of the count and differential expression tables (for example GLDS-699_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv).

## Open for the depositing laboratory

Confirmation by the depositors (GEO series GSE272168) that the runs are assigned to the samples as listed in the archive: for example run SRR29811207 to sample GSM8394930 (M9) and run SRR29811206 to sample GSM8394931 (M10).

## Script and evidence

Script on the live record: [OSD-720_runs_of_another_animal.py](../../verification-kit/OSD-720_runs_of_another_animal.py). Evidence sheets: [A05.md](../evidence/fourth-batch/claims/A05.md), [V3.md](../evidence/fifth-batch/claims/V3.md), [E3.md](../evidence/fourth-batch-x8/claims/E3.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
