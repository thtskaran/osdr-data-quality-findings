# R2-048, 6 of 16 rows cite other samples' GEO accessions: five ARG1-knockout arrays and one deleted record

*Finding R2-048 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-048 |
| Working id (needed only to find the evidence files) | TP10 |
| Studies | [OSD-205](https://osdr.nasa.gov/bio/repo/data/studies/OSD-205) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-205_six_rows_cite_another_studys_samples.py](../../verification-kit/OSD-205_six_rows_cite_another_studys_samples.py) |
| Evidence sheets | [TP10.md](../evidence/third-batch/plants/claims/TP10.md), [R07.md](../evidence/fourth-batch/claims/R07.md), [LP21.md](../evidence/label-reading/verification_P/claims/LP21.md) |

## What is wrong

NASA's sample table, assay table and run sheet identify the six HSFA2-knockout samples of OSD-205 (HSFA2: Heat Shock Factor A2) by the GEO accessions GSM2152582 to GSM2152587. In GEO, GSM2152582 to GSM2152586 are ARG1-knockout arrays of series GSE81442 (the series of OSD-147; ARG1: Altered response to gravity-1), and GSM2152587 was deleted by GEO staff on 20 May 2016. The HSFA2 arrays are GSM2509682 to GSM2509687, the accessions in the same rows' Hybridization Assay Name and raw file names.

## Where

Study OSD-205: sample table s_OSD-205.txt, columns 'Source Name' and 'Comment[Original Submitted Sample Name]'; assay table a_OSD-205_transcription-profiling_dna-microarray_Affymetrix.txt, columns 'Extract Name' and 'Labeled Extract Name'; run sheet GLDS-205_array_microarray_v0_runsheet.csv, column 'Source Name'. Rows: 6 of 16: Atha_Col-0_HypocotylCC_HSFA2-KO_FLT_Rep1, Atha_Col-0_HypocotylCC_HSFA2-KO_FLT_Rep2, Atha_Col-0_HypocotylCC_HSFA2-KO_FLT_Rep3, Atha_Col-0_HypocotylCC_HSFA2-KO_GC_Rep1, Atha_Col-0_HypocotylCC_HSFA2-KO_GC_Rep2, Atha_Col-0_HypocotylCC_HSFA2-KO_GC_Rep3.

## What NASA's record says

In s_OSD-205.txt, Source Name and Comment[Original Submitted Sample Name] are 'GSM2152582', 'GSM2152583' and 'GSM2152584' for Atha_Col-0_HypocotylCC_HSFA2-KO_FLT_Rep1 to Rep3, and 'GSM2152585', 'GSM2152586' and 'GSM2152587' for Atha_Col-0_HypocotylCC_HSFA2-KO_GC_Rep1 to Rep3; the assay table's Extract Name and Labeled Extract Name and the run sheet's Source Name repeat them. The same rows' Hybridization Assay Name is 'GSM2509682' to 'GSM2509687', and their raw files are GLDS-205_microarray_GSM2509682_11991_Ferl_FB3.2_ATH1-121501_.CEL.gz, GLDS-205_microarray_GSM2509683_11907_Ferl_FB4_ATH1-121501_.CEL.gz, GLDS-205_microarray_GSM2509684_11908_Ferl_FB5_ATH1-121501_.CEL.gz, GLDS-205_microarray_GSM2509685_11911_Ferl_GCB3_ATH1-121501_.CEL.gz, GLDS-205_microarray_GSM2509686_11992_Ferl_GCB3.2_ATH1-121501_.CEL.gz and GLDS-205_microarray_GSM2509687_11994_Ferl_GCB5.2_ATH1-121501_.CEL.gz. On the ten wild-type rows all these fields carry the same accession.

## What the independent source says

GEO, read on 19 December 2026 (UTC): GSM2152582 'FLIGHT BRIC A PDFU-5 327 ARG1 KO', GSM2152583 'GROUND BRIC A PDFU-3 333 ARG1 KO Rep1', GSM2152584 'GROUND BRIC A PDFU-3 333 ARG1 KO Rep2', GSM2152585 'GROUND BRIC A PDFU-4 334 ARG1 KO' and GSM2152586 'GROUND BRIC A PDFU-5 336 ARG1 KO', all in series GSE81442; the GEO page of GSM2152587 states that the accession 'was deleted by the GEO staff on May 20, 2016'. Series GSE95388, the HSFA2 study, lists GSM2152569 to GSM2152578 and GSM2509682 to GSM2509687 (the ten wild-type arrays GSM2152569 to GSM2152578 are listed in both GSE95388 and GSE81442, since a GEO sample can belong to more than one series, and they are the wild-type rows of both OSD-205 and OSD-147); GSM2509682 to GSM2509687 are titled 'FLIGHT BRIC B PDFU-3 328 HSFA2 KO Rep2', 'FLIGHT BRIC B PDFU-4 329 HSFA2 KO', 'FLIGHT BRIC B PDFU-5 330 HSFA2 KO', 'GROUND BRIC B PDFU-3 341 HSFA2 KO Rep1', 'GROUND BRIC B PDFU-3 341 HSFA2 KO Rep2' and 'GROUND BRIC B PDFU-5 343 HSFA2 KO Rep2'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

GEO's series for this study (GSE95388) and NASA's own Hybridization Assay Names and raw-file names agree that the HSFA2 arrays are GSM2509682 to GSM2509687; only NASA's sample-identity fields cite GSM2152582 to GSM2152587.

## What is built on it

No NASA processed table uses this value. The run sheet points each row to its own HSFA2 raw file (GSM2509682 to GSM2509687), and the SampleTable file GLDS-205_array_SampleTable.csv places the six samples in '(HSFA2 KO & Space Flight)' and '(HSFA2 KO & Ground Control)'. A user who follows the accession in Source Name reaches ARG1-knockout arrays of OSD-147 or a deleted record.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 6 of 16 rows cite an accession that differs from the accession in their own raw-file name; the raw files NASA processed for these rows match no OSD-147 file by checksum. |
| Blind check | A separate run of the tool, asked to check each row's GEO accession against the genotype and treatment in GEO and against the raw file names and not told what we had found, reported the same 6 of 16 rows, the same five ARG1-knockout records and the deleted record, and the same corrections; NASA's and GEO's raw file for GSM2509682 were byte-identical. |
| Defence review | Stands. GSM2152582 is an ARG1-knockout array and GSM2152587 was deleted by GEO in 2016. The defence review's objection: the raw files and the processing are right. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: 6 of 16 rows cite accessions that differ from their own files' accessions; the GEO titles of 5 of the cited accessions name the ARG1 knockout, and the sixth is not found in GEO. Finding reproduced. |

## Limits

None.

## Check it yourself

1. Open GLDS-205_array_microarray_v0_runsheet.csv in study OSD-205: for Atha_Col-0_HypocotylCC_HSFA2-KO_FLT_Rep1 the Source Name is 'GSM2152582' and the Array Data File Name is 'GLDS-205_microarray_GSM2509682_11991_Ferl_FB3.2_ATH1-121501_.CEL.gz'.
2. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM2152582: 'FLIGHT BRIC A PDFU-5 327 ARG1 KO', series GSE81442. Open sample GSM2152587: the accession was deleted by the GEO staff on May 20, 2016.
3. In GEO, open series GSE95388: its sample list holds GSM2509682 to GSM2509687, not GSM2152582 to GSM2152587.

## Correction requested

Replace GSM2152582, GSM2152583, GSM2152584, GSM2152585, GSM2152586 and GSM2152587 by GSM2509682, GSM2509683, GSM2509684, GSM2509685, GSM2509686 and GSM2509687 respectively (the accession in each row's own raw-file name and Hybridization Assay Name; we ask for the replacement by raw file, not by replicate number, because GEO's titles number the HSFA2 replicates differently from NASA's: GSM2509682, NASA's FLT Rep1, is titled 'Rep2') in s_OSD-205.txt (Source Name, Comment[Original Submitted Sample Name]), in a_OSD-205_transcription-profiling_dna-microarray_Affymetrix.txt (Extract Name, Labeled Extract Name) and in GLDS-205_array_microarray_v0_runsheet.csv (Source Name). No processed values change.

## Open for the depositing laboratory

Which unit GSM2509686 came from: its GEO title says 'GROUND BRIC B PDFU-3 341 HSFA2 KO Rep2' and its GEO source name 'BRIC-B PDFU-4'. NASA's record gives no unit for this sample, so the question concerns GEO's record only and does not affect the correction, which goes by raw file.

## Script and evidence

Script on the live record: [OSD-205_six_rows_cite_another_studys_samples.py](../../verification-kit/OSD-205_six_rows_cite_another_studys_samples.py). Evidence sheets: [TP10.md](../evidence/third-batch/plants/claims/TP10.md), [R07.md](../evidence/fourth-batch/claims/R07.md), [LP21.md](../evidence/label-reading/verification_P/claims/LP21.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
