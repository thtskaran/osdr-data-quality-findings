# How the findings were tested

This page describes how each finding in this repository was tested, what each test can and cannot show, and where the tests fell short. The numbers below are counted from the tables in [`further-findings/`](../further-findings/) and from the working files in this folder.

The analysis was carried out with Argus ([argus.obvix.io](https://argus.obvix.io)), an AI-assisted research tool. The first check, the second check and each further test were separate runs of the tool. A run was not shown the results it was checking. Independence here means separation of information, not a different tool.
Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool, and a separate run then checked each statement of the entry against those files and records (a text check, not the second check of section 3.1, which derives a finding again from the start); each such entry gives a check that a person can do without the tool, and the [verification kit](../verification-kit/) repeats 62 findings from NASA's live record with the Python standard library alone.

## 1. The protocol

Every candidate error was tested under the protocol in [PROTOCOL.md](PROTOCOL.md), which is written in full there. In short:

1. Read NASA's record as it is today, and confirm against NASA's live service (metadata, file list with dates, ISA archive).
2. Read the original deposit that the record should agree with: the sequence or array archives (GEO, ENA, BioSample, ArrayExpress, BioStudies), the paper and its supplement, or a sister study.
3. Where the matter turns on the data, read the raw or processed data (marker genes for tissue or sex, read counts, raw array files), after stating the test and its threshold and validating it on cases where the answer is known.
4. Consider every innocent explanation (a convention, a quality-control exclusion, intended reuse, a detection limit, a mistake in the run's own matching) and say why it does or does not account for what is seen.
5. Give one verdict. For the first checks the words are CONFIRMED, CONFIRMED IN PART, NOT CONFIRMED, ALREADY CORRECTED and CANNOT DETERMINE; in the later tests STANDS, STANDS WITH A CAVEAT, WEAKENED, FALLS and CANNOT TEST.
6. Say where the error is, in our judgement (NASA's record, the original deposit that NASA copied, the sample as collected by the laboratory, or not determined), say on what basis, and give a five-minute check that needs a browser and a spreadsheet only.

A claim that turns out false, weaker than stated, or already corrected by NASA counts as a result like any other.

## 2. Folders of the working files

| Folder | What it holds |
|---|---|
| `further-findings/evidence/second-batch`, `third-batch`, `fourth-batch`, `fifth-batch`, `label-reading` | The five rounds in which the further findings were found and first checked: record fields; tissue identity and plants; attachments of files to samples and comparison with the archive; further leads; NASA's sample labels read side by side with the archive. Claim sheets are named by working id (for example N04, TP03, A02, LB05) |
| the folders `x5` to `x11` and `fourth-batch-x8` inside them | The second checks of those rounds. Their sheets have a letter and a number (S1, F4, E3) that are not first-report ids |
| [`defence-review/`](defence-review/) | The defence reviews: attachments of files or runs to samples, labels, plants |
| [`reprocessing-predictions/`](reprocessing-predictions/) | Reprocessing with corrected labels against predictions written beforehand |
| [`blind-check/`](blind-check/) | The blind check: the questions, the answers (non-plant and plant studies), the key and the scoring |
| [`read-level-comparison/`](read-level-comparison/) | The read-level comparison |
| [`lead-not-confirmed-OSD-43/`](lead-not-confirmed-OSD-43/) | The lead on OSD-43 |
| [`../verification-kit/`](../verification-kit/) | The scripts on the live record |
| [`../first-report-retest/`](../first-report-retest/) | The re-derivation of the first report (`retest`) and the two adjudications of its differences (`adjudication-numbers`, `adjudication-plants`) |

## 3. The tests: what they can show and what they cannot

Where a test fixed its method before running, the folder of the test holds a file `stated-before-running.md` with the tests, thresholds and predictions as they were written before the data were read.

A first check was made for every finding and a second check for 38 of the 101; then five further tests, each applied to the findings it suits (section 6). No check showed a finding to be wrong; the defence review weakened 6 of the 53 items it reviewed (section 3.2). Sections 4 and 5 describe the re-derivation of the first report and one lead; they are not counted among the tests.

### 3.1 First check and second check

Each finding was first derived from NASA's record and the independent source by one run of the tool. For 38 of the 101 findings a second run, which was not given the first run's code or result, derived it again; the entry names that check where it exists. The other findings rest on the first check and on the later tests that touched them (section 6).
**Can show:** that a finding is reproducible by a run that did not make it, and where two derivations disagree. **Cannot show:** that both are right when both read the same record in the same way, and nothing that requires the laboratory's own records.

### 3.2 Defence review

A separate run argued NASA's side against the items in three groups (attachments of files or runs to samples, labels, plants), looked for the strongest objection a curator could make, and wrote the sentence that is safe to send. The three defence reviews covered 53 items: 47 are among the 101 findings and 6 among the items not counted. Each item was reviewed once. The file RESULT.md of each review counts the rows of its ledger (15, 21 and 28 rows; 64 in all), and this table counts items (15, 20 and 18; 53 in all). The two differ because a ledger row can concern a first-report finding, a follow-up claim on an item that another row already covers, or an item that the final ledger carries under another working id; the ledgers are published as they were written.

| Defence review of | Items reviewed | Stands | Stands with a caveat | Weakened | Could not decide |
|---|---|---|---|---|---|
| attachments of files or runs to samples | 15 | 11 | 3 | 1 | 0 |
| labels | 20 | 10 | 6 | 3 | 1 |
| plants | 18 | 10 | 6 | 2 | 0 |
| all three reviews | 53 | 31 | 15 | 6 | 1 |

Four findings moved down from seriousness 2 to 3 because of the review: R2-059 (OSD-54); R2-065 (OSD-295); R2-069 (OSD-916); R2-070 (OSD-36). **Can show:** which statements survive the best objection we could think of, and the wording the evidence allows. **Cannot show:** the objection nobody thought of; the reviewing run was one run per group and was not NASA.

### 3.3 Reprocessing with corrected labels

For 10 findings (11 studies) a prediction was written before the computation: if the corrected labels are right, an independent quantity (a table in the paper, marker genes, a developmental stage score) should move in a stated direction. NASA's data were then reprocessed with the corrected labels. Result: 6 confirmed (4 outright, 2 with a caveat: for example OSD-29 has one array per group, so the test has no power, and OSD-936 has six usable samples, so expression cannot reach P below 0.10),
4 could not decide (OSD-29, OSD-720, OSD-14, OSD-561 and OSD-562; each entry gives its reason), 0 failed.
**Can show:** that the corrected assignment reproduces independent evidence that the recorded assignment does not. **Cannot show:** which of two labels is right when the data cannot tell them apart; and no finding rests on this test alone. Gene counts recomputed from NASA's published count tables lack NASA's per-gene length offsets and can run up to 1.5 times high, so counts were only ever compared with counts from the same method.

#### Statements we limit because of this test

For OSD-38 and OSD-476 we state no gene-count change. Removing any three of OSD-38's ground samples moves the count anywhere from 0 to 4,418; the count for OSD-476 depends on the model up to tenfold.
What is robust is composition: the extra samples differ from the true controls more than any other split of the samples does, and NASA's fold changes follow the extra samples.

### 3.4 Blind check

153 neutral questions (for example "compare the strain recorded for every mouse with the GEO record and paper; list any that do not agree") were written by us, 128 about items that we had found and 25 about records for which we knew of no error in the field asked about (decoys). A run was given one set of questions and the protocol, was not allowed to read any other file of the project, and was not told which were decoys or what we had found. It answered DISCREPANCY, NO DISCREPANCY or CANNOT DETERMINE with rows, evidence and a confidence. Its answers were then compared with a key. The protocol is in [PROTOCOL.md](PROTOCOL.md); the questions, answers, key and scoring are in [`blind-check/`](blind-check/).

| First check had found it | Items | Confirmed by the blind check | Confirmed in part | Undetermined | Withdrawn |
|---|---|---|---|---|---|
| confirmed in full | 66 | 63 | 3 | 0 | 0 |
| confirmed in part | 49 | 34 | 14 | 0 | 1 |
| could not determine | 13 | 0 | 9 | 2 | 2 |
| all items put to the blind check | 128 | 97 | 26 | 2 | 3 |

Of the 128 items, 66 are among the 101 findings, 60 among the items not counted and 2 are first-report findings. The first check had confirmed 66 of the 128 items in full, 49 in part and could not determine 13. 97 of the 115 items that the first check had confirmed (in full or in part) were confirmed in full by the blind check (84%; 95% interval 77 to 90); of the other 18, 17 were confirmed in part, 1 was withdrawn and none was undetermined. Of the 25 decoys, 23 came back with no discrepancy and 2 with a discrepancy; both were genuine errors already known from other rounds of our work (OSD-178 sample GSM526647, and the mock collection times of OSD-510), so they are re-finds, neither new errors nor false alarms. A third item that the scoring called new (OSD-478, tag 2C38/2C39 on one animal) is first report C6.
The blind check produced no new confirmed error outside the known set; its yield was withdrawals, downgrades and changes of seriousness. The items put to the test were ours and the questions were written by us. **Can show:** whether a run given only a neutral question reaches the same facts. **Cannot show a low false-alarm rate:** the decoys sat in studies with other known errors and asked about a different field, so 0 false alarms in 25 is a soft figure.

### 3.5 Script on the live record

A stand-alone Python script for each item downloads the record from NASA's live service and the independent source, prints the rows that disagree next to the counts the entry states, and ends with `FINDING REPRODUCED` or `FINDING NOT REPRODUCED`. 62 scripts: 59 for findings of the second report, 2 for items not counted among the findings (a quality observation, OSD-245, and a lesser item, OSD-565) and 1 for finding A1 of the first report. The saved output of each of the 62 scripts carries the UTC time of its run, printed by the script itself: all 62 ran between 01:55 and 02:05 UTC on 20 December 2026, and all 62 end with the line FINDING REPRODUCED. Separately, 6 scripts were run from the published folder itself on 20 December 2026 (UTC): OSD-128, OSD-210, OSD-301, OSD-532, OSD-625, OSD-683; all 6 ended with FINDING REPRODUCED. The scripts use only the Python standard library; we ran them with Python 3.14 and have not run them with any other version. Writing the scripts corrected our wording of five items (OSD-303, OSD-272, OSD-128, OSD-245 and OSD-379; the OSD-245 item is now a quality observation).
**Can show:** that the record still shows the discrepancy the entry describes, with the same counts; it does not show that the finding is right, because the counts a script expects are the ones we wrote. **Cannot show:** the parts that rest on reading sequences or a paper; each script says what remains. A NOT REPRODUCED line would mean that the record has changed or the test's wording needs a look, not that the finding was wrong.

### 3.6 Read-level comparison

For the findings that say a sequencing file or run is attached to the wrong sample (OSD-720, OSD-825, OSD-871, OSD-86, OSD-340, OSD-350 and OSD-391) we compared the first 350 KB of each NASA read file with the archive's read files for the run, in order and by sequence (4,000 reads of read 1 from NASA, 1,000 to 4,000 from the archive). The protocol was fixed in advance; four changes made after seeing results are logged in the notes. The working files are in [`read-level-comparison/`](read-level-comparison/).

Results. **OSD-720, OSD-825 and OSD-871** (NASA names its files by sample): for all 32 disputed rows (8, 11 and 13) NASA's raw file is identical in order and sequence to the run of the animal the finding names and not to the run the archive assigns to the sample; all 91 correctly attached rows are identical to their own run; no row contradicts the finding. For OSD-871 NASA serves the sample-named file only trimmed, and there 10 of the 13 disputed rows are confirmed by an order-free measure that was fixed after the first study.
**OSD-86, OSD-340, OSD-350 and OSD-391** (NASA names its files by run): each readable NASA file is the run it is named for, and this is not the archive run of the sample NASA names (OSD-340 52 of 52 files, OSD-350 30 of 30, OSD-391 62 of 62 readable); for OSD-86 the files are the runs for 7 of 8 runs on both mates and 8 of 8 on one mate. For these four studies the test can show only that a file is the run it is attached to; which sample a run belongs to rests on the archive's metadata, as before.
**Not done or weaker.** The OSD-350 test of the species of the 30 assemblies was not done. For OSD-391 only two rows differ in species name and both are taxonomy renames, so a species claim is weakened. Of NASA's OSD-391 read files, 8 are not valid gzip as served (the archive's copies are not affected), a separate point that we have not explained. Only the first 350 KB of each file was read, so a file could in principle change after that point; the consistency of both mates makes a mixed file implausible but does not exclude it.
**Can show:** that NASA's file is, or is not, the run of the sample it is attached to. **Cannot show:** which animal a run belongs to when NASA names files by run.

## 4. Re-derivation of the first report

All 42 findings of the report sent on 18 December were re-derived from scratch from NASA's current files on 19 December 2026 (UTC), and the live service was compared on 19 December. 32 stand exactly as written, 9 needed a number or a phrase corrected, 1 (first report B2: it named five samples; at least eight are affected), none falls and NASA had corrected none.
Where the re-test's number differed from the report's, a third derivation traced the cause. The outcome is in [CORRECTIONS.md](../CORRECTIONS.md); the working files are in [`first-report-retest/`](../first-report-retest/).

## 5. A lead that was checked and not confirmed (OSD-43)

OSD-43 (E. coli clinorotation) showed a near-total sign reversal between the paper and NASA's table. NASA's table follows the deposit's labels and files exactly, and the paper's tables are the mirror image of the deposit's labels; public data cannot say which of the two is wrong.
Nothing was reported. The lesson was applied to OSD-14, whose finding rests on NASA's own internal contradiction and not on a sign. See [`lead-not-confirmed-OSD-43/`](lead-not-confirmed-OSD-43/).

## 6. How many of the 101 findings saw each test

| Test | Findings of the 101 that it touched |
|---|---|
| First check | all 101 |
| Second check | 38 |
| Blind check | 67 |
| Defence review | 47 |
| Reprocessing with corrected labels | 10 |
| Script on the live record | 59 |
| Read-level comparison | 7 |

The blind check touched 67 findings. 66 of the 67 findings were the subject of a blind question; R2-009 was found by the answer to a question about a record with no known error (a decoy). Each entry lists the checks that were applied to it; a finding that saw few tests stands only on what it met.

## 7. Limits

- NASA's files were copied between 16 December 2026, 20:31 and 17 December 2026, 21:13 UTC (the first report gave these as 17 and 18 December 2026, the dates on the machine that made the copy).
- The decoys sat in studies with other known errors and asked about a different field, so the 0 false alarms in 25 are a soft figure.
- For some findings the depositors' record, not NASA's, could itself be the side in error, and only the depositing laboratory can say: those whose entries give the depositors' record alone as the basis are marked 'to be confirmed by the depositor' under 'Where the error is, in our judgement', and each entry asks the depositor to confirm.
- Read counts and read-level comparison: for the findings that attach runs to samples (OSD-720, OSD-825, OSD-871) NASA's read counts equal the archive's read count of another sample, and the first 350 KB of each disputed file was compared read by read (section 3.6); the rest of each file was not read.
- Expression tests could not decide OSD-29, OSD-720, OSD-14, OSD-561 and OSD-562.
- OSD-901 is undetermined: the archive contradicts itself and no data test shows which tubes flew.
- Items with transcripts of a foreign tissue are sorted into findings and quality observations by the rule in the Terms of the [front-page README](../README.md#terms); the marker genes used for each item are named in its entry or statement.
- Reprocessed gene counts are not NASA's counts (no per-gene length offsets); only method-against-method comparisons are meaningful.
- All runs were of the same tool; the blind check and the defence review reduce, but do not remove, the chance of a shared error.
- During the tests we contacted nobody: no NASA staff, no laboratories, no authors.

## 8. What did not survive

See [`further-findings/not-confirmed/`](../further-findings/not-confirmed/) for the 5 withdrawn items (with reasons), the 15 quality observations, the 11 undetermined items and the OSD-43 lead, and [CORRECTIONS.md](../CORRECTIONS.md) for the statements of the first report that we correct.
