# Record and data-quality findings in the NASA Open Science Data Repository

This repository holds our findings on the quality of records and processed tables in NASA's [Open Science Data Repository](https://osdr.nasa.gov/bio/) (OSDR). They include errors, omissions and discrepancies within records, between records and with the original deposits or the data themselves.
It contains the first report, on 42 findings, which we sent to NASA on 18 December 2026.
It also contains a second report, dated 20 December 2026, on 101 further findings and on corrections to the first report.
A third set, added on 25 December 2026, holds 63 findings, one question and five additions to previously reported items. It is published here only and has not been sent to NASA: [third-set/FINDINGS.md](third-set/FINDINGS.md).
A fourth set, added on 29 December 2026, holds 8 findings and one question: [fourth-set/FINDINGS.md](fourth-set/FINDINGS.md). It was sent to NASA's curators on 30 December 2026; see the [ledger](LEDGER.md).
For the two reports, the evidence, the scripts and their saved outputs are included, with a kit of 62 scripts that repeat findings against NASA's live record.
The folder `how-it-was-tested/` describes how the findings were tested and what did not survive.

**Ledger.** What was reported, when, which commit holds each report as it stood, what has been sent to NASA and what has not: [LEDGER.md](LEDGER.md).

> **Seriousness in the two reports.** 1 = a sample is recorded in, or grouped with, the wrong group or condition, or a NASA processed result is built on a wrong value; 2 = a wrong value that a careful user of the record would be misled by; 3 = an inconsistency inside the record that does not mislead about the data.
> Of the 28 findings of seriousness 1 of the second report, 17 have a NASA processed result built on them and 11 do not.

## Status on 29 December 2026

NASA replied on 28 December 2026 and has begun to make corrections. The dates and the studies are in the [ledger](LEDGER.md).

| | First report | Second report |
|---|---|---|
| Findings | 42 findings in 87 studies | 101 findings in 90 studies: 25 stand and 76 stand with a caveat; seriousness 1: 28, 2: 30, 3: 43 |
| Report | Sent to NASA on 18 December 2026; tag `first-report-as-sent-2026-12-18` | Dated 20 December 2026, revised before it was sent (186 pages); tag `second-report-revised-2026-12-20` (the report as first published stays at tag `second-report-2026-12-20`); sent to NASA on 20 December 2026 as a reply to the email of 18 December 2026; see the [ledger](LEDGER.md). There is no embargo: the records are public. NASA's responses are noted in the ledger |
| In NASA's live record | None corrected, as of the comparison on 19 December 2026 (UTC). On 29 December 2026 NASA had acted on four: A5 (OSD-576), the sample removed from the record and the processed files taken down; A6 (OSD-771), ages corrected in the sample table and the four processed files built on the old ages taken down; A7 (OSD-418), the study processed again, with the sample's own data in place of the copied column; A10 (OSD-719), the processed files taken down | The scripts found each of the findings they cover (59 findings) still present on the date of the run, 20 December 2026 (UTC). By the file dates on 29 December 2026 (UTC), no file of the 90 studies had been added or replaced since 17 December 2026; this does not show what work is under way |
| Tested | Every finding re-derived from scratch on 19 December 2026 (UTC): 32 stand exactly as written, 9 needed a number or phrase corrected, 1 (first report B2: it named five samples; at least eight are affected), none falls | A first check for every finding, a second check for 38, then five further tests, each applied to the findings it suits; no check showed a finding to be wrong, and the defence review weakened 6 of the 53 items it reviewed |
| Corrections | 11 findings carry a corrected sentence: the 10 of the re-test and first report A8, to which the adjudication added a clarification (the metric and count set are now named). Three of them (A3, A4 and A9) have a further correction of 28 December 2026. See [CORRECTIONS.md](CORRECTIONS.md) | Six findings have an amended request, added on 28 December 2026: R2-010, R2-012, R2-033, R2-034, R2-035 and R2-053. See [CORRECTIONS.md](CORRECTIONS.md) |
| Not counted among the findings | not applicable | 38 lesser items, 15 quality observations, 11 undetermined items, 5 withdrawn items: [further-findings/not-confirmed/](further-findings/not-confirmed/) and the lesser items in [further-findings/FINDINGS.md](further-findings/FINDINGS.md) |

