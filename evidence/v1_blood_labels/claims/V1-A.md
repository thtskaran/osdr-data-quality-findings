# V1-A  OSD-152: recorded donor sex contradicts the arrays' own sex-specific gene expression

## Claim as given
In OSD-152, for most of the 50 arrays, the donor sex recorded for the sample contradicts the sample's own sex-specific gene expression (female-specific and Y-chromosome genes).

## What I would see if it were false
Every array labelled male would have high Y-linked transcripts (RPS4Y1, DDX3Y, ZFY, EIF1AY, CYorf15A/TXLNGY) and XIST near background; every array labelled female the reverse; the five arrays of one donor would agree with each other. Mismatches, if any, would be isolated single arrays (swap) not 40 of 50.

## What NASA's record says today
- Local copy downloaded 17 Dec 2026; live service re-checked 18 Dec 2026 (11:16 UTC `osdr.nasa.gov/osdr/data/osd/meta/152`; 12:49 UTC visualization API `.../dataset/OSD-152/assay/.../sample/GSM225984_Cyanine-3%20sample/`).
- Live `OSD-152_metadata_OSD-152-ISA.zip` (file date_updated 2024-11-12 08:05 UTC) and live `GLDS-152_array_SampleTable_GLmicroarray.csv`: byte-identical to the local copy (`cmp`), `s_OSD-152.txt` identical. Live meta JSON sex values identical for all 50 samples (script 05). Visualization API returns `sex = Male, age 39, 0 gray, 6 hour, study subject 1` for GSM225984.
- ISA column `Characteristics[Sex]` (s_OSD-152.txt): blocks of five arrays: GSM225984-88 Male(39), -89..93 Female(20), -94..98 Male(53), -99..226003 Female(35), 226004-08 Female(36), 226009-13 Male(38), 226014-18 Male(47), 226019-23 Male(30), 226024-28 Female(46), 226029-33 Female(23). NASA also adds `Characteristics[Study Subject]` 1..10 in the same blocks.

## What the original deposit and paper say
- GEO GSE8917 sample records (text, `!Sample_characteristics_ch1 = Gender: male`), identical labels for all 50 (checks/geo_sample_records_GSE8917.csv); sample last update 8 Feb 2013, submission 30 Aug 2007. ArrayExpress E-GEOD-8917 SDRF description field carries the same "Gender: ...; Age: ..." (external/verification/v1_blood_labels/ae/E-GEOD-8917.sdrf.txt).
- Paper (Paul & Amundson 2008, IJROBP, PMC2478639, read in full): "5 male and 5 female donors ... incubated for 6 (2 male and 3 female donors) or 24 (3 male and 2 female donors) hours". The deposit's labels reproduce exactly that count (6 h: M39, F20, M53, F35, F36; 24 h: M38, M47, M30, F46, F23).

## Method (including controls and error rate)
1. Raw Agilent Feature Extraction files `GSM2259xx/GSM2260xx.txt.gz` from GEO (50 of 50 downloaded, gzip-tested); `gProcessedSignal`, log2(max(x,16)), quantile-normalised (checks/06_parse_raw_fe.py, 09_raw152_core.py).
2. Markers fixed before looking at OSD-152, from OSD-155 (labelled sex, 95 arrays; script 07): the Y-linked probes with AUC = 1.0 (RPS4Y1 A_23_P259314, DDX3Y A_24_P130936, ZFY A_24_P942743, CYorf15A/TXLNGY A_23_P364792, EIF1AY A_23_P148629 and A_24_P237511, RPS4Y2 A_23_P324384) and XIST A_24_P500584 (AUC 0.0 for male).
3. Probe annotation checked by me, not taken from NASA: gene name and RefSeq of each probe come from the array file itself (e.g. A_24_P500584 = XIST NR_001564; A_23_P259314 = RPS4Y1 NM_001008); chromosomes of the seven genes looked up in Ensembl (all Y; XIST X) - checks/24_ensembl_chromosome_of_sex_markers.tsv.
4. Call: Y-score (mean log2 of the 7 Y probes) and XIST each split at the largest gap; array is called male/female only if both agree.
5. Controls: OSD-155 NASA table 95/95 correct (script 14/16; Y gap 2.22, XIST gap 5.6); OSD-155 GEO deposit values 95/95 correct (script 22); OSD-157 48 h raw arrays 25/25 correct (script 13). Error rate of the sex call on labelled controls: 0 of 120.

