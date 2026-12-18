# X1-A: OSD-719 (mouse blood): 5 of 12 samples have the recorded sex reversed (15, 16, 17, 19, 20)

## Claim as given
OSD-719 (blood): 5 of 12 samples have the recorded sex reversed (the samples numbered 15, 16, 17, 19 and 20).

## What I would see if it were false
Xist high and Y genes absent in the six recorded females; Y genes present and Xist absent in the six recorded males, in NASA's counts and in the raw reads.

## What NASA's record says today
- Live 2026-12-18 14:31 UTC (`checks/live_check.out`): ISA zip date_updated 2026-12-02, counts 2025-11-05; `Factor Value[Sex]` identical to my local copy. Recorded: Female 10, 11, 12 (50 cGy "mixed radiation field"), 18, 19, 20 (sham); Male 15, 16, 17 (mixed), 22, 23, 24 (sham). 3 per sex and dose, as the paper's "n = 3 per group" (Burke et al. 2024, doi 10.1038/s41598-023-33629-7).
- No GEO series; the raw fastq files are the deposit (assay file `a_OSD-719_...txt` and runsheet: sample 10 = D32_S9, 11 = D36_S10, 12 = D48_S6, 15 = D42_S2, 16 = D56_S3, 17 = D60_S4, 18 = D29_S11, 19 = D33_S7, 20 = D45_S8, 22 = D57_S12, 23 = D65_S5, 24 = D73_S1).

## What the original deposit and paper say
The paper gives no per-sample sexes; its design (0 and 50 cGy x two sexes, n = 3) matches the labels. There is no other repository copy.

## Method
1. NASA processed tables (RSEM/STAR/normalised/VST all agree): Xist and Y genes (`checks/rnaseq_sex.py`, `proc_719.tsv`).
2. Raw reads of the fastq file listed for each sample (first about 220,000 reads of R1 from OSDR; blacklisted exact 31-mers of Xist and of Y-gene coding sequences; `checks/scan_remote.sh`, `kmer_scan.py`, `rescan_all.tsv`).
3. File-to-column identity test: estimated read count of each whole raw file from its compressed size and bytes per read measured at 4 positions in the file (first 10 MB and 3 MB at 25, 50, 75 percent; `checks/osd719_midchunks.py`, `osd719_estimate_reads.py`, `.out`) compared with NASA's "Total reads processed" in each column's trimming report (`GLDS-641_rna_seq_<n>_R1_GLbulkRNAseq_trimming_report.txt`), and with other NASA QC values.
Controls: sex calling on all NASA RNA-seq (see X1-C): 10 of 3,349 opposite calls. Within OSD-719 10, 11, 12, 18, 22, 23, 24 are unambiguous.

## Result
(a) NASA's processed columns (CPM; `proc_719.tsv`):
| col | recorded | Xist | Y genes | by genes |
|---|---|---|---|---|
| 10, 11, 12 | F | 672, 1108, 2476 | 0 | F |
| 15 | **M** | 1765 | 0 | **F** |
| 16 | **M** | 1540 | 0 | **F** |
| 17 | **M** | 110 | 0 | F (weak Xist) |
| 18 | F | 1448 | 0 | F |
| 19 | **F** | 0.2 | 120 | **M** |
| 20 | **F** | 0.2 | 95 | **M** |
| 22, 23, 24 | M | 0 to 0.1 | 34, 87, 87 | M |
So the five columns named in the claim do contradict the recorded sex in NASA's tables (5 of 12), and the data then have 7 female-like and 5 male-like columns, 6 female-like in the 50 cGy group (design needs 3 + 3).

(b) Raw reads of the file listed for each sample (per about 220k reads; Xist / Y reads): 10: 154/0; 11: 237/0; 12: 311/0; **15: 237/0 (female)**; **16: 0/3 (male-like)**; **17: 0/11 (male-like)**; 18: 248/0; 19: 19/0 (weak Xist, no Y); **20: 257/0 (female)**; 22: 0/6; 23: 0/17; 24: 0/11. So for samples 16, 17 and 20 the raw file listed for the sample has the RECORDED sex, the opposite of NASA's processed column of the same name; sample 19's file has no Y (not male) and sample 15's file is female like its processed column.

(c) Raw file vs processed column identity. Estimated reads of each raw file versus NASA's total reads of the column of the same name differ by up to +57 percent / -29 percent (mean absolute error 16.4 percent) for the identity mapping; the best one-to-one assignment gives a mean absolute error of **0.3 percent, all twelve within 0.6 percent**:
file listed for sample -> processed column: 10 -> 10, 11 -> 11, 12 -> 12, 15 -> 15 (identity); **16 -> 22, 17 -> 23, 18 -> 16, 19 -> 17, 20 -> 18, 22 -> 24, 23 -> 19, 24 -> 20** (`checks/osd719_estimate_reads.out`; example: D56_S3 about 37.56 million reads vs column 22 = 37,513,029; D33_S7 about 40.44 million vs column 17 = 40,409,724). Under this mapping the sex of each column equals the sex of the raw file it came from in all 8 non-identity cases (processed columns 22, 23, 24, 19, 20 male; 16, 18 female; 17 weak/no Y), and the recorded sex of the sample whose file it is agrees: sample 16 -> male column 22 (M, ok), 17 -> male 23 (M, ok), 18 -> female 16 (F, ok), 19 -> weak-Xist/no-Y 17 (F, plausible), 20 -> female 18 (F, ok), 22 -> male 24 (M, ok), 23 -> male 19 (M, ok), 24 -> male 20 (M, ok). Only sample 15 remains contradictory (recorded Male; female in raw reads and in its processed column).
Other NASA tables are not consistent with this mapping: the `rrna_contamination` of the QC table matches the raw file named for the sample (e.g. sample 19: file rRNA 80.2 percent vs 82.2 in the QC row of 19; `checks/osd719_rrna.out`), while read counts follow the permuted mapping. So NASA's own QC table mixes two associations.

