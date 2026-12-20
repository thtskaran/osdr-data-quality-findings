# R2-041, Metatranscriptome row of C001_Swab_R+45_OAC repeats the raw files of C004_Swab_R+45_OAC

*Finding R2-041 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-041 |
| Working id (needed only to find the evidence files) | A13 |
| Studies | [OSD-572](https://osdr.nasa.gov/bio/repo/data/studies/OSD-572) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-572_one_sample_repeats_another_samples_files.py](../../verification-kit/OSD-572_one_sample_repeats_another_samples_files.py) |
| Evidence sheets | [A13.md](../evidence/fourth-batch/claims/A13.md) |

## What is wrong

Two rows of the metatranscriptome assay table list the same pair of raw files, those of sample C004_Swab_R+45_OAC. The row for C001_Swab_R+45_OAC should list files with C001 in their names, which NASA's own checksum list contains.

## Where

Study OSD-572 (its files are named GLDS-564), assay table a_OSD-572_metatranscriptome-sequencing-assay_rna-sequencing-(rna-seq)_illumina.txt, column 'Raw Data File'. 1 of 317 rows is wrong: C001_Swab_R+45_OAC (row 315); the row of C004_Swab_R+45_OAC (row 317) is correct.

## What NASA's record says

Both C001_Swab_R+45_OAC and C004_Swab_R+45_OAC have 'Raw Data File' 'GLDS-564_metatranscriptomics_metaT_I4_C004_R+45_OAC_R1_HRremoved_raw.fastq.gz,GLDS-564_metatranscriptomics_metaT_I4_C004_R+45_OAC_R2_HRremoved_raw.fastq.gz'. These are the only two rows of the table that share a raw-file entry.

## What the independent source says

NASA's checksum list GLDS-564_metatranscriptomics_raw_md5sum_GLmetatranscriptomics.txt contains separate entries for 'metaT_I4_C001_R+45_OAC_R1_HRremoved_raw.fastq.gz' and 'metaT_I4_C001_R+45_OAC_R2_HRremoved_raw.fastq.gz', and for the C004 files. NASA's file list for OSD-572 on osdr.nasa.gov holds files named 'GLDS-564_metatranscriptomics_metaT_I4_C001_R+45_OAC_R1_HRremoved_raw.fastq.gz' and 'GLDS-564_metatranscriptomics_metaT_I4_C001_R+45_OAC_R2_HRremoved_raw.fastq.gz' as well. The sample table s_OSD-572.txt gives 'Comment[Original Submitted Sample Name]' 'I4_C001_R+45_OAC' for C001_Swab_R+45_OAC and 'I4_C004_R+45_OAC' for C004_Swab_R+45_OAC.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The C001 files exist in NASA's own checksum list and in its file list, and every one of the other 316 rows names files whose names contain that row's own 'Comment[Original Submitted Sample Name]', so the row of C001_Swab_R+45_OAC names the wrong files. No external archive was used.

## What is built on it

No NASA processed table uses this value. Among the files of this study that we downloaded, the only metatranscriptome files besides the assay table are raw-file checksums. A user would read the C004 library twice and find none for C001_Swab_R+45_OAC.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: rows 315 (C001_Swab_R+45_OAC) and 317 (C004_Swab_R+45_OAC) of the 317 rows of the metatranscriptome table name the same C004 files. |
| Blind check | Confirmed. A blind check (a separate run of the tool that was asked a neutral question about the raw files of each sample and was not told our finding) reported 1 of 317 rows of the metatranscriptome assay table: the row of C001_Swab_R+45_OAC lists the raw files of C004_R+45_OAC, which the row of C004_Swab_R+45_OAC also lists. It judged the assay table to be the side in error and named the C001 files, which are in NASA's file list. With our first check, the finding was confirmed twice. |
| Script on the live record | Read on 20 December 2026 (UTC): reproduced; exactly one raw-file entry in 317 rows is shared, by C001_Swab_R+45_OAC and C004_Swab_R+45_OAC. |

## Limits

That the C001 files hold the data of C001_Swab_R+45_OAC is inferred from their names, which follow the pattern of the other 316 rows; we did not read the contents of the files. NASA holds the files and can check them.

## Check it yourself

1. Open the metatranscriptome assay table of OSD-572 (a_OSD-572_metatranscriptome-sequencing-assay_rna-sequencing-(rna-seq)_illumina.txt) and search column 'Raw Data File' for 'C004_R+45_OAC': two rows, C001_Swab_R+45_OAC and C004_Swab_R+45_OAC.
2. Open GLDS-564_metatranscriptomics_raw_md5sum_GLmetatranscriptomics.txt of OSD-572 and search for 'C001_R+45_OAC': two entries (R1 and R2).

## Correction requested

In a_OSD-572_metatranscriptome-sequencing-assay_rna-sequencing-(rna-seq)_illumina.txt, row 'C001_Swab_R+45_OAC' (column 'Sample Name'; data row 315), column 'Raw Data File': the present value is 'GLDS-564_metatranscriptomics_metaT_I4_C004_R+45_OAC_R1_HRremoved_raw.fastq.gz,GLDS-564_metatranscriptomics_metaT_I4_C004_R+45_OAC_R2_HRremoved_raw.fastq.gz'; the requested value is 'GLDS-564_metatranscriptomics_metaT_I4_C001_R+45_OAC_R1_HRremoved_raw.fastq.gz,GLDS-564_metatranscriptomics_metaT_I4_C001_R+45_OAC_R2_HRremoved_raw.fastq.gz', following the naming of the other rows. Republish the assay table.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-572_one_sample_repeats_another_samples_files.py](../../verification-kit/OSD-572_one_sample_repeats_another_samples_files.py). Evidence sheets: [A13.md](../evidence/fourth-batch/claims/A13.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
