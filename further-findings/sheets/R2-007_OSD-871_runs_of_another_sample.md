# R2-007, 13 of 23 OSD-871 organoid samples are linked to another sample's sequencing run

*Finding R2-007 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-007 |
| Working id (needed only to find the evidence files) | A07 |
| Studies | [OSD-871](https://osdr.nasa.gov/bio/repo/data/studies/OSD-871) |
| Seriousness | 1 |
| Where the error is | NASA's record, on the depositors' record alone; to be confirmed by the depositor |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-871_runs_of_another_sample.py](../../verification-kit/OSD-871_runs_of_another_sample.py) |
| Evidence sheets | [A07.md](../evidence/fourth-batch/claims/A07.md), [LA22.md](../evidence/label-reading/verification_A/claims/LA22.md), [E4.md](../evidence/fourth-batch-x8/claims/E4.md) |

## What is wrong

For 13 of 23 samples NASA's run sheet and assay table name the sequencing files (by SRA sample accession, an SRS number) of another sample's run, and NASA's own quality table gives for each of them the read count of that other run. For six of the 13 the run belongs, in the archive, to a sample with the opposite microglia condition.

## Where

Study OSD-871 (its processed files are named GLDS-720). Run sheet GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Sample Name', 'Source Name', 'read1_path' (the SRS number in the file name) and 'Factor Value[Co-culture]'; assay table column 'Raw Data File'; quality table GLDS-720_rna_seq_qc_metrics_GLbulkRNAseq.csv, columns 'sample', 'read_depth' and 'raw_total_sequences_f'. 13 of 23 rows: GSM8115914, GSM8115915, GSM8115918, GSM8115919, GSM8115920, GSM8115921, GSM8115922, GSM8115924, GSM8115925, GSM8115930, GSM8115931, GSM8115932, GSM8115933. The six that cross the microglia condition: GSM8115919, GSM8115920, GSM8115930, GSM8115931, GSM8115932, GSM8115933.

## What NASA's record says

Run sheet 'read1_path' names SRS20597275 for GSM8115914, SRS20597276 for GSM8115915, SRS20597279 for GSM8115918, SRS20597280 for GSM8115919, SRS20597281 for GSM8115920, SRS20597282 for GSM8115921, SRS20597283 for GSM8115922, SRS20597285 for GSM8115924, SRS20597286 for GSM8115925, SRS20597307 for GSM8115930, SRS20597308 for GSM8115931, SRS20597309 for GSM8115932, SRS20597310 for GSM8115933. 'Factor Value[Co-culture]' of the six crossing rows: GSM8115919 'without microglia', GSM8115920 'with microglia', GSM8115930 'without microglia', GSM8115931 'without microglia', GSM8115932 'with microglia', GSM8115933 'with microglia'. 'read_depth' in the quality table: GSM8115919 47,381,771; GSM8115920 41,232,070; GSM8115930 44,513,718; GSM8115931 44,421,335; GSM8115932 46,298,619; GSM8115933 45,886,061.

## What the independent source says

Gene Expression Omnibus (GEO) series GSE259421 (BioProject PRJNA1081455) and the read-run table of the European Nucleotide Archive (ENA) (the SRS numbers below are the SRA sample accessions that ENA lists for the runs), read on 20 December 2026 (UTC). The archive gives GSM8115919 (title 'Subject4, Dopaminergic organoid, without microglia, Ground4') SRS20597279 (40,539,619 reads), and SRS20597280 (47,381,771 reads) belongs to GSM8115920 (title 'Subject4, Dopaminergic organoid, with microglia, Ground1'); GSM8115920 has SRS20597280 and NASA's SRS20597281 (41,232,070 reads) belongs to GSM8115918 ('Subject4, Dopaminergic organoid, without microglia, Ground3'). GSM8115930 ('Subject4, Dopaminergic organoid, without microglia, LEO3') has SRS20597310 and NASA's SRS20597307 (44,513,718 reads) belongs to GSM8115932 ('Subject4, Dopaminergic organoid, with microglia , LEO1' (as written: two spaces after the first comma and a space before the second)); GSM8115931 ('Subject4, Dopaminergic organoid, without microglia, LEO4') has SRS20597309 and NASA's SRS20597308 (44,421,335 reads) belongs to GSM8115933 ('Subject4, Dopaminergic organoid, with microglia, LEO2'); GSM8115932 has SRS20597307 and NASA's SRS20597309 (46,298,619) belongs to GSM8115931; GSM8115933 has SRS20597308 and NASA's SRS20597310 (45,886,061) belongs to GSM8115930. The other seven rows: GSM8115914 has SRS20597276 and GSM8115915 SRS20597275 (exchanged); GSM8115918 has SRS20597281 (NASA names the run of GSM8115919); GSM8115921 has SRS20597283 and GSM8115922 SRS20597282 (exchanged); GSM8115924 has SRS20597286 and GSM8115925 SRS20597285 (exchanged).

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-007_OSD-871_run_links.csv](../tables/R2-007_OSD-871_run_links.csv).

