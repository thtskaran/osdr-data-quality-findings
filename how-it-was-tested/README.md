# How it was tested: working files

[METHODS.md](METHODS.md) describes each test and its numbers. This folder holds the working files of the tests.

| Folder or file | What it holds |
|---|---|
| [`PROTOCOL.md`](PROTOCOL.md) | The protocol that the blind check and the defence review followed |
| [`blind-check/`](blind-check) | The 153 questions as put to the runs, their answers, the key that records which question came from which finding or decoy, and the scoring (`RESULT.md`, `scores.csv`, `statuses.csv`) |
| [`defence-review/`](defence-review) | The three defence reviews (attachments, labels, plants): for each, `RESULT.md`, a ledger with one row per claim, scripts and saved outputs |
| [`reprocessing-predictions/`](reprocessing-predictions) | Reprocessing with corrected labels against predictions written beforehand: `predictions.md`, `RESULT.md`, a ledger, scripts and outputs |
| [`read-level-comparison/`](read-level-comparison) | The comparison of the first reads of NASA's files with the archive's reads, for seven findings that attach files or runs to samples: `RESULT.md`, a ledger, per-row verdicts, scripts and outputs |
| [`lead-not-confirmed-OSD-43/`](lead-not-confirmed-OSD-43) | A lead that was checked and not confirmed: its README, a ledger, scripts and outputs |

Where a test fixed its method before running, its folder holds `stated-before-running.md`: the tests, thresholds and predictions as written before the data were read. `RESULT.md` is a short statement of the result, written from the ledgers.

## What is not included

Working notes and logs; the assignments given to the runs (the questions of the blind check are included); copies of NASA's and the archives' records; files larger than 500 KB; and scripts that need analysis code that is not in this repository (their saved outputs are included).
