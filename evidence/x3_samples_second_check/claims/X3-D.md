# X3-D  OSD-418: PWB100_571576 and PWB40_571577 have identical processed output

## Claim as given
Two samples, `PWB100_571576` and `PWB40_571577`, have identical processed output in NASA's tables although the raw read files submitted for them differ. Establish whether the processed values are truly identical, whether the raw files differ (sizes, checksums, a sample of reads), which sample's data the duplicated column holds, and what happened.

## What I would see if it were false
Two distinct rat gastrocnemius libraries (PWB100 vs PWB40) would give different count vectors (correlation maybe 0.99 but never identical), different total counts, different trimming reports.

## What NASA's record says today
Live `https://osdr.nasa.gov/osdr/data/osd/files/418` read 2026-12-18 ~13:10 UTC (`external/.../live/files418.json`); ISA zip date_updated 2026-12-09; all file dates below unchanged from the local copy.
- Original submitted files (category "RNA-Seq", created 2021-12-17): `GLDS-418_rna-seq_MM_GST_PWB100_571576_R1_raw.fastq.gz` 3,299,521,265 bytes; `GLDS-418_rna-seq_MM_GST_PWB40_571577_R1_raw.fastq.gz` 3,702,200,831 bytes. NASA's `GLDS-418_rna-seq_raw_md5sum.txt` lists md5 91da77c5a87514f1c9ab130f0de5c2f2 (571576) and 7d6310222a84903a42bd1cba3ac95e19 (571577): different.
- GeneLab-processed raw copies (category "GeneLab Processed RNA-Seq Files", dated 2023-07-17): `GLDS-418_rna_seq_MM_GST_PWB100_571576_raw.fastq.gz` 3,299,521,265 bytes and `GLDS-418_rna_seq_MM_GST_PWB40_571577_raw.fastq.gz` **3,299,521,265 bytes**; the "trimmed" copies are both 3,257,969,091 bytes.
- ISA assay table `a_...` "Read Depth": 571576 = 71,109,207 reads; 571577 = 80,997,287 reads.
- Processed tables (`GLDS-418_rna_seq_Normalized_Counts.csv`, `..._RSEM_Unnormalized_Counts.csv`, `..._STAR_Unnormalized_Counts.csv`, 8 samples): the columns for the two samples are identical (see Result). `..._trimming_report.txt` of the two: both "Total reads processed: 71,109,207"; processed-md5 list: the two `..._SJ.out.tab` files have the same md5 94a75cb191b6d868bfcfc5a75f2d7856.

## What the original deposit and paper say
OSD-418 has no GEO/ENA accession in its record (dossier `source_accession` empty); the only original archive is NASA's own "RNA-Seq" upload. Not checkable elsewhere. (Study: rat gastrocnemius, partial weight bearing, Tag-seq, NovaSeq 6000;)

## Method
1. Compare all pairs of columns in the three count tables (`checks/d1_osd418_columns.py`).
2. Compare sizes and NASA-listed md5 of the original and processed fastq of both samples (manifest + md5 files).
3. Download the first 6 MB of all four files (original 571576, original 571577, processed 571577, processed 571576), decompress and compare the first 100,000 reads (4 x 400,000 lines) by md5 (`checks/d2_osd418_reads.sh`).
4. A whole-file md5 stream of the 3.3 GB processed 571577 copy was started but stopped when it ran past the time I allowed; instead, three 8 MB windows (at 50%, 75% and the end of each file) were downloaded by HTTP range from the processed 571577 copy, the original 571576 file and (as negative control) the original 571577 file, and compared by md5 (`checks/d3_windows_md5.out`).
- Controls: all other 6 samples pairs (correlation 0.995-0.998, never identical) show that identical columns are not a normal outcome.

