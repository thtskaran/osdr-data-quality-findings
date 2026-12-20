# R2-017, Library EU190: 0.89% uniquely mapped reads, human repeats, in a processed group of three

*Finding R2-017 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-017 |
| Working id (needed only to find the evidence files) | T11 |
| Studies | [OSD-426](https://osdr.nasa.gov/bio/repo/data/studies/OSD-426) |
| Seriousness | 1 |
| Where the error is | Side not determined |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-426_library_EU190_not_mouse.py](../../verification-kit/OSD-426_library_EU190_not_mouse.py) |
| Evidence sheets | [T11.md](../evidence/third-batch/claims/T11.md), [C2.md](../evidence/third-batch/x6/claims/C2.md) |

## What is wrong

NASA records all 18 libraries of OSD-426 as 'Mus musculus' (C2C12 cells). For library EU190, NASA's quality table gives 0.89% of reads uniquely mapped to the mouse genome (the other 17 libraries: 37.14% to 65.03%) and 98.69% unmapped as 'too short', and its count column totals 24,763 against at least 3,429,955 for the others; its reads carry human repeat sequences and none of the mouse B1 repeat that we searched for. EU190 is nevertheless a column of NASA's count tables and one of the three samples of the group 'Space Flight & 1G by centrifugation & with nanoceria'. A large 'too short' share does not by itself mean a non-mouse library, because short inserts or adapter dimers also produce it; in EU190 the raw read length is 150 as in all libraries, the average trimmed length (120.5) lies within the range of the others (104.0 to 125.6), adapter read-through is as frequent as in other libraries, and the duplicate rate is lower (29.4% against 79.5% to 91.3%). We therefore read the figure as reads that do not align to the mouse genome, not as a short-insert library; we cannot say whether EU190 is wholly human or a mixture.

## Where

Study OSD-426. Quality table GLDS-426_rna_seq_qc_metrics_GLbulkRNAseq.csv, row 'EU190', columns 'uniquely_mapped_percent', 'unmapped_tooshort_percent', 'gene_detected_gt10' and 'num_uniquely_aligned'; count table GLDS-426_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, column 'EU190'; SampleTable file GLDS-426_rna_seq_SampleTable_GLbulkRNAseq.csv, column 'condition', where EU188, EU189 and EU190 have the value 'Space.Flight...1G.by.centrifugation...with.nanoceria' (as written, with dots in place of spaces and symbols; the file GLDS-426_rna_seq_contrasts_GLbulkRNAseq.csv writes this group as 'Space Flight & 1G by centrifugation & with nanoceria'). 1 of 18 libraries (1 of 3 in its group).

## What NASA's record says

Quality table row 'EU190': organism 'Mus musculus', 'read_depth' 36,148,049, 'uniquely_mapped_percent' 0.89, 'unmapped_tooshort_percent' 98.69, 'gene_detected_gt10' 253, 'num_uniquely_aligned' 23,604, 'raw_avg_sequence_length_f' 150, 'trimmed_avg_sequence_length_f' 120.5 and 'raw_percent_duplicates_f' 29.40. The other 17 libraries have 'raw_avg_sequence_length_f' 150, 'trimmed_avg_sequence_length_f' 104.0 to 125.6, 'raw_percent_duplicates_f' 79.48 to 91.33 and 'unmapped_tooshort_percent' 19.13 to 52.98. The other 17 libraries have 'uniquely_mapped_percent' from 37.14 to 65.03, 'gene_detected_gt10' from 8,536 to 12,212 and the column totals of the RSEM count table are 3,429,955 to 14,587,446; the total of column 'EU190' is 24,763. The group 'Space Flight & 1G by centrifugation & with nanoceria' appears in 10 of the 30 contrasts listed in GLDS-426_rna_seq_contrasts_GLbulkRNAseq.csv, each of which is a 'Log2fc_' column of the differential expression table.

## What the independent source says

