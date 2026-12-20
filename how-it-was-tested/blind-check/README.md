# Blind check

In the blind check, 153 questions about NASA's records were put to separate runs of the tool, which were not told what the answers were. Some of the questions concerned findings that the first checks had confirmed; some concerned records with no known error (decoys). This page describes what the runs were given, what they could read, how the questions and the decoys were made, and how the answers were scored. The protocol that the runs also followed is in [../PROTOCOL.md](../PROTOCOL.md). "Question" here is the working files' "brief". The question files are reproduced exactly as they were given, so the column `what_to_report` of every question addresses the answering run as "you".

| Folder | What it holds |
|---|---|
| [`questions/`](questions) | The batch files `briefs_*.csv`: the questions as given, each with the outside source to compare with (153 in all) |
| [`answers/`](answers) | The answers of each run (`answers_*.csv`), with scripts and saved outputs. Folders `non-plant-1` to `non-plant-4` and `plant` |
| [`key/`](key) | The key, with the scripts that built the questions and the decoys. It says which questions are decoys and which finding each question is about; the runs did not see it |
| [`scoring/`](scoring) | The scoring of the answers against the key: `RESULT.md`, per-question scores (`scores.csv`), final status of each finding (`statuses.csv`), the scoring script |

## 1. What a run was given

One batch file: `briefs_NP1.csv` to `briefs_NP4.csv` for non-plant studies, `briefs_P1.csv` and `briefs_P2.csv` for plant studies. Each row is a question about one NASA OSDR record and an outside source to compare it with. Each question is answered independently, and the run is not told what the answer is. Some questions concern records with no error; a question that finds nothing is a correct and useful result. The existence of a question is no evidence that something is wrong, or that nothing is.

### What a run does for each question

1. It establishes the facts from NASA's record: the local files of the study (current-generation tables, names containing GLbulkRNAseq or GLmicroarray, and the ISA metadata) and the catalogue of studies. It confirms against the live service where it matters (protocol, section 3), and notes the date and the file's `date_updated`.
2. It establishes the facts from the outside source the question names: the archive record (GEO, ENA, BioSample, ArrayExpress, BioStudies), the paper and its supplement, a sister study, or the raw data where it decides the matter.
3. It answers the question as asked, row by row or group by group, and says what was examined (which rows, how many).
4. It gives one verdict:
   - NO DISCREPANCY: the stated fields were examined and the two sources agree (or any difference is a documented convention); it says what was checked.
   - DISCREPANCY: the rows, which side is wrong (NASA's record, NASA's processing, the original deposit, the laboratory, or nobody), the corrected values, and the tier by the standard in the protocol and the fault classes given there.
   - CANNOT DETERMINE: what is missing and who could supply it.
5. It states its confidence (high, medium, low) and what would raise it.
6. It states its test and threshold before running them, and says so if it changes them after seeing a result. Where a question asks about tissue content or sex markers, it validates its marker set on samples where the answer is known and states the error rate.

### What a run may read

- NASA's files, the catalogue of studies and the live NASA services.
- Public archives and papers (GEO, ENA, BioSample, ArrayExpress, PubMed Central, publisher sites).
- The protocol.
- Its own batch file.

### What a run may not read

- Any other batch file, the key, or any file that records earlier findings on these studies, including earlier check scripts.
- A run does not try to work out what the first check found. If it meets text about earlier findings by accident, it stops reading it, notes the path in its answer under `note`, and proceeds from primary data.

### Output

`answers_<batch>.csv`, one row per question of the batch, with the columns

`brief_id, verdict, rows, which_side_wrong, corrected_values, tier, confidence, evidence, note`

- `brief_id`: as in the batch file.
- `verdict`: NO DISCREPANCY, DISCREPANCY or CANNOT DETERMINE.
- `rows`: the rows or samples concerned, with "n of N" (empty for NO DISCREPANCY, or what was examined).
- `which_side_wrong`: NASA metadata, NASA processing, original deposit, laboratory, nobody, or unknown.
- `corrected_values`: the value or values NASA or the depositor would need to change to, with the source.
- `tier`: 1, 2 or 3 by the standard of the protocol (empty unless DISCREPANCY).
- `confidence`: high, medium or low.
- `evidence`: paths of the files and scripts, and URLs, that support the verdict.
- `note`: anything else, including what could not be done and the strongest argument against the verdict.

