# R2-042, Normal-gravity control NG2 of OSD-683 is attached to the raw file of microgravity sample LSMMG-2

*Finding R2-042 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-042 |
| Working id (needed only to find the evidence files) | A14 |
| Studies | [OSD-683](https://osdr.nasa.gov/bio/repo/data/studies/OSD-683) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-683_control_attached_to_microgravity_file.py](../../verification-kit/OSD-683_control_attached_to_microgravity_file.py) |
| Evidence sheets | [A14.md](../evidence/fourth-batch/claims/A14.md) |

## What is wrong

In the proteomics assay table, sample NG2, a normal-gravity control, lists the same raw spectral file as LSMMG-2, a simulated-microgravity sample. The file GLDS-614_proteomics_NG-2.raw exists in the study's file list and is attached to no sample.

## Where

Study OSD-683 (its files are named GLDS-614), assay table a_OSD-683_protein-expression-profiling_mass-spectrometry_uhplc orbitrap fusion mass spectrometer (thermo scientific).txt, column 'Raw Spectral Data File'. 1 of 12 rows: NG2.

## What NASA's record says

NG2: 'Raw Spectral Data File' is 'GLDS-614_proteomics_LSMMG-2.raw', the same value as LSMMG-2. NG1, NG3 and NG4 list 'GLDS-614_proteomics_NG-1.raw', 'GLDS-614_proteomics_NG-3.raw' and 'GLDS-614_proteomics_NG-4.raw'. In the sample table NG2 has 'Factor Value[Microgravity Simulation]' '1G by HARV' and LSMMG-2 has 'uG by HARV'.

## What the independent source says

NASA's OSDR file list for OSD-683 (osdr.nasa.gov/osdr/data/osd/files/683) contains 13 files: the ISA archive and 12 raw files, among them 'GLDS-614_proteomics_NG-2.raw' as well as the files for the other eleven samples; no assay row names it.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The study has one raw file per sample under a regular naming pattern, and the file for NG2 is present but unused, so the NG2 cell names the wrong file. No external archive was used.

## What is built on it

No NASA processed table uses this value. The study holds the ISA archive and the 12 raw files only. A user following the table would analyse a microgravity file as the NG2 control.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 1 of 12 rows lists a file that another sample also lists. |
| Blind check | Confirmed twice in a blind check: a separate run of the tool that was asked a neutral question and was not told our finding. |
| Defence review | Stands; the review noted that the file GLDS-614_proteomics_NG-2.raw exists in the file list and is attached to nothing. |
| Script on the live record | Read on 20 December 2026 (UTC): reproduced; exactly one raw file is shared by two samples, a normal-gravity control (NG2) and an LSMMG sample (LSMMG-2). |

## Limits

None.

## Check it yourself

1. Open the assay table and read 'Raw Spectral Data File' for NG2 and LSMMG-2: both are 'GLDS-614_proteomics_LSMMG-2.raw'.
2. Open the OSD-683 file list on the OSDR site (osdr.nasa.gov/osdr/data/osd/files/683): 'GLDS-614_proteomics_NG-2.raw' is present, and no row of the assay table names it.

## Correction requested

In a_OSD-683_protein-expression-profiling_mass-spectrometry_uhplc orbitrap fusion mass spectrometer (thermo scientific).txt, row 'NG2' (column 'Sample Name'), column 'Raw Spectral Data File': replace 'GLDS-614_proteomics_LSMMG-2.raw' with 'GLDS-614_proteomics_NG-2.raw'. Republish the assay table.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-683_control_attached_to_microgravity_file.py](../../verification-kit/OSD-683_control_attached_to_microgravity_file.py). Evidence sheets: [A14.md](../evidence/fourth-batch/claims/A14.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