## Result
- Both indicators agree on every one of 50 arrays (0 ambiguous). Gaps: Y-score highest female-called 5.42 vs lowest male-called 7.35 (log2); XIST lowest female-called 9.91 vs highest male-called 6.29. RPS4Y1 ≤ 5.03 in females, ≥ 10.96 in males. Per array: checks/09_raw152_per_array.csv (RPS4Y1, XIST, Y-score, call, barcode, scan date) and proposed_relabelling.csv.
- **40 of 50 arrays contradict the recorded sex.** Contradicting: GSM225984-GSM226003 (20), GSM226004-05, GSM226009-GSM226018 (10), GSM226026-GSM226033 (8). The only agreeing arrays are GSM226006-08, GSM226019-23, GSM226024-25 (10), which agree by position, not by design (see V1-E).
- The 50 arrays fall into ten groups of five that are each sex-homogeneous and coincide exactly with five-array hybridisation sets recoverable from barcode and scan date (checks/11, ARI 1.0). Gene sex of the five sets P1-P4,P9: F M F M M; of P5-P8,P10: F F F M M (summary.md section 3); 25 arrays female, 25 male = 5 + 5 donors as in the paper.
- OSD-157: the same 50 arrays carry the same sex labels (script 25: sex/age/dose/time labels equal for 50/50) so 40 of 50 of its 6 h/24 h arrays contradict too; its 25 48 h arrays do not (0/25).

## Innocent explanations considered
- Biological exception (XIST-expressing males, Y-loss in females): impossible at this scale; gaps are 2 to 4 log2 units and 5 arrays per donor agree.
- Probe annotation error / NASA mapping error: annotation taken from the array file and Ensembl; the same probes classify OSD-155 95/95 and the OSD-157 48 h set 25/25; the raw files and NASA's normalised table agree (script 01 vs 09).
- Normalisation artefact: values read from raw files before any NASA processing.
- Sample contamination at dissection: blood, not tissue; contamination would not flip five arrays of a set in the same way.
- Intentional convention (e.g. sex of recipient vs donor): none documented; ISA says "Sex" of study subject.

## Verdict
CONFIRMED (40 of 50 arrays; also inherited by the 50 six/24 h arrays of OSD-157).

## Who appears to be wrong
Not NASA's processing: NASA copied the labels faithfully. The error is in the depositing laboratory's sample records as deposited in GEO GSE8917 (and repeated in the paper's text counts and in ArrayExpress), and NASA added a `Study Subject` number that inherits the same blocks.

## Correction to request
File `s_OSD-152.txt`, field `Characteristics[Sex]` (and `Characteristics[age]`, `Characteristics[Study Subject]`) of the 40 arrays above; current value: the label; value that the arrays' own data support: the sex in `proposed_relabelling.csv` column `proposed_sex` (certain from expression). The donor identity (which age, which study subject) cannot be fixed from public data; the depositing lab (Columbia Center for Radiological Research, corresponding author of GSE8917) holds the barcode-to-sample sheet. Meanwhile NASA could add a curation note to OSD-152/OSD-157 stating that array expression of XIST/Y genes contradicts the recorded sex for 40 arrays. Same for `Factor Value[Sex]` in s_OSD-157.txt (GSM1080589-GSM1080613, GSM1080624-GSM1080648).

## Five-minute check
1. Open `GLDS-152_array_normalized_expression_GLmicroarray.csv` in a spreadsheet; filter SYMBOL = `XIST` (probe A_24_P500584) and SYMBOL = `RPS4Y1`.
2. Look at columns GSM225984...: XIST is about 10-13 (female) and RPS4Y1 about 3.5-5 in GSM225984-88, the reverse in GSM225989-93.
3. Open `s_OSD-152.txt`, column "Characteristics[Sex]": GSM225984-88 are "Male", GSM225989-93 are "Female". They are the opposite of the expression.

## Confidence
High. Nothing further needed for the sex of the arrays; what would raise confidence on donor identity is the lab's barcode-to-sample sheet.

## Scripts and outputs
checks/01_nasa_table_explore.py/.out, 02_parse_geo_soft.py, 06_parse_raw_fe.py, 07_osd155_markers_nasa_table.py/.out, 08_raw152_barcodes_scandates.tsv, 09_raw152_core.py/.out, 09_raw152_per_array.csv, 13_osd157_48h.py/.out, 14_osd155_control.py/.out, 22_osd155_deposit_matrix_control.py/.out, 24_ensembl_chromosome_of_sex_markers.tsv.