The writing is plain, with numbers and denominators and no adjectives of praise or alarm.

The column `what_to_report` of every question holds the same request: "For each row, sample or field you examine: the value in NASA's record, the value in the outside source, whether they agree, and the number of rows examined and the number that disagree. If any disagree, say which side is wrong and why, and give the value you think is right. If you find nothing wrong, say so and what you checked."

## 2. How the questions were made

- **Findings (128).** The findings that had so far been checked once (`key/all_single_check.csv`, built by `key/build_stage1.py`) each received a question. The text of each question, and a note of the kind of fault it concerns, were written in `key/qdata.py`; the note was not shown to the answering runs. Where NASA's catalogue links a paper to the study, the question adds a sentence giving the paper's PubMed number and DOI. Every question ends with "List any that do not agree, say which side is right and why." One finding (A01) was left out because it had already been second-checked in the third batch (T01).
- **Decoys (25).** Questions about records with no error known. They were drawn with a fixed random seed (20261219): 12 from studies that carry findings of other questions and 13 from studies that none of the first rounds of work had examined. A study qualified if the catalogue lists a paper for it, it has 6 to 100 samples, its organism is plant, animal or human, and its files are in the local copy. For each decoy study one field was chosen at random from a list for its kind of organism (animals: sex, strain, tissue, group sizes, age; humans: tissue, group sizes, experimental factor; plants: genotype, tissue, group sizes, growth duration), and the question was written from a fixed template: "In <study> (<title>), compare <the field in NASA's sample table> with <the same field in the paper and in the GEO sample titles or characteristics>." For three decoy studies (OSD-524 and OSD-287: strain; OSD-178: group sizes) the field was set by hand.
- **Numbering and batches.** The 153 questions were shuffled with the same seed and numbered B001 to B153. The key (`key/key.csv`) records for each number its source finding or decoy, the batch of the source, whether it is a decoy, the first verdict, the tier, the corrected value and the kind of fault. The non-plant and the plant questions were each split, by round robin over the list sorted by decoy, tier group and number, into four non-plant batches (NP1 to NP4) and two plant batches (P1, P2). The scripts are `key/build_decoys.py` (decoys), `key/build_stage1.py` and `key/build_stage2.py` (findings, numbering, key, batches); they need working files that are not in this repository and are included to show how the questions were made.

## 3. How the answers were scored

- The key was joined to the six answer files.
- Each answer to a finding was assigned a class by reading the run's rows and corrected values against the key and the claim sheets: AGREES, AGREES IN PART, RUN FOUND NOTHING, RUN FOUND SOMETHING ELSE, CANNOT DETERMINE by run. Each decoy answer was classed as NO DISCREPANCY (correct) or REPORTED DISCREPANCY.
- Where the first check and the answering run disagreed, the conflict was resolved from primary data on 20 December 2026 (NASA's dashboard API, the GEO record of GSM526647, the sample tables of OSD-51, OSD-26, OSD-178, OSD-510 and OSD-478, and the papers of OSD-881 and OSD-192).
- Each finding received one final status: CONFIRMED TWICE, CONFIRMED IN PART, WITHDRAWN or UNDETERMINED. The scoring tier could differ from the first check's.
- Rates are given with Wilson 95% intervals; the confirmation rate is computed over the findings whose first verdict was CONFIRMED or CONFIRMED IN PART.
- No scoring rule was changed after results were seen. The scoring used no thresholds of its own beyond those stated in the answers.
- **Limit.** For about 90 questions, the judgement that the answering run agreed rests on the rows and corrected values it stated, compared with the key; it was not re-derived from the data.
- The scoring script is `scoring/checks/score.py`. `stated-before-running.md` in `scoring/` and in the answer folders `non-plant-1`, `non-plant-4` and `plant` holds the passages written before the work (tests, thresholds, marker sets, tier scale) and the one change made after seeing results.

## What is not included

Working notes and logs; the instructions as given (their content is described on this page and in [../PROTOCOL.md](../PROTOCOL.md)); copies of NASA's or the archives' records; files larger than 500 KB; and scripts that need analysis code that is not in this repository (their saved outputs are included).
