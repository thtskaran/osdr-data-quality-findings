# Verification kit: repeat findings from live sources

This kit holds 62 stand-alone Python scripts of 170 to 268 lines each: 59 for findings of the second report on errors in NASA's Open Science Data Repository (OSDR), 2 for items not counted among those findings (OSD-245, a quality observation; OSD-565, a lesser item) and 1 for finding A1 of the first report (OSD-217). Each script downloads what it needs fresh from NASA's live service (https://osdr.nasa.gov) and from the independent archive that holds the original record (GEO sample records, ENA read-run tables, EBI BioSamples, BioStudies/ArrayExpress, NCBI Taxonomy), prints in plain words what NASA's record says and what the archive says, lists the rows that differ and counts them, and ends with one line. Where the report states a count for the finding, the script prints the live count next to it and says whether they agree. The scripts only read and print; they write no files. The numbers a script expects are the ones the report states; the script fetches the record, recounts, and prints both.

## Requirements

- Python (standard library only); the scripts were run with Python 3.14.6. No installation, no local copies of data and no arguments are needed.
- Internet access to NASA's service (osdr.nasa.gov) and to GEO and NCBI (ncbi.nlm.nih.gov, eutils.ncbi.nlm.nih.gov), ENA (www.ebi.ac.uk/ena), EBI BioSamples (www.ebi.ac.uk/biosamples) and BioStudies (www.ebi.ac.uk/biostudies); each script uses only the services it needs.

## How to run

From the folder that holds the scripts:

    python3 OSD-3_arrays_attached_to_wrong_sample.py    # one script, prints its report
    python3 run_all.py                                   # all scripts, one after another, with a summary table
    python3 run_all.py 14 178                            # only the scripts for study OSD-14 and study OSD-178

`run_all.py` selects by exact study number (14 selects the OSD-14 script and not the OSD-147 script; 240 selects the script for OSD-240 and OSD-241). It writes each output to `outputs_rerun/<script>.txt` and a summary to `outputs_rerun/_summary.csv`, and prints a summary table at the end. It never writes to `outputs/`, which holds the saved outputs described below. The scripts send the client name `research-client/1.0`, wait at least 0.4 s between requests and stop with a clear message if a request fails. They download only metadata and tables; no script downloads raw sequence reads or images. A script exits with code 0 after `FINDING REPRODUCED` and 1 after `FINDING NOT REPRODUCED`; `run_all.py` exits with 0 if every selected script reproduced and 1 otherwise. If a request fails (`REQUEST FAILED`, the script exits with a non-zero code and no last line), the service may be down or slow: run the script again later. Behind a proxy, set the standard environment variables `https_proxy` and `http_proxy`; Python's urllib uses them.

## How long it takes

The run times of the saved outputs (`kit_runs.json` in the repository that contains this folder, field `run_seconds`) are: median 12.5 s, longest 61 s (OSD-244_baseline_euthanasia_date_is_the_ground_date.py); the 62 run times add up to 1061 s, about 18 minutes. They were measured on 20 December 2026 (UTC) with two scripts running at the same time. A full run of `run_all.py`, one script at a time, takes about that total on a similar connection; an independent run from a fresh clone on 20 December 2026, on a slower connection shared with other downloads, took 3165 s, about 53 minutes. The scripts that read a count table download more than the others: about 4 MB (OSD-426), 5 MB (OSD-217), 11 MB (OSD-247), 12 MB (OSD-245) and 25 MB (OSD-379). The script `OSD-455_two_processed_columns_copy_a_neighbour.py` reads a table of 204 MB as a stream and stops after a time budget of 150 seconds, saying how many rows it read; each of the other scripts downloads about 5 MB or less.

## What the last line means

The last line of every script is one of two:

- `FINDING REPRODUCED`: the record still shows the discrepancy the report describes, with the same counts: every count the script compares with the report agrees with it. It does not say which side of the discrepancy is wrong; for several findings the report leaves that open, and the script then prints only what differs.
- `FINDING NOT REPRODUCED (record may have been corrected)`: the live record no longer shows the discrepancy, or a count differs from the one in the report (the script prints both). It does not by itself say the finding was wrong; NASA or the archive may have changed a record since.

A script that cannot reach a service stops with `REQUEST FAILED` and prints no last line of either kind. A script prints `FINDING REPRODUCED` when the live record gives the numbers the report states, which are written into the script; the line therefore shows that the record is unchanged since the report was written, not that the report is right.

## What each script prints

1. what NASA's record says for the rows concerned (a table of the rows);
2. what the independent source says for the same rows;
3. the rows that differ and the counts, next to the counts the report states;
4. the test applied and the last line.

Some findings rest on reading sequences, on recomputing NASA's contrasts or on a paper: OSD-426, OSD-38, OSD-476, OSD-510, OSD-565 (the lesser item not counted among the findings) and OSD-794. For these the script reproduces only the part that metadata and tables can show; its header says what remains.

## Saved outputs

The folder `outputs/` holds one saved output per script and a summary file, `_summary.csv`, from a run of the scripts on 20 December 2026 (UTC): 62 of 62 ended with `FINDING REPRODUCED`. `kit_runs.json` records for each script its study, working id, the time printed at the start of the run, the last line and the run time; the table below gives the date of each saved output.

## The scripts, by study number

One row per script. The working id is the identifier the finding keeps in the second report and in this repository. The date is the UTC date of the saved output.

| study | what the script checks | working id | date of the saved output |
|---|---|---|---|
| OSD-3 | All 18 arrays of OSD-3 are listed under the sample at the mirror position | T01 | 2026-12-20 |
| OSD-14 | Gravity labels of five of eight arrays in OSD-14 contradict NASA's own protocol text and OSD-15 | LA02 | 2026-12-20 |
| OSD-29 | Three of eight arrays of OSD-29 are rotated among three sample names | A03 | 2026-12-20 |
| OSD-36 | Array files of two samples of OSD-36, Rep1_C1 and Rep2_F1, are exchanged in NASA's assay table and run sheet | A10 | 2026-12-20 |
| OSD-38 | Ground-control group of six includes three samples of a separate RNAlater preservation test | TP01 | 2026-12-20 |
| OSD-54 | 12 reference-RNA channel rows of OSD-54 are labelled Space Flight or Ground Control and given a radiation dose | LA08 | 2026-12-20 |
| OSD-61 | All six skin arrays of OSD-61 are linked to another sample's CEL file | A02 | 2026-12-20 |
| OSD-86 | Sequencing runs of two of four OSD-86 samples, controlMe and microgHm, are exchanged | LB01 | 2026-12-20 |
| OSD-120 | 1 of 89 image rows links a ground-control plate photograph to a flight sample | LP07 | 2026-12-20 |
| OSD-128 | OSD-128: the Time values of two samples, GSM502123 and GSM502332, are exchanged | LA04 | 2026-12-20 |
| OSD-147 | Wild-type rows: canister-position wrong on 6 of 10, source text on 8, tissue text on 10 | TP11 | 2026-12-20 |
| OSD-178 | OSD-178: bystander array GSM526647 is recorded as directly irradiated, giving groups of 5 and 3 | LB05 | 2026-12-20 |
| OSD-183 | Absorbed dose in OSD-183 follows the micronucleus class: 20 of 50 rows contradict their treatment | LA46 | 2026-12-20 |
| OSD-192 | OSD-192: 8 of 12 samples have group labels that conflict with the archive | LB27 | 2026-12-20 |
| OSD-205 | 6 of 16 rows cite other samples' GEO accessions: five ARG1-knockout arrays and one deleted record | TP10 | 2026-12-20 |
| OSD-210 | Genotype text of 2 of 5 mutants gives balloon M0 plants; they are particle-beam M1 plants | LP16 | 2026-12-20 |
| OSD-217 | Root and leaf labels of six libraries of OSD-217 are crossed in NASA's count table | TP09 | 2026-12-20 |
| OSD-240, OSD-241 | One animal tag is '645' in OSD-240 and '646' in OSD-241 for the same mouse | N25 | 2026-12-20 |
| OSD-244 | Nine ISS-T baseline rows of OSD-244 carry the ground-control euthanasia date 16-Jan-2018, not 09-Dec-2017 | N28 | 2026-12-20 |
| OSD-245 | Share of counted reads in eight skeletal-muscle genes for liver sample B8 of OSD-245 | T10 | 2026-12-20 |
| OSD-246 | Two OSD-246 animals carry the carcass weights of animals absent from the study | N30 | 2026-12-20 |
| OSD-247 | Three of 54 colon samples in OSD-247 contain 2.8% to 11.9% pancreatic enzyme transcripts | T12 | 2026-12-20 |
| OSD-254 | 28 of 80 dissection dates in OSD-254 carry year 2020 or 2021 instead of 2019 | N35 | 2026-12-20 |
| OSD-255 | All 16 GEO sample accessions of OSD-255 are 100,000 too high and point to another study | LA05 | 2026-12-20 |
| OSD-270, OSD-352 | Three ground animals in OSD-270 and OSD-352 carry baseline animals' carcass weights | N16 | 2026-12-20 |
| OSD-270 | 'Source Name' and 'Has Tech Reps' values are exchanged in all 5 OSD-270 run-sheet rows | N21 | 2026-12-20 |
| OSD-272 | 'Factor Value[Order of Preservation]' differs from NASA's run sheet in 15 of 58 OSD-272 samples | A15 | 2026-12-20 |
| OSD-276 | OSD-276: locations of samples SP7 and SP8 are exchanged against the archive | LA03 | 2026-12-20 |
| OSD-279 | Three Kourou clean-room swabs and one Kourou blank of OSD-279 are labelled 'Space Flight' | LB11 | 2026-12-20 |
| OSD-280 | Three OSD-280 samples collected 14 days before return are labelled 'pre-flight' instead of 'during flight' | LB02 | 2026-12-20 |
| OSD-289 | OSD-289: tag MHU2_F10 is on two rows; six MHU-2 flight gravity labels contradict deposit titles | N04 | 2026-12-20 |
| OSD-295 | Strain 'C57BL/6NCrl' in NASA's strain field of OSD-295, 'C57BL/6J' in NASA's protocol text and in GEO | LB26 | 2026-12-20 |
| OSD-301 | Treatment values 'Dry' and 'CAAT' exchanged on all 18 of 18 seed samples | LP01 | 2026-12-20 |
| OSD-302 | Three OSD-302 isolates have collection date 15-Mar-2015; the BioSample says 2015-03-04, sibling studies 2015-05-15 | LB25 | 2026-12-20 |
| OSD-303 | OSD-303 row SRR11948415 is named 'Thermus amyloliquefaciens'; the archive gives Bacillus amyloliquefaciens | LA07 | 2026-12-20 |
| OSD-340 | 41 of 52 exome runs of OSD-340 are attached to another animal of the same group | LA01 | 2026-12-20 |
| OSD-350 | 27 of 30 OSD-350 sample names carry another isolate's BioSample, run and assembly | LB07 | 2026-12-20 |
| OSD-354 | Subject A584 of OSD-354 is in two age groups, '18-39' and '40-60' | LA35 | 2026-12-20 |
| OSD-379 | At least eight of 141 OSD-379 liver samples contain skeletal-muscle transcripts; six exceed 1% of counted reads | V1 | 2026-12-20 |
| OSD-391 | 46 of 63 OSD-391 isolates carry a run that ENA gives to another isolate | A09 | 2026-12-20 |
| OSD-426 | OSD-426 library EU190: 0.89% uniquely mapped reads, human repeats, in a processed group of three | T11 | 2026-12-20 |
| OSD-455 | Two OSD-455 samples carry a neighbour's array file; their processed columns are exact copies | A04 | 2026-12-20 |
| OSD-455 | OSD-455: two of ten day-7 controls are labelled gamma radiation while the other eight are sham-irradiated | LB22 | 2026-12-20 |
| OSD-476 | Harvest age 21 days on 16 of 20 plants; NASA's own protocol text says day 20 | LP24 | 2026-12-20 |
| OSD-476 | JSC-1A control group of 8 includes 4 plants the depositor marked as not used | TP02 | 2026-12-20 |
| OSD-510 | All 24 mock samples lack their collection time, so contrasts pool mocks from six time points | TP03 | 2026-12-20 |
| OSD-511 | Dissection date of three flight animals in OSD-511 is 18-Jan-2019, against 16-Jan-2019 elsewhere | N38 | 2026-12-20 |
| OSD-531 | Four of eight rows, the Cy3 channel of every two-colour array, carry the wrong stem flank | LP02 | 2026-12-20 |
| OSD-532 | OSD-532: flown microgravity mouse MHU1_MG6 is labelled '1G on Earth' in Altered Gravity | N01 | 2026-12-20 |
| OSD-561, OSD-562 | OSD-561 and OSD-562: 8 rows record euthanasia location opposite to NASA's own protocol text | N53 | 2026-12-20 |
| OSD-565 | Root group 'Treatment 1' of OSD-565 pools 3 time-course roots with 12 roots of a separate tube set | LP17 | 2026-12-20 |
| OSD-572 | Metatranscriptome row of C001_Swab_R+45_OAC repeats the raw files of C004_Swab_R+45_OAC | A13 | 2026-12-20 |
| OSD-625 | Genotype level 'Col-0' instead of 'Wild Type' on 1 of 16 samples, a wild-type control | LP15 | 2026-12-20 |
| OSD-683 | Normal-gravity control NG2 of OSD-683 is attached to the raw file of microgravity sample LSMMG-2 | A14 | 2026-12-20 |
| OSD-702 | OSD-702: 8 of 38 flight/ground labels contradict the depositor's vial and data sheets | N12 | 2026-12-20 |
| OSD-720 | 8 of 60 OSD-720 samples are linked to another animal's sequencing run | A05 | 2026-12-20 |
| OSD-794 | One collection date, 06-Feb-2017, for all 96 samples of OSD-794; the paper gives 11 dates | LB13 | 2026-12-20 |
| OSD-825 | 11 of 40 OSD-825 samples are linked to another animal's sequencing run | A06 | 2026-12-20 |
| OSD-871 | 13 of 23 OSD-871 organoid samples are linked to another sample's sequencing run | A07 | 2026-12-20 |
| OSD-916 | Vivarium control GSM8897234 of OSD-916 is recorded as euthanised on the ISS | LB12 | 2026-12-20 |
| OSD-936 | OSD-936: sample s-microg_1h_laminin is recorded 'Non-coated' although its name and GEO record say laminin | LB10 | 2026-12-20 |
| OSD-1005 | Two in-flight simulated-Earth-gravity samples of OSD-1005 are named random positioning machine samples | LA45 | 2026-12-20 |

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool.

## Notes for this repository

- The scripts are those of our project; this folder was copied into the repository on 20 December 2026.
- 62 scripts: 59 for findings of the second report, 2 for items not counted among the findings (a quality observation, OSD-245, and a lesser item, OSD-565) and 1 for finding A1 of the first report. The script of first report A1 is `OSD-217_root_and_leaf_labels_crossed.py`.
- [`kit_runs.json`](kit_runs.json) records, for each script, the UTC time of the run printed in its saved output, the run time, the last line and the kind of item it concerns.
- The table above names each script by study and working id. The public id (R2-001 to R2-101, second report) of the finding a script belongs to is in the column `kit_script` of [../further-findings/findings.csv](../further-findings/findings.csv) and on the finding's line in [../further-findings/FINDINGS.md](../further-findings/FINDINGS.md); a lesser item, a quality observation and first report A1 have none. Scripts keep their names.
- Two scripts were renamed on 20 December 2026, because their names said more than the entries' judgement: `OSD-14_vessel_gravity_labels_reversed.py` is now `OSD-14_gravity_labels_contradict_OSD-15.py` and `OSD-289_MHU2_flight_gravity_labels_exchanged.py` is now `OSD-289_labels_contradict_depositors_titles.py`. Their saved outputs were produced under the old names and carry the old names inside the output; the content of the scripts and of the outputs is unchanged.
- Run time: `OSD-455_two_processed_columns_copy_a_neighbour.py` reads a 204 MB table. It stops reading after a time budget of 150 seconds and reports how many rows it read; on a slower connection it may read only part of the table (the saved output read all 44,397 rows), and it says so. To raise the budget, change the number 150 in the call of `streamed_csv_columns` and in the line that prints 'time budget 150 s' in that script.

### What the saved outputs show

The saved output of each of the 62 scripts carries the UTC time of its run, printed by the script itself: all 62 ran between 01:55 and 02:05 UTC on 20 December 2026, and all 62 end with the line FINDING REPRODUCED.  Separately, 6 scripts were run from the published folder itself on 20 December 2026 (UTC): OSD-128, OSD-210, OSD-301, OSD-532, OSD-625, OSD-683; all 6 ended with FINDING REPRODUCED.