## Result
- Count tables: in all three, `MM_GST_PWB100_571576` and `MM_GST_PWB40_571577` are identical: Normalized_Counts max abs diff 0.0 (column sum 24,633,373.9 both; 11,665 non-zero genes both); STAR unnormalized 0 difference (sum 47,852,674 both); RSEM max diff 0.01 (rounding; sum 47,027,029.6 both). No other pair is identical (the nearest other pairs correlate at 0.995-0.998 but differ by up to millions of counts). (`checks/d1_osd418_columns.out`)
- Raw files: the original submitted files differ (sizes 3,299,521,265 vs 3,702,200,831; NASA-listed md5 differ; first reads differ: 571577's first read `@A00654:43:HVVHCDMXX:1:1101:7129:1031_GAATCCTTGA_...` vs 571576's `...1976:1031_GCGCTTATGC_...`). The first 100,000 reads of the GeneLab-processed "571577_raw.fastq.gz" are **identical** to those of the original 571576 file (same md5 of 400,000 lines: 349e1d152555409d223620d69d9b3ac1), not to original 571577 (5d294f2dbb9b51caa68a850b0d373bf5). (`checks/d2_osd418_reads.out`)
- Windows at 50%, 75% and the last 8 MB: processed 571577 copy = original 571576 file in all three (md5 19c7ae9a54c4eac2f2403fb1e91d8166, 05e1d78346ab35d9abe6acbd8ee501ea, ed91e5d710ab6ce939c6705a574003a4), whereas the original 571577 file gives different md5 (ece70086..., e4953b98..., 9f333fa0...). Together with the identical first 100,000 reads and identical size, the processed 571577 copy is, to all practical purposes, a byte copy of the 571576 original (a whole-file md5 was not completed).
- Therefore the duplicated column is **sample 571576's** data (the PWB100 sample), appearing a second time under 571577's name. The real 571577 library (80,997,287 reads per ISA; 3.7 GB) was never processed.
- Consequence: the "PWB40" group (571575, 571577, 571579, 571586) contains one PWB100 animal; the PWB40-vs-PWB100 contrast and all group means in the DE table are biased; 571576 is double-counted. The ISA read depth for 571577 (80,997,287) disagrees with the 71,109,207 reads in its trimming report.

## Innocent explanations considered
- Technical replicate / same animal sequenced twice: no, the ISA lists 571576 = PWB100 and 571577 = PWB40 (different animals, different factor values), and the original files differ.
- Float rounding making different data look identical: no, equal to 6+ digits over 13,417 genes and equal totals; the first 100,000 reads are literally the same.
- STAR/RSEM determinism: reprocessing the same file twice reproduces identical counts, which is what is seen; the cause is the input.
- A file-naming swap upstream (the two original files swapped): no; the original files each exist once and differ; only the processed copy of 571577 equals 571576.

## Verdict
CONFIRMED. Source of duplication identified: the GeneLab-processed raw file for 571577 is a copy of 571576's raw file.

## Who appears to be wrong
NASA's processing (GeneLab staging of the raw file before the 2023-07 re-processing), not the depositor and not the metadata (original files and ISA are consistent).

## Correction to request
Re-run the pipeline (trim, STAR, RSEM, DESeq2) for sample MM_GST_PWB40_571577 using `GLDS-418_rna-seq_MM_GST_PWB40_571577_R1_raw.fastq.gz` (original, md5 7d6310222a84903a42bd1cba3ac95e19); replace the `GLDS-418_rna_seq_MM_GST_PWB40_571577_raw.fastq.gz` and `_trimmed` files, its BAMs, counts column, QC and the differential-expression tables; the PWB40 group then has its own four animals. Until then: flag the 571577 column as a duplicate of 571576.

## Five-minute check
1. In `GLDS-418_rna_seq_Normalized_Counts.csv` compare the columns MM_GST_PWB100_571576 and MM_GST_PWB40_571577 in a spreadsheet: every cell equal.
2. In the OSDR file list note the processed `..._PWB40_571577_raw.fastq.gz` and `..._PWB100_571576_raw.fastq.gz` have the same size (3,299,521,265 bytes) while the original `R1_raw` files differ (3,702,200,831 vs 3,299,521,265).
3. Open the two `*_trimming_report.txt`: both "71,109,207 reads", but the ISA read depth of 571577 is 80,997,287.

## Confidence
High.

## Scripts and outputs
`checks/d1_osd418_columns.py/.out`, `d2_osd418_reads.sh/.out`, `d3_windows_md5.out`; downloads `external/verification/x3_samples_second_check/x418/`.