| row_key_sample_name | source_name_animal | study | file | column | present_value | requested_value | sample_accession | run_nasa_attaches | archive_sample_that_owns_that_run | run_archive_gives_this_sample | srs_archive_gives_this_sample |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GSM8115914 | Subject 3 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597275 | SRS20597276 | GSM8115914 | SRR28128307 | GSM8115915 | SRR28128308 | SRS20597276 |
| GSM8115915 | Subject 3 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597276 | SRS20597275 | GSM8115915 | SRR28128308 | GSM8115914 | SRR28128307 | SRS20597275 |
| GSM8115918 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597279 | SRS20597281 | GSM8115918 | SRR28128303 | GSM8115919 | SRR28128304 | SRS20597281 |
| GSM8115919 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597280 | SRS20597279 | GSM8115919 | SRR28128302 | GSM8115920 | SRR28128303 | SRS20597279 |
| GSM8115920 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597281 | SRS20597280 | GSM8115920 | SRR28128304 | GSM8115918 | SRR28128302 | SRS20597280 |
| GSM8115921 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597282 | SRS20597283 | GSM8115921 | SRR28128300 | GSM8115922 | SRR28128301 | SRS20597283 |
| GSM8115922 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597283 | SRS20597282 | GSM8115922 | SRR28128301 | GSM8115921 | SRR28128300 | SRS20597282 |
| GSM8115924 | Subject 3 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597285 | SRS20597286 | GSM8115924 | SRR28128297 | GSM8115925 | SRR28128298 | SRS20597286 |
| GSM8115925 | Subject 3 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597286 | SRS20597285 | GSM8115925 | SRR28128298 | GSM8115924 | SRR28128297 | SRS20597285 |
| GSM8115930 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597307 | SRS20597310 | GSM8115930 | SRR28128274 | GSM8115932 | SRR28128276 | SRS20597310 |
| GSM8115931 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597308 | SRS20597309 | GSM8115931 | SRR28128273 | GSM8115933 | SRR28128275 | SRS20597309 |
| GSM8115932 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597309 | SRS20597307 | GSM8115932 | SRR28128275 | GSM8115931 | SRR28128274 | SRS20597307 |
| GSM8115933 | Subject 4 | OSD-871 | GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv (columns read1_path, read2_path) and a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt (column Raw Data File) | SRS number in the raw file names | SRS20597310 | SRS20597308 | GSM8115933 | SRR28128276 | GSM8115930 | SRR28128273 | SRS20597308 |

Table file: [R2-007_OSD-871_run_links.csv](../tables/R2-007_OSD-871_run_links.csv)

## Where the error is, in our judgement

**NASA's record, on the depositors' record alone; to be confirmed by the depositor.**

Basis: NASA's record against the depositors' record alone.

## How we know

In all 23 rows NASA's read count equals the archive read count of the run NASA names; for 10 rows that run is the sample's own and for 13 it is another sample's. The sample titles in the archive carry the microglia condition and the replicate, and agree with NASA's factor values for the 13 rows, so we take the run, not the sample name, to be the misattached item, with the archive as the reference; the limit that this sets is stated under Limits.

## What is built on it

A NASA processed result is built on it: GLDS-720_rna_seq_qc_metrics_GLbulkRNAseq.csv gives each of the 13 samples the read count of the other run (shown for 13 of 13 rows). The count tables (RSEM, STAR, normalized, VST) and the differential expression tables are produced from the same raw input files; we infer that they hold the other sample's reads but did not recount. For six samples the reads are those of a sample with the opposite 'Factor Value[Co-culture]' (GSM8115919, 930 and 931 are labelled 'without microglia' and hold runs the archive titles 'with microglia'; GSM8115920, 932 and 933 the reverse), so a comparison of 'with microglia' against 'without microglia' may use these reads in the wrong group.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 13 of 23 samples name an SRS that the archive gives to another GSM; 10 of 23 agree. |
| Second, independent check | Confirmed at run level (13 of 23; 6 cross the microglia condition). NASA's read depth equals the ENA read count of the NASA-named run in 23 of 23 rows. |
| Defence review | Stands. The strongest objection is the same as for OSD-720 and OSD-825: the archive, not NASA's table, may have exchanged the samples. A microglia marker test (11 of 12 markers found) separated the reference samples poorly and scored 5 of the 6 crossing rows on the side opposite to NASA's label; it is weak evidence and the finding does not rest on it. |
| Read-level comparison | For the run sheet's raw input file (named by the SRS number, untrimmed), 13 of 13 disputed samples are identical in order and sequence (4,000 reads, both mates) to the archive run of a different sample, and 0.0% identical to the run the archive gives that sample. That file was read for the 13 disputed samples and for 4 of the 10 correctly attached samples (every sixth row; the other 6 were not read); the 4 are identical to their own run. Unrelated runs are identical to it in at most 0.03% of reads. NASA serves the sample-named file (GSM number in the name) only in trimmed form, for which the in-order rule does not apply. For that file, 3 of the 13 disputed samples were identical in order to the other sample's run, and an order-free measure identified the other sample's run for the other 10 (the share of reads whose central 32 bases occur in a run: at least 0.95 for the other sample's run and at most 0.5 for the sample's own run and for an unrelated run; these thresholds were fixed after the unrelated-run values of this study were seen). The 13 are identical in order to the run the archive gives them in at most 0.08% of reads. For the 10 correctly attached samples the same file matched their own run, 5 in order and 5 by the order-free measure. Unrelated runs are identical to this file in order in at most 0.13% of reads. This shows that NASA's file for each sample is the archive's run of a different sample; it does not show which sample a run belongs to, which rests on the archive's record (GEO, BioSample and ENA). Only the first 350 KB of each file was compared. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: 13 of the 23 run-sheet rows have an SRS different from the one ENA gives that GSM. |

