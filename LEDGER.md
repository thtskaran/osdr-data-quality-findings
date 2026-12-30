# Ledger

This file is the record of what we have reported about NASA's Open Science Data Repository (OSDR), when, and where each
report sits in this repository's history exactly as it stood. It also records what has been sent to NASA and what has not,
and what we have and have not done. Entries are added at the end with their date; an earlier entry is never rewritten.

The analysis was carried out with Argus ([argus.obvix.io](https://argus.obvix.io)), an AI-assisted research tool.

## The reports, and the commits that hold them

| Report | Dated | Commit that holds it as it stood | Tag | Sent to NASA |
|---|---|---|---|---|
| **First report**: 42 findings in 87 studies ([OSDR-findings-verification-report.pdf](OSDR-findings-verification-report.pdf)) | 18 December 2026 | `5357a5917543162a773365e5faa28f1ff79e42cf`, committed on 18 December 2026 at 17:45 UTC | `first-report-as-sent-2026-12-18` | **Sent** by email on 18 December 2026, and submitted through NASA's contact form on the same day |
| **Second report**: 101 further findings in 90 studies, and corrections to 11 findings of the first report ([OSDR-further-findings-report.pdf](OSDR-further-findings-report.pdf)) | 20 December 2026 | `df0f01275a6545d433810c3486b1291ab0c58a95`, committed on 20 December 2026 at 04:33 UTC | `second-report-2026-12-20` | **Not sent.** This version was revised before sending; the revised version in the next row is the one that was sent |
| **Second report, revised**: 101 further findings in 90 studies, and corrections to 11 findings of the first report ([OSDR-further-findings-report.pdf](OSDR-further-findings-report.pdf)) | 20 December 2026 | `7675dc587452f9cbe2a39f373cdcb76c566a3f03`, committed on 20 December 2026 at 15:42 UTC | `second-report-revised-2026-12-20` | **Sent** by email on 20 December 2026, as a reply to the email of 18 December 2026 |
| **Third set**: 63 findings, one question and five additions to previously reported items ([third-set/FINDINGS.md](third-set/FINDINGS.md)); no report was written | 25 December 2026 | The commit that carries the tag in the next column | `third-set-2026-12-25` | **Not sent.** Published in this repository only |
| **Fourth set**: 8 findings and one question ([fourth-set/FINDINGS.md](fourth-set/FINDINGS.md)); no report was written | 29 December 2026 | The commit that carries the tag in the next column | `fourth-set-2026-12-29` | **Sent on 30 December 2026.** By email to NASA's curators, as a reply in the thread of the earlier emails, with a workbook that has one row for each cell to confirm |

To see the repository exactly as it stood for a report, open the tag: for the first report,
[github.com/thtskaran/osdr-data-quality-findings/tree/first-report-as-sent-2026-12-18](https://github.com/thtskaran/osdr-data-quality-findings/tree/first-report-as-sent-2026-12-18);
for the second as first published,
[github.com/thtskaran/osdr-data-quality-findings/tree/second-report-2026-12-20](https://github.com/thtskaran/osdr-data-quality-findings/tree/second-report-2026-12-20);
for the second as revised, which is the version that was sent,
[github.com/thtskaran/osdr-data-quality-findings/tree/second-report-revised-2026-12-20](https://github.com/thtskaran/osdr-data-quality-findings/tree/second-report-revised-2026-12-20).
With a clone: `git checkout first-report-as-sent-2026-12-18`.

The first report's PDF has not changed since the commit above: `git log --follow -- OSDR-findings-verification-report.pdf`
lists only the two commits of 18 December 2026. What we have since corrected in it is in [CORRECTIONS.md](CORRECTIONS.md), not in the file.

## Entries by date (UTC)

**18 December 2026, 15:49.** Commit `514ec4a`. First publication of this repository: the first report, its index
([FINDINGS.md](FINDINGS.md)), the evidence in [`evidence/`](evidence), and the same evidence as one archive file.

**18 December 2026, 17:45.** Commit `5357a59` (tag `first-report-as-sent-2026-12-18`). The report after a proof-reading
against NASA's files and live service: corrections of detail, no finding added or withdrawn. This is the state in which the
report was sent.

**18 December 2026.** The first report was sent to NASA by email, and submitted through NASA's contact form.

**19 and 20 December 2026.** What was done between the two reports:

- All 42 findings of the first report were derived again from NASA's current files. None falls.
  11 carry a corrected sentence (5 statements that were wrong or too strong as written,
  6 that left out a definition). See [CORRECTIONS.md](CORRECTIONS.md) and [`first-report-retest/`](first-report-retest).
- NASA's live files for the studies of the first report were compared with our copy on 19 December 2026: none had been corrected.
- The further findings were written up, each from NASA's files and the depositors' record, and put through the checks
  described in [how-it-was-tested/METHODS.md](how-it-was-tested/METHODS.md). What did not survive is in
  [`further-findings/not-confirmed/`](further-findings/not-confirmed).
- 62 scripts: 59 for findings of the second report, 2 for items not counted among the findings (a quality observation, OSD-245, and a lesser item, OSD-565) and 1 for finding A1 of the first report. Their saved outputs are in [`verification-kit/`](verification-kit).

**20 December 2026, 04:33.** Commit `df0f012` (tag `second-report-2026-12-20`). The second report and everything behind it
were added: the index and sheets of the further findings, the corrections to the first report, the verification kit and the
description of the checks. The archive file of the first publication was removed, because it duplicated `evidence/` file
for file. The full list of files added, changed and removed is in [CHANGELOG.md](CHANGELOG.md).

**20 December 2026.** This ledger was added, and the two tags named above were created.

**20 December 2026.** Before the second report was sent, it was proofread word for word, and every finding was checked again by independent runs of the tool, working only from this public repository and NASA's live service. The report was revised. The revised report is the one that will be sent, as a reply to the email of 18 December 2026. It is held by the commit that carries the tag `second-report-revised-2026-12-20`; the hash of that commit is entered in the next entry. The report as first published on 20 December 2026 stays at `df0f012` (tag `second-report-2026-12-20`) and is not the one that will be sent. The number of findings is 101, split 28 / 30 / 43 by seriousness, as in the report first published. The files that changed are listed in [CHANGELOG.md](CHANGELOG.md).

**20 December 2026, 15:42.** Commit `7675dc5` (tag `second-report-revised-2026-12-20`). This is the commit that the entry above refers to: it holds the revised second report and every file that changed with it. Its full hash is `7675dc587452f9cbe2a39f373cdcb76c566a3f03`.

**20 December 2026.** The hash of that commit was entered in the table at the top of this ledger. One word was corrected in [README.md](README.md): the line that says how to cite the second report read "version 1", and the cover of the report reads "version 2"; the line now reads "version 2". Neither report changed: both PDF files are byte for byte as in commit `7675dc5`.

**20 December 2026, 18:18.** Commit `cab0f23`. The commit that made the two changes of the entry above.

**20 December 2026.** The revised second report was sent to NASA by email, as a reply to the email of 18 December 2026. The file sent is [OSDR-further-findings-report.pdf](OSDR-further-findings-report.pdf) as held by commit `7675dc5` (tag `second-report-revised-2026-12-20`); it has not changed since that commit. The second report as first published (commit `df0f012`) was not sent.

**25 December 2026.** A third set was added in [`third-set/`](third-set): 63 findings (7 of seriousness 1, 32 of seriousness 2 and 24 of seriousness 3), one question, and five additions to previously reported items. No report was written for it, and it has not been sent to NASA: it is published in this repository only. It is held by the commit that carries the tag `third-set-2026-12-25`. We made 5,410 comparisons of recorded values, text, search results, file listings and file checksums against files NASA served on 23 and 24 December 2026 (UTC) for 115 studies, counting repeated comparisons separately. All 5,410 matched, and 411 of 411 metadata files were byte for byte identical to our copies. Of the 2,333 rows of the evidence table, 1,876 were covered by these comparisons. The other 457 were excluded: 393 because their values were read from or calculated from NASA's count tables, and 64 because they were counted from NASA's differential-expression tables. The opening sentence of [README.md](README.md) was reworded: it said "our findings of errors in records and processed tables" and now says "our findings on the quality of records and processed tables", because many findings show that two records disagree without showing which of them is in error. The README also distinguishes the scope, seriousness scale and checks of the third set from those of the two reports. Neither report changed: both PDF files are byte for byte as before.

**28 December 2026.** NASA replied by email to the two reports. We answered its questions on the same day, with the names of the files and samples concerned in OSD-244, OSD-246, OSD-515 and OSD-576 (first report A3, A9, A4 and A5).

**28 December 2026.** Changes by NASA, as we saw them in its live service on that day (UTC):

- **First report A6, OSD-771.** The age is corrected in `s_OSD-771.txt` for the 16 samples. All 80 rows now agree with the age codes YNG and OLD in the sample names. The four processed files that were built on the old ages are no longer served: the run sheet, the sample table and both differential-expression tables. The count tables are still served.
- **First report A10, OSD-719.** The processed files, among them the run sheet that assigned files to the wrong samples, are no longer served. The raw read files, their checksum list and the metadata are. New processed files had not been published.
- In the other 207 studies with a finding, no file had been added or replaced since 17 December 2026, by the dates that NASA's service gives. (209 studies in all: those in the study columns of the two findings indexes and of `third-set/findings.csv`, each counted once.)

**28 December 2026.** Corrections to both reports were added to [CORRECTIONS.md](CORRECTIONS.md): the request of first report A9 is replaced, because NASA's protocol text already explains the sample that was left out; the wording of first report A3 and A4 is more careful about what transcript counts can show; and six requests of the second report are amended (R2-010, R2-012, R2-033, R2-034, R2-035 and R2-053). Eleven study numbers were added to [studies_named.csv](further-findings/studies_named.csv). No finding is withdrawn, and neither report changed.

**28 December 2026, later the same day.** A further change by NASA, as we saw it in its live service at 20:21 UTC:

- **First report A5, OSD-576.** The sample `RR23_R-TA_VIV_V1` is no longer in the record: its row is gone from `s_OSD-576.txt` and from the assay table, which now hold 26 samples instead of 27, and its raw read files are no longer served. Nothing else in the metadata differs from our copy of 17 December 2026, so the euthanasia dates of first report C2 are as they were. The processed files, among them the count tables and the differential-expression tables, are no longer served; the raw read files of the other 26 samples, two checksum lists and the metadata are. New processed files had not been published. NASA has not told us its reason for this change.
- We listed the files of all 209 studies with a finding again between 20:25 and 20:28 UTC. In the 206 studies other than OSD-576, OSD-719 and OSD-771, no file had been added or replaced since 17 December 2026, by the dates that NASA's service gives.

**29 December 2026.** A further change by NASA, as we saw it in its live service on that day (UTC):

- **First report A7, OSD-418.** NASA has processed this study again. The count column of `MM_GST_PWB40_571577` is no longer a copy of the column of `MM_GST_PWB100_571576`, and no two of the eight columns are identical. The trimming report of `MM_GST_PWB40_571577` now counts 80,997,287 reads, the number that the assay table gives for this sample; the earlier one counted 71,109,207, the number of the other animal. The processed copy of its raw read file now has the size of the submitted file and the MD5 checksum that NASA lists for it. In NASA's differential-expression table, 46 genes have an adjusted p-value below 0.05 between the two groups; in the earlier table 2 had. NASA also moved from version F to version G of its processing pipeline (GL-DPPD-7101), so the difference between the two lists cannot be put down to the replaced file alone. The sample table `s_OSD-418.txt` is as in our copy of 17 December 2026.
- We listed the files of all 209 studies with a finding again between 12:27 and 12:30 UTC. In the 205 studies other than OSD-418, OSD-576, OSD-719 and OSD-771, no file had been added or replaced since 17 December 2026, by the dates that NASA's service gives.

**29 December 2026.** A fourth set was added in [`fourth-set/`](fourth-set): 8 findings (1 of seriousness 1, 2 of seriousness 2 and 5 of seriousness 3) and one question, in 12 studies. No report was written for it. It was prepared for NASA's curators and had not been sent when this entry was written. It is held by the commit that carries the tag `fourth-set-2026-12-29`. The sample, assay and investigation tables it quotes were downloaded from NASA's service on 29 December 2026 (UTC) and were byte for byte identical to our copies of 17 December 2026. Neither report changed: both PDF files are byte for byte as before.

**30 December 2026.** The fourth set was sent to NASA's curators by email, as a reply in the thread of the earlier emails, with a workbook that has one row for each of its 129 cells or fields to confirm. No reply had been received when this entry was written. Before it was sent, the sample, assay and investigation tables of nine of the set's 12 studies were downloaded from NASA's service again (30 December 2026, 16:02 UTC) and were byte for byte identical to our copies; the tables of OSD-401, OSD-481 and OSD-483 were not compared again on that day. No finding, number, sheet, table or script changed, and neither report changed.

**30 December 2026.** A further change by NASA, as we saw it in its live service on that day (21:10 UTC):

- **OSD-244** (the study of first report A3). In the sample table `s_OSD-244.txt`, the field `Comment[Euthanasia Date]` of the ten flight samples `Mmus_C57-6T_TMS_FLT_ISS-T_Rep1_F1` to `Mmus_C57-6T_TMS_FLT_ISS-T_Rep10_F10` now gives one day for each sample: 06-Feb-2018 for F1 and F2, 07-Feb-2018 for F3, F4 and F5, 08-Feb-2018 for F6 and F7, and 09-Feb-2018 for F8, F9 and F10. Before, all ten rows gave the range "06-Feb-2018 to 09-Feb-2018". No other cell of the table changed (58 rows and 64 columns, compared cell by cell), and the assay and investigation tables are byte for byte as in our copy. This is not a correction of what first report A3 describes, and no count table or other processed file of the study has a new date.
- The sample, assay and investigation tables of OSD-246 and OSD-515 were byte for byte as in our copies.
- We listed the files of 208 of the 209 studies with a finding again at about 21:15 UTC; one study was not listed on that day. In the 203 listed studies other than OSD-244, OSD-418, OSD-576, OSD-719 and OSD-771, no file had been added or replaced since 17 December 2026, by the dates that NASA's service gives.

## What has not been done, as of the last entry

- **The third set has not been sent to NASA.** It is published in this repository only; the email of 30 December 2026 names its folder in one sentence.
- **We cannot say which other findings NASA has looked at.** On 28, 29 and 30 December 2026 we saw changes in OSD-244, OSD-418, OSD-576, OSD-719 and OSD-771. In the other
  203 studies with a finding that we listed on 30 December 2026, the dates of NASA's files showed nothing added or replaced since 17 December 2026. This does not
  show what work is under way.
- **We have not contacted any depositing laboratory.** Where a finding lists a point as open for the laboratory, we ask
  NASA's curators to raise it with the depositor, or to tell us if they would prefer that we do.
- **We have not examined everything.** The lists are not complete, and the limits of each check are stated in
  [README.md](README.md) and in [how-it-was-tested/METHODS.md](how-it-was-tested/METHODS.md).

## How this ledger is kept

- When NASA replies, when a record is corrected, or when a finding is disputed, an entry is
  added with the date and, where it applies, the id of the finding.
- A finding that is shown to be wrong is marked withdrawn in this repository, with the reason; the record of it is kept.
- A report that has been sent is never edited. Corrections to it are published beside it.
