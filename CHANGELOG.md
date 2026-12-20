# Changelog

Dated entries, newest first. Times are UTC.

## 20 December 2026: ledger and tags added

Commit after `df0f012`. This update adds the ledger, [LEDGER.md](LEDGER.md), which records what was reported, when, which commit holds each report as it stood, what has been sent to NASA and what has not, and it changes two files. Two tags were created in the repository history: `first-report-as-sent-2026-12-18` (commit `5357a59`) and `second-report-2026-12-20` (commit `df0f012`). Neither report is changed: both PDFs are byte for byte as in `df0f012`.

### Added

- `LEDGER.md`: the ledger

### Removed

- Nothing.

### Changed

- `CHANGELOG.md`: this entry added at the top; the entry of 20 December 2026 below now names its commit (`df0f012`) and tag, and the 18 December entry names the tag of the commit that holds the first report as sent
- `README.md`: a line under the opening paragraph and a row in the table of contents of the repository that point to the ledger; the status table now names the two tags and says that the second report is to be sent to NASA as a reply to the email of 18 December 2026

### Difference in numbers

Added 1 file; removed 0; changed 2 (`CHANGELOG.md`, `README.md`). Nothing else differs from `df0f012`.

## 20 December 2026: further findings, corrections, tests and kit added; the zip removed

Commit `df0f012` (committed on 20 December 2026 at 04:33 UTC), tag `second-report-2026-12-20`. This update adds a second set of findings, the corrections to the first report, the description of how everything was tested, and a kit that repeats the findings. It removes one file. It changes three existing files by adding a dated note or by being rewritten (listed below). The report is unchanged.

### Removed

- `OSDR-findings-supplement.zip`. It duplicated [`evidence/`](evidence), which is the browsable copy of the same files, and a downloadable archive is harder to inspect than a folder. **No file was dropped.** We compared the list of files in the zip with the files in `evidence/` before removing it: the zip held 1176 files and evidence/ holds 1176 files; every path in the zip is in evidence/ with identical content, and evidence/ holds no file that the zip does not. Nothing was lost by removing the zip.

### Unchanged

- `OSDR-findings-verification-report.pdf`: the report (sent to NASA on 18 December 2026), byte for byte as committed on 18 December 2026, at the same path. To confirm: `git log --follow -- OSDR-findings-verification-report.pdf` lists only the two commits of 18 December 2026 below (`514ec4a`, `5357a59`), and `git diff 5357a59 HEAD -- OSDR-findings-verification-report.pdf` prints nothing.
- `evidence/`: every file keeps its path and content. The one addition is a dated note at the end of `evidence/README.md` (see below).
- `FINDINGS.md`: unchanged except for one dated paragraph under the title (see below).

### Changed

- `README.md`: rewritten as the front page of the whole repository: what it is, status on 20 December 2026, terms, where to start for three kinds of user, what is here, how the findings were tested, limits, corrections and withdrawals, how to cite, contact.
- `FINDINGS.md`: one paragraph dated 20 December 2026 added under the title; it points to [CORRECTIONS.md](CORRECTIONS.md) and to [further-findings/](further-findings/). The index itself is unchanged.
- `evidence/README.md`: a note dated 20 December 2026 added at the end. It says that the archive this file describes is no longer offered as a zip, and that `evidence/` holds the same files.

### Added