## Innocent explanations considered
- Genuinely reversed labels by the laboratory: would explain only (b) if raw files agreed with the processed columns; they do not (3 of 5 raw files agree with the label). Only sample 15 fits this.
- Tissue not expressing markers / platform: blood expresses both; the 7 unambiguous samples behave.
- Mixture / pooled: no sample has both Xist and Y.
- Sample swap inside the study: a simple exchange of labels between named samples does not restore consistency in NASA's processed tables (they would need 15, 16, 17 -> F and 19, 20 -> M, i.e. three females in the "male 50 cGy" group and only one female in the sham group; no pair-wise exchange gives 3/3/3/3). What does restore it is the re-association of eight processed columns to sample names given in (c): the cause is a mismatch between sample names and processed data, not sex labels.
- Sample 19: Xist 6 to 13 percent of the female level and no Y in both raw and processed: female or an X0-like animal; not male.
- Possible alternative: NASA's raw file NAMES are swapped after processing and the labels are wrong. This would require that the raw files named per the ISA happen to agree with the labels for 11 of 12 samples by chance; much less probable.

## Verdict
**CONFIRMED IN PART.** (1) True as stated for NASA's processed tables: columns 15, 16, 17 (recorded Male) are female-like and 19, 20 (recorded Female) male-like. (2) The conclusion "recorded sex reversed" is NOT supported for 16, 17, 19, 20: raw reads of the files listed for these samples agree with the recorded sex, and the processed columns of eight samples (16, 17, 18, 19, 20, 22, 23, 24) hold the data of other samples' files (read-count match 0.3 percent). (3) Sample 15 is a genuine contradiction (recorded Male, female by raw reads and processed counts).

## Who appears to be wrong
NASA's processing/metadata chain (sample-name to fastq association used when producing the processed tables, trimming/QC reports and DE results, versus the runsheet and ISA published) for eight columns; the laboratory/record for sample 15 (recorded Male but female). The depositing laboratory's labels for 16, 17, 18, 19, 20, 22, 23, 24 appear right.

## Correction to request
1. NASA (high priority): re-check the sample-to-fastq mapping used for `GLDS-641` processing; as evidence use the table in (c). If confirmed, rename the processed columns/rows (STAR, RSEM, normalised, VST counts, SampleTable, contrasts, differential expression, QC metrics, trimming reports; `_rRNArm_` versions too) as: current column 16 -> sample 18, 17 -> 19, 18 -> 20, 19 -> 23, 20 -> 24, 22 -> 16, 23 -> 17, 24 -> 22 (10, 11, 12, 15 unchanged) and recompute every group-based output (contrasts, DE), because group membership changes. Or re-run the pipeline from the runsheet.
2. For sample 15 (`s_OSD-719.txt`, `Factor Value[Sex]`: Male): the data say female; the lab must say whether the animal was female or whether sample 15 was mislabelled (the design needs three males in the 50 cGy group; after correction that group has four females (10, 11, 12, 15) and only two males (16, 17)).
Who can supply it: for 1, NASA's GeneLab pipeline logs; for 2, the depositing laboratory (the paper's authors).

## Five-minute check
In `GLDS-641_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` look up Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045): columns 15, 16, 17 have Xist and no Ddx3y, columns 19, 20, 22, 23, 24 the reverse, versus `Factor Value[Sex]` in the s_ file. Then open `GLDS-641_rna_seq_17_R1_GLbulkRNAseq_trimming_report.txt` ("Total reads processed: 40,409,724") and note that the compressed raw file listed for sample 17 (D60_S4, 1.27 GB) is about 28 million reads long while the one listed for sample 19 (D33_S7, 1.81 GB) matches 40 million.

## Confidence
High for the processed-table contradictions and for sample 15; high (read counts within 0.6 percent in 12 of 12 plus 8 of 8 sex agreements) but not final for the column permutation (exact read counts of the three or four key raw files, or the GeneLab pipeline log, would settle it; a full download of 1 to 1.8 GB per file was too slow here).

## Scripts and outputs
`checks/rnaseq_sex.py` (`proc_719.tsv`), `scan_remote.sh`, `kmer_scan.py`, `rescan_all.py/.tsv`, `osd719_midchunks.py/.jsonl`, `osd719_estimate_reads.py/.out/.tsv`, `osd719_rrna.py/.out`, `osd719_counts_vs_qc.py/.out`, `osd719_file_vs_column.py/.out`, `fingerprint_scan.py/.out`, `osd719_isize.py` (gzip trailer test: files are multi-member, not usable), `osd719_adapter_fingerprint.py` (uninformative).