**Studies.** "Studies with a finding" counts the studies in whose own record a finding lies: 87 for the first report and 90 for the second. The first report's text names 118 study numbers in all, including studies named only for comparison; the entries of the 101 findings of the second report name 126. [further-findings/studies_named.csv](further-findings/studies_named.csv) lists these study numbers for both reports and says whether the study has a finding in its own record or is named for comparison or reference only. The other sections of the second report name further studies, which are not in the list.

## The third set, added on 25 December 2026

The set contains 63 findings (7 of seriousness 1, 32 of seriousness 2 and 24 of seriousness 3), one question and five additions to previously reported items. The Studies fields of the findings and question identify 89 studies. See [third-set/FINDINGS.md](third-set/FINDINGS.md) and the supporting values, sources and calculations in [third-set/evidence.csv](third-set/evidence.csv).

- **Not sent.** No report was written for this set, and it has not been sent to NASA. It is published here only; see the [ledger](LEDGER.md).
- **What it holds.** Discrepancies and omissions in sample, assay, protocol and mission records and in file listings, comparisons between studies, and differences between recorded labels and measurements derived from count tables. One entry examines NASA's differential-expression tables for RR-7 kidney and skin. Each finding states the limits of the evidence.
- **Its scale.** The set words the three classes of seriousness for its own entries, with the uncertainty stated in each entry; the wording is at the top of [third-set/FINDINGS.md](third-set/FINDINGS.md). Its ids run from R3-001 and are not renumbered.
- **How it was checked.** The findings were examined in separate readings or analyses of NASA's files. A script checked the supporting values against the files, recomputed quantities or compared them with existing analysis results, as applicable. We made 5,410 comparisons of recorded values, text, search results, file listings and file checksums against files NASA served on 23 and 24 December 2026 (UTC) for 115 studies, counting repeated comparisons separately. All 5,410 matched, and 411 of 411 metadata files were byte for byte identical to our copies. Of the 2,333 rows of the evidence table, 1,876 were covered by these comparisons. The other 457 were excluded: 393 because their values were read from or calculated from NASA's count tables, and 64 because they were counted from NASA's differential-expression tables.
- **Not covered by the kit.** The scripts in `verification-kit/` do not cover this set.

## The fourth set, added on 29 December 2026

The set contains 8 findings (1 of seriousness 1, 2 of seriousness 2 and 5 of seriousness 3) and one question. Their Studies fields identify 12 studies. See [fourth-set/FINDINGS.md](fourth-set/FINDINGS.md) and the supporting values in [fourth-set/evidence.csv](fourth-set/evidence.csv).

- **What it holds.** Pairs of read files in different studies that show matching read sequences or unusually high cell-barcode overlap under different sample or tissue names, library fields that disagree with the kit, the protocol text or the counts, and cells of sample and assay tables whose value increments from row to row.
- **For curators.** [fourth-set/corrections.csv](fourth-set/corrections.csv) lists each of the 129 cells or fields to confirm, with file, line, column, present value and the value to confirm.
- **Its scale.** The set uses the three classes of seriousness as worded for the third set; the wording is at the top of [fourth-set/FINDINGS.md](fourth-set/FINDINGS.md). Its ids run from R4-001 and are not renumbered.
- **How it was checked.** The checks and the dates of the source files are described in [fourth-set/FINDINGS.md](fourth-set/FINDINGS.md). The two items that rest on read files can be repeated with [fourth-set/scripts/check_R4-001_R4-002.py](fourth-set/scripts/check_R4-001_R4-002.py), which reads the first part of the files from NASA's service.
- **Not covered by the kit.** The scripts in `verification-kit/` do not cover this set.

## Terms