| Folder | Files added | Size (MB) | What |
|---|---|---|---|
| `(repository root)` | 3 | 1.92 | CORRECTIONS.md, CHANGELOG.md and OSDR-further-findings-report.pdf (README.md is rewritten and listed under Changed) |
| `first-report-retest` | 1 | 0.00 | re-test and adjudication working files |
| `first-report-retest/adjudication-numbers` | 25 | 0.04 | third derivation of twelve numbers: scripts and outputs |
| `first-report-retest/adjudication-plants` | 17 | 0.06 | third derivation of four differences (OSD-217, OSD-218/281): scripts and outputs |
| `first-report-retest/retest` | 63 | 0.12 | re-derivation of the 42 findings: RESULT.md, ledger, scripts, outputs, live comparison |
| `further-findings` | 4 | 0.62 | README.md, FINDINGS.md, findings.csv |
| `further-findings/evidence` | 1052 | 5.35 | working evidence: claim sheets, consolidated tables, scripts and saved outputs |
| `further-findings/not-confirmed` | 5 | 0.04 | quality observations, undetermined, withdrawn, leads |
| `further-findings/sheets` | 58 | 0.56 | one sheet per finding of seriousness 1 and 2 |
| `further-findings/tables` | 11 | 0.09 | tables of the affected rows of single findings |
| `how-it-was-tested` | 3 | 0.03 | METHODS.md, PROTOCOL.md and README.md |
| `how-it-was-tested/blind-check` | 153 | 1.06 | questions, answers, key, scoring |
| `how-it-was-tested/defence-review` | 55 | 0.16 | three defence reviews: RESULT.md, ledgers, scripts, outputs |
| `how-it-was-tested/lead-not-confirmed-OSD-43` | 10 | 0.03 | the OSD-43 lead: README, ledger, scripts, outputs |
| `how-it-was-tested/read-level-comparison` | 29 | 0.26 | the read-level comparison: RESULT.md, ledger, per-row verdicts, scripts, outputs |
| `how-it-was-tested/reprocessing-predictions` | 45 | 0.12 | predictions and reprocessing results |
| `verification-kit` | 128 | 0.76 | the scripts, run_all.py, README.md, saved outputs, kit_runs.json |

Totals: 1662 files added, 11.2 MB. Sizes: no file is larger than 5 MB except as stated; 1 added file over 1 MB (`OSDR-further-findings-report.pdf` 1.9 MB). No archive file (zip, tar, gzip) is included. NASA's data files and the papers are not redistributed: files that are copies of NASA tables or of downloaded archive records were left out; each README of a working folder says in general terms what is not included.

Main additions in plain words:

- [`CORRECTIONS.md`](CORRECTIONS.md): corrections to the first report. Five are corrections of substance (first report B2, B3, A9, A1 and A5) and the rest are definitions the report left unstated. Also in the second report.
- [`further-findings/`](further-findings): 101 further findings, 58 finding sheets, the machine-readable table of 170 rows, and what did not survive.
- [`verification-kit/`](verification-kit): 62 scripts: 59 for findings of the second report, 2 for items not counted among the findings (a quality observation, OSD-245, and a lesser item, OSD-565) and 1 for finding A1 of the first report. The saved output of each of the 62 scripts carries the UTC time of its run, printed by the script itself: all 62 ran between 01:55 and 02:05 UTC on 20 December 2026, and all 62 end with the line FINDING REPRODUCED. Separately, 6 scripts were run from the published folder itself on 20 December 2026 (UTC): OSD-128, OSD-301, OSD-532, OSD-625, OSD-683, OSD-210; all 6 ended with FINDING REPRODUCED.
- [`OSDR-further-findings-report.pdf`](OSDR-further-findings-report.pdf): the second report, dated 20 December 2026, on the further findings and the corrections (173 pages, built from the same structured source as the finding sheets).
- [`how-it-was-tested/`](how-it-was-tested): the protocol, the tests, their working files.
- [`first-report-retest/`](first-report-retest): the working files of the re-test of the first report.

### Difference in numbers

Added 1662 files (11.2 MB); removed 1 file (`OSDR-findings-supplement.zip`, 11.8 MB); changed 3 files (`FINDINGS.md`, `README.md`, `evidence/README.md`).

## 18 December 2026: first publication and proof-read revision

Two commits, both on 18 December 2026.

- `514ec4a` (15:49 UTC): "Verification report on record and data-quality findings in NASA's Open Science Data Repository". Added the report (PDF), `FINDINGS.md`, `README.md`, the evidence supplement as a zip, a file of integrity checksums for the report and the zip, and the same evidence unpacked into `evidence/`. 42 findings in 80 studies, each derived at least twice by independent checks. The report states: repository downloaded 17 and 18 December 2026, compared with the live service on 18 December 2026.
- `5357a59` (17:45 UTC; tag `first-report-as-sent-2026-12-18`): "Proof-read revision of the report; integrity checksums removed". The report text was proof-read item by item against NASA's files and the live service before being sent: corrections of detail in several findings (numbers, sample names, file names, wording); no finding added or withdrawn. The count of studies affected became 87, because finding E1 now lists all 19 studies it names. The file of checksums was removed, because the repository would be updated as corrections are confirmed.
