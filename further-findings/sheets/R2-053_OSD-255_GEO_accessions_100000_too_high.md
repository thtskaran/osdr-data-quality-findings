# R2-053, All 16 GEO sample accessions of OSD-255 are 100,000 too high and point to another study

*Finding R2-053 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-053 |
| Working id (needed only to find the evidence files) | LA05 |
| Studies | [OSD-255](https://osdr.nasa.gov/bio/repo/data/studies/OSD-255) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-255_GEO_accessions_100000_too_high.py](../../verification-kit/OSD-255_GEO_accessions_100000_too_high.py) |
| Evidence sheets | [LA05.md](../evidence/label-reading/verification_A/claims/LA05.md), [F8.md](../evidence/label-second-check-x9/claims/F8.md) |

## What is wrong

OSD-255 gives its 16 retina samples the Sample Names GSM3932693 to GSM3932708. These accessions exist in GEO but belong to a different study (series GSE134009 and GSE134010, single-cell data from a 656BTAG stem-cell line). The retina samples, which the run accessions listed by NASA identify, are GSM3832693 to GSM3832708 in series GSE131954, so every accession is exactly 100,000 too high.

## Where

Study OSD-255, sample table s_OSD-255.txt, column 'Sample Name', 16 of 16 rows (Source Names GC9, GC11, GC15, GC16, GC17, GC18, GC19, GC20, F9, F11, F15, F16, F17, F18, F19, F20, with values GSM3932693 to GSM3932708 in that order). The same values are in assay table a_OSD-255_transcription-profiling_rna-sequencing-(rna-seq)_illumina.txt, column 'Sample Name', in the run sheet GLDS-255_rna_seq_bulkRNASeq_v2_runsheet.csv, column 'Sample Name', in the column headers of the processed tables GLDS-255_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv and GLDS-255_rna_seq_differential_expression_GLbulkRNAseq.csv, and in the processed file names such as GLDS-255_rna_seq_GSM3932693_GLbulkRNAseq_trimming_report.txt.

## What NASA's record says

s_OSD-255.txt gives Source Name 'GC9' the Sample Name 'GSM3932693' and Source Name 'F20' the Sample Name 'GSM3932708'. In the assay table, Sample Name 'GSM3932693' has Raw Data File 'GLDS-255_rna-seq_SRR9158512.fastq.gz' and 'GSM3932708' has 'GLDS-255_rna-seq_SRR9158527.fastq.gz'; the 16 rows run in order from SRR9158512 to SRR9158527.

## What the independent source says

GEO sample GSM3932693 is titled 'BTAG_aRBd8_MS168_103 (SingleCell005)', has the characteristic 'cell line: 656BTAG' and belongs to series GSE134009 and GSE134010; GSM3932708 is titled 'BTAGd0_MS168_060 (SingleCell020)'. GEO sample GSM3832693 is titled 'Retina_Ground Control_9' and GSM3832708 'Retina_Flight_20', both in series GSE131954. The ENA read-run table of project PRJNA545432 lists SRR9158512 with sample alias GSM3832693 and SRR9158527 with sample alias GSM3832708, and the 16 runs SRR9158512 to SRR9158527 map in order to GSM3832693 to GSM3832708. The titles of these 16 GEO samples end in the animal numbers of NASA's rows (ground control 9, 11, 15 to 20; flight 9, 11, 15 to 20).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** NASA's own run accessions SRR9158512 to SRR9158527 belong in ENA to the retina samples GSM3832693 to GSM3832708. Independently of ENA's mapping, GEO's records of the accessions NASA lists belong to another series and another organism: GSM3932693, GSM3932700 and GSM3932708 (read on 20 December 2026) are single-cell samples of the Macaca fascicularis cell line 656BTAG in series GSE134009 and GSE134010, not mouse retina.

## How we know

The depositors' records are consistent with each other and with NASA's run accessions; only NASA's accessions fail to match the animal numbers. The data are also retina, which is consistent with the run accessions but is evidence from NASA's own file, not an independent line: in NASA's RSEM count table all 16 columns have high counts of retinal genes (Rho 180,620 to 340,845; Crx 7,524 to 14,472; Nrl 10,578 to 17,380).

## What is built on it

A NASA processed result is built on it: every column of the RSEM, normalized, VST and STAR count tables and of GLDS-255_rna_seq_differential_expression_GLbulkRNAseq.csv is headed by one of the wrong accessions. They are labels: no computed value depends on the accession, and the flight and ground groups are unaffected. A user who follows an accession to GEO reaches a different study.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: NASA's 16 accessions are GSM3932693 to GSM3932708 and GEO's retina samples are GSM3832693 to GSM3832708. |
| Second, independent check | Confirmed: a separate run of the tool found that for 16 of 16 samples the accession minus 100,000 gives a GEO title ending in the animal number of NASA's row, which NASA's own accession does for 0 of 16. |
| Defence review | A defence review, a separate run of the tool instructed to argue NASA's side, found no support for the accessions, which exist in GEO but belong to the single-cell series, and the finding stands. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: for 16 of 16 samples the record 100,000 lower fits the animal number and NASA's own accession fits for 0 of 16; reproduced. |

## Limits

None.

## Check it yourself

1. Open s_OSD-255.txt and read 'Sample Name' for Source Name 'GC9': 'GSM3932693'.
2. Open GEO sample GSM3932693: the title is 'BTAG_aRBd8_MS168_103 (SingleCell005)' and the series are GSE134009 and GSE134010.
3. Open GEO sample GSM3832693: the title is 'Retina_Ground Control_9' and the series is GSE131954.
4. Open ENA run SRR9158512, which NASA's assay table lists for this sample: its sample alias is GSM3832693.

## Correction requested

In s_OSD-255.txt, a_OSD-255_transcription-profiling_rna-sequencing-(rna-seq)_illumina.txt and GLDS-255_rna_seq_bulkRNASeq_v2_runsheet.csv, column 'Sample Name', replace in each of the 16 rows the present accession by the one 100,000 lower, in the same row order: Source Name 'GC9' GSM3932693 to GSM3832693, 'GC11' GSM3932694 to GSM3832694, 'GC15' to 'GC20' GSM3932695 to GSM3932700 by GSM3832695 to GSM3832700, 'F9' GSM3932701 to GSM3832701, 'F11' GSM3932702 to GSM3832702, 'F15' to 'F20' GSM3932703 to GSM3932708 by GSM3832703 to GSM3832708. Then regenerate the sample names in the headers of GLDS-255_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, GLDS-255_rna_seq_Normalized_Counts_GLbulkRNAseq.csv, GLDS-255_rna_seq_VST_Counts_GLbulkRNAseq.csv, GLDS-255_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv and GLDS-255_rna_seq_differential_expression_GLbulkRNAseq.csv, in the row names of GLDS-255_rna_seq_SampleTable_GLbulkRNAseq.csv and in the per-sample file names such as GLDS-255_rna_seq_GSM3932693_GLbulkRNAseq_trimming_report.txt. No expression value changes.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-255_GEO_accessions_100000_too_high.py](../../verification-kit/OSD-255_GEO_accessions_100000_too_high.py). Evidence sheets: [LA05.md](../evidence/label-reading/verification_A/claims/LA05.md), [F8.md](../evidence/label-second-check-x9/claims/F8.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