- **Seriousness.** See the scale above.
- **Stands; stands with a caveat.** A finding stands when no check showed it to be wrong; the entry lists which checks were applied. It stands with a caveat when the entry states a limit on what may be claimed.
- **Lesser item.** An item confirmed in part, or limited in what can be claimed; it carries a stated caveat and is not counted among the 101 findings.
- **Quality observation.** Something a user should know; no record value is shown to be wrong. Not counted among the findings.
- **Foreign-tissue item.** An item whose samples carry transcripts of a foreign tissue. It is counted as a finding when, in at least one NASA comparison that the flagged samples enter, at least half of the marker genes of a foreign tissue are significant (adjusted p below 0.05), with fold changes in the direction that the flagged samples' counts give; otherwise it is a quality observation.
- **Side not determined.** For a counted finding: the record is shown to be wrong or self-contradictory, but the evidence does not say whether NASA's record or the depositors' record holds the wrong value.
- **Undetermined.** A class of items that are not counted among the findings: the record or the archive is wrong or contradicts itself, but public data cannot say which side; only the depositing laboratory can settle it.
- **Withdrawn.** A first observation that did not survive its checks; it is listed with the reason.
- **R2 id; working id.** R2-001 to R2-101 number the findings of the second report (never renumbered). The working id (for example A02, LB05, TP03) is needed only to find the evidence files.
- **OSD and GLDS numbers.** OSD-n is a study in the repository. GLDS-n names NASA's processed dataset of a study; for some studies its number differs from the OSD number, and the entry says so where it matters.
- **Archive terms.** GEO: Gene Expression Omnibus. ENA: European Nucleotide Archive. SRA: Sequence Read Archive. BioSample and ArrayExpress: the sample and the functional-genomics archives of NCBI and EMBL-EBI. GSE and GSM: a GEO series and a GEO sample. SRR and ERR: a sequencing run accession (SRA and ENA). SRS: an SRA sample accession. CEL: the raw file of an Affymetrix array.
- **File names.** The sample table is NASA's file s_OSD-n.txt, the assay table is a_OSD-n_....txt, and the SampleTable file is NASA's processed file GLDS-n_..._SampleTable....csv, which assigns each sample to a group of the analysis.
- **The depositors' record.** The archive entry of the depositors (GEO, ENA, BioSample, ArrayExpress) or, where the study has none, the depositors' paper.
- **Tests.** First check and second check, then five further tests: defence review, reprocessing with corrected labels, blind check, script on the live record, read-level comparison (each is described in [METHODS.md](how-it-was-tested/METHODS.md), and in section 2 of the second report).


## Where to start

- **If you curate OSDR records:** read [further-findings/FINDINGS.md](further-findings/FINDINGS.md), which has one row per finding and the change requested, and run the scripts in [verification-kit/](verification-kit/), which repeat findings against NASA's live record. 62 scripts: 59 for findings of the second report, 2 for items not counted among the findings (a quality observation, OSD-245, and a lesser item, OSD-565) and 1 for finding A1 of the first report. For the first report start with [FINDINGS.md](FINDINGS.md) and [CORRECTIONS.md](CORRECTIONS.md).
- **If you use OSDR data:** open "Affected studies at a glance" in [further-findings/FINDINGS.md](further-findings/FINDINGS.md) and the list of studies in [FINDINGS.md](FINDINGS.md). If your study is listed, read its finding before relying on the fields it names.
- **If you want to check our work:** read [how-it-was-tested/METHODS.md](how-it-was-tested/METHODS.md), then [further-findings/not-confirmed/](further-findings/not-confirmed/) for what did not survive, and [CORRECTIONS.md](CORRECTIONS.md).
- **The third set**, added on 25 December 2026, is in [third-set/FINDINGS.md](third-set/FINDINGS.md). Supporting values, source files and calculation descriptions are in [third-set/evidence.csv](third-set/evidence.csv).
- **The fourth set**, added on 29 December 2026, is in [fourth-set/FINDINGS.md](fourth-set/FINDINGS.md), with one row for each cell to confirm in [fourth-set/corrections.csv](fourth-set/corrections.csv).

## What is here