## Limits

The archive's assignment of runs to samples (GEO, BioSample and ENA, which are records of one deposit) is the reference, and no line independent of it was available: read-level identity and read counts show what NASA's files contain, not which animal or sample the reads came from. The archive could therefore itself be in error. Only the first 350 KB of each file was compared, so a file could in principle differ after those reads. For the sample-named trimmed file the result rests partly on an order-free measure whose thresholds were fixed after the unrelated-run values of this study were seen. The microglia-marker test (fixed in advance) scored 5 of the 6 crossing rows on the side opposite to NASA's label but separated its reference samples poorly, so the finding does not rest on it.

## Check it yourself

1. In study OSD-871 open GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv, row 'GSM8115919': 'Factor Value[Co-culture]' is 'without microglia' and 'read1_path' contains SRS20597280.
2. On ENA open run SRR28128302 (an SRA run accession): sample alias GSM8115920, SRA sample SRS20597280, title 'Subject4, Dopaminergic organoid, with microglia, Ground1', 47,381,771 reads. On GEO, GSM8115920 has that title.
3. On ENA open run SRR28128303: sample alias GSM8115919, SRA sample SRS20597279, 40,539,619 reads; on GEO GSM8115919 is titled 'Subject4, Dopaminergic organoid, without microglia, Ground4'. So SRS20597280, which NASA's run sheet gives to GSM8115919, is the run of a 'with microglia' sample in the archive.

## Correction requested

Rows are keyed by 'Sample Name'. In GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'read1_path' and 'read2_path', and in a_OSD-871_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt, column 'Raw Data File', the file names have the form 'GLDS-720_rna-seq_<SRS>_R1_raw.fastq.gz' and '_R2_raw.fastq.gz'. Change <SRS> from the present to the requested SRA sample accession: GSM8115914 SRS20597275 to SRS20597276 (run SRR28128308); GSM8115915 SRS20597276 to SRS20597275 (run SRR28128307); GSM8115918 SRS20597279 to SRS20597281 (run SRR28128304); GSM8115919 SRS20597280 to SRS20597279 (run SRR28128303); GSM8115920 SRS20597281 to SRS20597280 (run SRR28128302); GSM8115921 SRS20597282 to SRS20597283 (run SRR28128301); GSM8115922 SRS20597283 to SRS20597282 (run SRR28128300); GSM8115924 SRS20597285 to SRS20597286 (run SRR28128298); GSM8115925 SRS20597286 to SRS20597285 (run SRR28128297); GSM8115930 SRS20597307 to SRS20597310 (run SRR28128276); GSM8115931 SRS20597308 to SRS20597309 (run SRR28128275); GSM8115932 SRS20597309 to SRS20597307 (run SRR28128274); GSM8115933 SRS20597310 to SRS20597308 (run SRR28128273). Hosting, checked against the study's file list on 20 December 2026: all 26 requested files (13 samples, R1 and R2) are already hosted in OSD-871, so only the names in the run sheet and assay table change. We ask first that NASA confirm the assignment with the depositors, because the archive's assignment is our reference; if it is confirmed, apply the change. Then regenerate GLDS-720_rna_seq_qc_metrics_GLbulkRNAseq.csv, GLDS-720_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-720_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-720_rna_seq_Normalized_Counts_GLbulkRNAseq.csv, GLDS-720_rna_seq_VST_Counts_GLbulkRNAseq.csv, GLDS-720_rna_seq_differential_expression_GLbulkRNAseq.csv, and the rRNArm variants of the count and differential expression tables (for example GLDS-720_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv).

## Open for the depositing laboratory

Confirmation by the depositors (GEO series GSE259421) that the runs are assigned to the samples as listed in the archive: for example run SRR28128302 to sample GSM8115920 ('with microglia') and run SRR28128303 to sample GSM8115919 ('without microglia').

## Script and evidence

Script on the live record: [OSD-871_runs_of_another_sample.py](../../verification-kit/OSD-871_runs_of_another_sample.py). Evidence sheets: [A07.md](../evidence/fourth-batch/claims/A07.md), [LA22.md](../evidence/label-reading/verification_A/claims/LA22.md), [E4.md](../evidence/fourth-batch-x8/claims/E4.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
