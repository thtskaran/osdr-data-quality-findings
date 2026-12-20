# Further findings

This folder holds the 101 findings of the second report ([OSDR-further-findings-report.pdf](../OSDR-further-findings-report.pdf), dated 20 December 2026). They are not in the first report. The index is [FINDINGS.md](FINDINGS.md); this page defines the terms and the counts.

> **Seriousness.** 1 = a sample is recorded in, or grouped with, the wrong group or condition, or a NASA processed result is built on a wrong value; 2 = a wrong value that a careful user of the record would be misled by; 3 = an inconsistency inside the record that does not mislead about the data.
> Of the 28 findings of seriousness 1, 17 have a NASA processed result built on them (part 1A of the index) and 11 do not (part 1B).

## Terms

The status words, the lesser items, the quality observations, the rule for foreign-tissue items, the ids and the tests are defined once, in [the Terms of the front-page README](../README.md#terms). The seriousness scale is above.

## What is in this folder

| Path | What it is |
|---|---|
| [`FINDINGS.md`](FINDINGS.md) | Index of the 101 findings by seriousness and kind of fault; the 38 lesser items; "Affected studies at a glance" |
| [`findings.csv`](findings.csv) | All 170 items in one machine-readable table, with, for every row, the full text of `where` and `correction_requested`; the structured columns (`file`, `field`, `row_keys`, `present_value`, `requested_value`) are filled where the data has them and say "see where and correction_requested" where it does not |
| [`studies_named.csv`](studies_named.csv) | The study numbers behind the counts of studies in the README, for both reports, with each study's role |
| [`sheets/`](sheets) | One sheet for each finding of seriousness 1 and 2 (58 sheets) |
| [`tables/`](tables) | The affected rows of single findings, one table each |
| [`not-confirmed/`](not-confirmed) | Quality observations, undetermined items, withdrawn items, and the lead checked and not confirmed |
| [`evidence/`](evidence) | The working evidence: claim sheets, consolidated tables, scripts and saved outputs |

## The counts

| Count | Meaning |
|---|---|
| 170 rows in `findings.csv` | Every item that is not in the first report |
| 101 findings | 25 stand and 76 stand with a caveat; seriousness 1: 28 (17 with a processed result, 11 without), 2: 30, 3: 43 |
| 90 studies | Studies in whose own record a fault lies; studies named for comparison are not counted |
| 38 lesser items | Seriousness 1: 2, 2: 8, 3: 28 |
| 15, 11, 5 | Quality observations, undetermined items, withdrawn items |
| 22 of the 101 | Findings on which a NASA processed result is built |

## Where the error is, in our judgement

Counted from the 101 findings (for seriousness 1 and 2 from the entries, for seriousness 3 from the one-line statements):

| Where the error is, in our judgement | Findings |
|---|---|
| NASA's record | 76 |
| Side not determined | 10 |
| NASA's record, on the depositors' record alone; to be confirmed by the depositor | 6 |
| The original deposit, copied by NASA | 5 |
| The sample as collected by the laboratory | 4 |
| **Total** | **101** |

| Basis (the 58 findings of seriousness 1 and 2) | Findings |
|---|---|
| NASA's own files contradict each other | 34 |
| NASA's record against the depositors' record, and a further independent line agrees with the depositors' record | 10 |
| NASA's record against the depositors' record alone | 9 |
| NASA's processed data against the sample's recorded label | 5 |

| What is built on it | Findings |
|---|---|
| no NASA processed table | 79 |
| a NASA processed result | 22 |

Each entry states its judgement and the basis of it. "NASA's own files contradict each other" means that the contradiction can be seen inside OSDR without any outside source. Where the basis is the depositors' record alone, that record is taken as the reference and could itself be the side in error; the entry then asks the depositor to confirm it.

## How to read a finding sheet

Each sheet in [`sheets/`](sheets) belongs to one finding of seriousness 1 or 2 and has the same parts, in this order: what is wrong; where (study, file, field, rows); what NASA's record says; what the independent source says; where the error is, in our judgement; how we know; what is built on it; tests; limits; check it yourself; correction requested; open for the depositing laboratory.
The text of each sheet was written for that finding and checked against NASA's files. The table of attributes also gives the script on the live record and the evidence sheets, which are generated.
The findings of seriousness 3, the lesser items and the items in [not-confirmed/](not-confirmed/) have a one-line statement in [FINDINGS.md](FINDINGS.md), with the file, field, rows and the present and requested value.

## Wording that the evidence limits

These limits apply wherever the findings are quoted.

- **OSD-38 and OSD-476.** We state no gene-count change. The count of significant genes depends on which samples are removed or on the model (for OSD-38, anywhere from 0 to 4,418 when any three ground samples are removed; for OSD-476, up to tenfold across models).
  What is robust is composition: the extra samples differ from the true controls more than any other split does, and NASA's fold changes follow the extra samples.
- **OSD-510.** The 24 mock samples have no collection time in NASA's records: in the sample table the time value is empty with 'Not Applicable' in the Unit column, the run sheet gives 'Not Applicable', and the group table follows. GEO and NASA's own Source Names give each mock its time. Blank times for non-irradiated rows are a NASA practice in other studies (OSD-46, 115, 329, 508).
- **OSD-901** is undetermined: the archive contradicts itself (its titles and its characteristics give opposite assignments for all six samples) and no data test shows which is right.
- **OSD-565** is a missing factor, not a wrong value. The label "Treatment 1" is true for all 15 roots; no factor separates the time course's 3 roots from the 12 roots of a separately sequenced set.
- **OSD-303**: the taxon name NASA gives for the isolate exists in NCBI Taxonomy. The fault is that ENA gives the isolate as *Bacillus amyloliquefaciens*, a different organism.
- **OSD-14** rests on NASA's own internal contradiction (its protocol text calls the vertical vessel LSMMG while the factor gives it 1G, and OSD-15 labels the same two arrays the other way), not on the sign of a comparison against a paper.
- **OSD-379**: at least eight liver samples carry skeletal-muscle transcripts. The number depends on the measure, and the entry gives one table in which each count states its measure; never quote one number without its measure.
- **OSD-192**: the statement that the four "statocyst control 2015" samples are the starvation group rests on the sequence archive's annotation alone; which set of four is the starvation group needs the depositor.

## Contact and method

Karan Prasad, [connect@obvix.io](mailto:connect@obvix.io). The analysis was carried out with Argus ([argus.obvix.io](https://argus.obvix.io)), an AI-assisted research tool. 