| Path | What it is |
|---|---|
| [`OSDR-findings-verification-report.pdf`](OSDR-findings-verification-report.pdf) | The first report, unchanged since 18 December 2026 |
| [`OSDR-further-findings-report.pdf`](OSDR-further-findings-report.pdf) | The second report |
| [`FINDINGS.md`](FINDINGS.md) | Index of the first report's findings, with a dated note at the top |
| [`CORRECTIONS.md`](CORRECTIONS.md) | Corrections to both reports: those of 20 December 2026 to the first, and those of 28 December 2026 to both |
| [`LEDGER.md`](LEDGER.md) | The dated record of reports, commits, what has been sent and what has not |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed in this repository, by date |
| [`evidence/`](evidence) | Evidence of the first report: 86 evidence sheets, 386 scripts with saved outputs, result tables; unchanged. Start with [`evidence/README.md`](evidence/README.md) |
| [`first-report-retest/`](first-report-retest) | Scripts, outputs and tables of the re-test behind the corrections |
| [`further-findings/`](further-findings) | Index, one sheet for each of the 58 findings of seriousness 1 and 2, a table of all 170 items, `not-confirmed/`, `tables/` and the working evidence |
| [`verification-kit/`](verification-kit) | 62 scripts (Python standard library only) with saved outputs |
| [`how-it-was-tested/`](how-it-was-tested) | The protocol, the tests with their limits, and their working files |
| [`third-set/`](third-set) | The third set, added on 25 December 2026 and not sent to NASA: `FINDINGS.md`, `findings.csv`, `evidence.csv` (supporting values, source files and calculation descriptions) and `additions.csv` |
| [`fourth-set/`](fourth-set) | The fourth set, added on 29 December 2026: `FINDINGS.md`, `findings.csv`, `evidence.csv`, `corrections.csv` (one row for each cell or field to confirm), `tables/` (five tables) and a script that repeats the two read-file checks |

## How the findings of the two reports were tested

[how-it-was-tested/METHODS.md](how-it-was-tested/METHODS.md) describes each test, what it can and cannot show, and its numbers. The tests, in its order:

- **First check**: every finding was first derived from NASA's record and the independent source by one run of the tool.
- **Second check**: for 38 of the 101 findings a second run, which was not shown the first run's result, derived it again.

Five further tests:

1. **Defence review**: a separate run argued NASA's side against the findings in three groups of studies; 53 items were reviewed, none fell and 6 were weakened.
2. **Reprocessing with corrected labels**: 10 findings, with a prediction written before the computation (6 confirmed, 4 could not decide, 0 failed).
3. **Blind check**: 153 neutral questions, 128 about items that we had found and 25 about records we believed correct, answered without being told what we had found and scored against a key.
4. **Script on the live record**: 62 stand-alone scripts; see METHODS for the dates and where they were run.
5. **Read-level comparison**: for 7 findings that attach a sequencing file or run to a sample, the first reads of NASA's file were compared with the archive's reads.

The re-derivation of the first report and the OSD-43 lead are described in METHODS; they are not counted among the tests.

## Limits

- The lists are not complete. Raw reads were examined only where a finding needed them, and several scans cover only studies whose processed tables we had.
- Some points cannot be settled from public data. Each entry says what is open for the depositing laboratory. Corrected values are requests; where the right value is not known the entry says which record would give it.
- For several findings the archive, not NASA, could itself be the side in error; the entry says so and gives the basis of its judgement.
- NASA's files were copied between 16 December 2026, 20:31 and 17 December 2026, 21:13 UTC (the first report gave these as 17 and 18 December 2026, the dates on the machine that made the copy). The first report compared them with NASA's live service on 18 December 2026; the second report's findings were examined between 18 and 20 December 2026 (UTC).
- No NASA data file, archive record or paper is copied here. Saved outputs show the fields compared; most list only the rows that differ, and some list every row of the compared fields. Sheets quote single sentences of papers where a finding rests on them.
- The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 in the second report was written from NASA's files and the archive records by one run of the tool, and a separate run then checked each statement of the entry against those files and records; each such entry gives a check that a person can do without the tool. This text check is not the second check described below, which derived a finding again from the start.

## Corrections and withdrawals

Corrections to both reports are in [CORRECTIONS.md](CORRECTIONS.md). If a finding here is shown to be wrong we will mark it withdrawn in this repository, with the reason, and keep the record of it.
We have not contacted the depositing laboratories. Where an entry lists a point as open for the laboratory, we ask NASA's curators to raise it with the depositor, or to tell us if they would prefer that we do.

## How to cite

Karan Prasad, "Further record and data-quality findings in the NASA Open Science Data Repository: second report", 20 December 2026, version 2 of the second report, https://github.com/thtskaran/osdr-data-quality-findings. The first report is "Record and data-quality findings in the NASA Open Science Data Repository: verification report", 18 December 2026, in the same repository.

## Contact

Karan Prasad, [connect@obvix.io](mailto:connect@obvix.io). Corrections to anything here are welcome: please open an issue or write.