Gene Expression Omnibus (GEO) sample GSM5043468, read on 20 December 2026 (UTC) (title 'EU190', 'C2C12 proliferating myoblasts', series GSE165565, paper PMID 34410709) and European Nucleotide Archive (ENA) run SRR13535298 (sample alias GSM5043468, scientific name 'Mus musculus', 36,148,049 reads, equal to NASA's 'read_depth'). In the first 80,000 reads of read 1, a separate run of the tool found the Nextera adapter in 42.2% of the reads of EU190 (SRR13535298), against 36.9% for EU188 (SRR13535294) and 42.4% for EU185 (SRR13535288). The depositors' own count file 'GSM5043468_EU190.counts.txt.gz' sums to 23,858 counts. In the first 27,762 reads of read 1 of SRR13535298 we found the human Alu sequences 'GGCTGAGGCAGGAGAATCGC' in 277 reads (1.0%) and 'CCTGTAATCCCAGCACTTTGGGAGG' in 540 (1.9%), and the human satellite III repeat 'GGAATGGAATGGAATGGAAT' in 472 (1.7%), and the mouse B1 repeat 'GCGCACGCCTTTAATCCCAGCAC' in none. The same counts in the first 33,329 reads of EU189 (SRR13535296) are 3, 1, 3 and 8 reads, and in the first 30,363 reads of EU188 (SRR13535294) 0, 2, 1 and 12 reads.

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's processed data against the sample's recorded label.

**Basis note.** NASA's own quality and count tables, and the archive's reads, show that library EU190 is mostly not mouse material, while the sample is recorded as 'Mus musculus' (C2C12 cells).

## How we know

The non-mouse material is in the archive's reads and in the depositors' own count file for EU190 (23,858 counts, against 24,763 in NASA's table), so it entered before NASA's processing. Whether the sample was never mouse, was mixed in the laboratory or at sequencing, or the wrong files were deposited cannot be told from the records. NASA's part is that it records the library as 'Mus musculus' and includes it in a group without a flag.

## What is built on it

A NASA processed result is built on it: EU190 is a column of NASA's count tables (the total of its column in GLDS-426_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv is 24,763 against 3,429,955 or more for the other 17) and a member of the group 'Space.Flight...1G.by.centrifugation...with.nanoceria' in the SampleTable file GLDS-426_rna_seq_SampleTable_GLbulkRNAseq.csv. The 10 contrasts in GLDS-426_rna_seq_contrasts_GLbulkRNAseq.csv that contain this group, which are also columns of GLDS-426_rna_seq_differential_expression_GLbulkRNAseq.csv, compare it with the other groups using EU190 as one of its three samples, so their results for that group may rest on two usable libraries. We did not recompute these comparisons.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. Removing EU190 raises the correlation between NASA's fold changes and its own group means in the three comparisons that NASA's tables show as weak (r 0.856 to 0.865) to 0.914 to 0.925, and EU190 dominates the 30 genes with the largest disagreement in each of them. |
| Second, independent check | Confirmed. In the first 80,000 reads of read 1, the human Alu core repeat (GGCTCACGCCTGTAATCCCAGCA) is present in 0.88% of the reads of EU190 and the human satellite III repeat (GGAAT)n in 1.17%, and the mouse B1 core repeat (GCGCACGCCTTTAATCCCAGCAC) is absent (0.036% and 0.037% in the control libraries EU185 and EU188); this count used other motifs and a larger read sample than the count of the first 27,762 reads given above. Of 15 reads taken at fixed intervals and aligned with BLAST (a search of public sequence databases), at least 9 had a human genomic top hit at 99 to 100% identity; a control library from the same study gave 9 ribosomal and 7 rodent hits among 17 reads and no human genomic hit. |
| Defence review | Stands. That EU190 is an outlier among the 18 libraries in uniquely mapped share, genes detected and count total is shown; whether the library is wholly human or mixed with mouse material cannot be said. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: EU190 has the lowest uniquely mapped share (0.89% against 37.1% or more) and the lowest count total (0.025 million against more than 3 million). |

## Limits

We cannot say whether EU190 is wholly human or a mixture, nor how it came to be under this sample name. We did not align its reads to the human genome. The repeat counts come from the first 27,762 reads of read 1 (our count) and the first 80,000 reads of read 1 (the second check), and the BLAST result from 15 reads, and the repeat motifs are our choice of human and mouse markers. A large 'too short' share can have other causes; the comparison with read length, adapter read-through and duplicate rate did not point to them, but it does not exclude every library defect.

## Check it yourself

1. In study OSD-426 open GLDS-426_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv (19 columns) and add up each column: EU190 gives 24,763 and the next lowest, EU183, 3,429,955.
2. In GLDS-426_rna_seq_SampleTable_GLbulkRNAseq.csv find the row 'EU190': its value in column 'condition', 'Space.Flight...1G.by.centrifugation...with.nanoceria', is the same as that of EU188 and EU189.
3. Open GLDS-426_rna_seq_qc_metrics_GLbulkRNAseq.csv (more than 100 columns) and compare row 'EU190' with the other 17 rows: 'uniquely_mapped_percent' is 0.89 against 37.14 to 65.03, and 'unmapped_tooshort_percent' is 98.69 against 19.13 to 52.98. The read-level results need the script OSD-426_library_EU190_not_mouse.py.

## Correction requested

First, a quality note for OSD-426. Proposed wording: 'Library EU190 (run SRR13535298, GEO sample GSM5043468): 0.89% of its reads map uniquely to the mouse genome and 98.69% are unmapped as too short (the other 17 libraries: 37.14% to 65.03% uniquely mapped); its column in the RSEM count table totals 24,763 (the other 17 libraries: 3,429,955 or more); its reads carry human repeat sequences and none of the mouse B1 repeat.' The note would go in the study description of OSD-426 and, if the curators see fit, in a comment column of the sample table s_OSD-426.txt on the row EU190; NASA's Open Science Data Repository (OSDR) has no field for such a note in the sample table. Second, only if the curators judge that EU190 should not be analysed with its group, or if the depositors supply a correct EU190 library: in the SampleTable file GLDS-426_rna_seq_SampleTable_GLbulkRNAseq.csv, row EU190, column 'condition', present 'Space.Flight...1G.by.centrifugation...with.nanoceria'; requested the row removed, so that the group has the two samples EU188 and EU189, or a value of its own, as the curators choose. Then regenerate GLDS-426_rna_seq_Normalized_Counts_GLbulkRNAseq.csv, GLDS-426_rna_seq_VST_Counts_GLbulkRNAseq.csv, GLDS-426_rna_seq_differential_expression_GLbulkRNAseq.csv, the rRNArm variants of these, and GLDS-426_rna_seq_contrasts_GLbulkRNAseq.csv. We ask for the note first because it needs no decision about the data. No value of the sample table is shown to be wrong.

## Open for the depositing laboratory

Which material EU190 really is (human or mixed), whether it is a loading or sample mix-up or a contamination, and whether a correct EU190 library exists.

## Script and evidence

Script on the live record: [OSD-426_library_EU190_not_mouse.py](../../verification-kit/OSD-426_library_EU190_not_mouse.py). Evidence sheets: [T11.md](../evidence/third-batch/claims/T11.md), [C2.md](../evidence/third-batch/x6/claims/C2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
