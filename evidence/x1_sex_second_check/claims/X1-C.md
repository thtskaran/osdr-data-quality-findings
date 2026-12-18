# X1-C: OSD-516 (human kidney proximal tubule cells on the ISS): samples 79 and 80 contradict their recorded sex

## Claim as given
OSD-516: the samples numbered 79 and 80 have a recorded sex that contradicts their sex genes.

## What I would see if it were false
Samples 79 and 80 would carry Y-linked reads at male level (about 190 to 270 CPM in the study) and no XIST.

## What NASA's record says today
- Live 2026-12-18 14:31 UTC; `OSD-516_metadata_GLDS-516-ISA.zip` date_updated 2026-04-25; processed counts date_updated 2026-04-25; sex fields identical to my local copy of 17 Dec 2026 (`checks/live_check.out`).
- "Samples numbered 79 and 80" are the ISA `Source Name` values 79 and 80 = `Sample Name` **367477 and 367478** (`s_OSD-516.txt` last two rows; runsheet `Source Name` 79, 80). Both: `Factor Value[Sex]` = Male, `Characteristics[Study Subject]` = M2, Space Flight, 2% human serum.
- The study has 77 samples (367402 to 367478); there is no sample numbered 80 in the Sample Name sense, which is why the numbering needs this translation.

## What the original deposit and paper say
- No GEO series (the data are only in OSDR; raw fastq `GLDS-516_rna-seq_367477_R1_raw.fastq.gz`). The paper (Lidberg et al., npj Microgravity 2024, doi 10.1038/s41526-024-00415-2, PMC11233620) has 4 donors (M1, M2, F1, F2). Its Table 1, "Number of samples usable for RNAseq analysis" (donor M1/M2/F1/F2): Flight, 2% human serum 6/6, **2/3**, 5/6, **2/3**. The ISA table assigns to flight/2% serum: M1 6, **M2 4**, F1 6, **F2 0**. So the paper expects 2 usable M2 and 2 usable F2 in that cell; NASA's table has 4 M2 and no F2: exactly two samples too many labelled M2 and two missing from F2 (the same cell contains 367477 and 367478). In all other cells the ISA table and paper agree for the donors M2 and F2 except one-sample QC differences (e.g. ground vitamin D F2: ISA 2, paper 2/3; ground serum F2: ISA 3, paper 2/3).

## Method
`checks/rnaseq_sex.py` on NASA's RSEM counts (7 human Y-gene Ensembl IDs, XIST), plus `checks/all_rnaseq_sex.py` (all 3,590 NASA RNA-seq samples). Raw reads: first about 126,000 reads of the NASA raw R1 fastq for 367477, 367478, females 367474, 367476 and males 367471, 367473, exact 31-mer matching to Y-gene coding sequences (Ensembl REST; k-mers shared with X gametologs removed), `checks/scan_remote.sh`, `kmer_scan.py`, output `checks/rescan_all.tsv`.
Validation (positive/negative controls): within OSD-516 the 39 recorded males comprise 37 with Y-gene CPM 190 to 270 and XIST 0 (plus 367477 and 367478), and the 38 recorded females have XIST 5.8 to 66.7 and Y 0 to 8.8; no other discordance. Across all 3,349 NASA RNA-seq samples with a recorded sex (`checks/call_and_mismatch.out`; Y call = summed CPM of Y genes at least 10, X call = XIST/Xist CPM at least 20 mouse, 5 human) 76 samples disagree with their label: 58 'none' (neither marker above threshold, nearly all low-Xist females in some tissues; Y is 0 so they are not males), 8 'mixed' and 10 with the opposite call (OSD-516 x2, OSD-539 x3, OSD-719 x5). So the opposite-call rate is 10 of 3,349 (0.3 percent) and each of these ten is supported by both markers; the 'none' class is a limit of the Xist threshold, not a sex call.

## Result
- 367477: XIST 23.3 CPM, Y genes 0.2 CPM (2 of 7 genes detected). 367478: XIST 14.2, Y 0.1 (1 of 7). Library sizes 12.3 and 10.0 million.
- Raw reads: 367477 and 367478 have 0 Y-gene reads in about 126,000 reads each (males 367471, 367473: 22 and 25 Y reads; females 367474, 367476: 0 and 0). XIST reads present in both (83 and 57; but male controls also show XIST k-mer hits, so I do not use XIST from raw reads).
So both are female by Y absence (raw and processed) and XIST (processed).

## Innocent explanations considered
- Cultured-cell loss of Y: a male culture can lose Y in some cells, but this gives low Y not XIST, and these two are in the same condition cell as 4 other M2 samples that show full Y levels. XIST expression of 14 to 23 CPM is inside the female range (5.8 to 66.7). Male cells never express XIST this way.
- A tissue that does not express the marker: same cells, other M2 samples express Y.
- Mixtures: Y at 0.1 to 0.2 CPM vs males 190 to 270 means less than 0.1 percent male component.
- Sample swap inside study: the only female-looking samples labelled male are 79 and 80; no male-labelled-as-female exists, so no exchange between two named samples would restore consistency. The count table in the paper (M2 2, F2 2 in this cell) suggests the two samples are F2 donor samples.
- Recording error in the deposit: most likely (donor/subject labelling in the ISA).

## Verdict
**CONFIRMED** (processed and raw reads) for 367477 and 367478. Not a swap.

## Who appears to be wrong
The record (NASA ISA metadata, i.e. the lab's sample sheet as deposited): the two samples are recorded as donor M2 / Male but are female. Whether the lab sheet or NASA's curation introduced it cannot be told (no independent deposit).

## Correction to request
File `OSD-516_metadata_GLDS-516-ISA/s_OSD-516.txt` (and the corresponding runsheet/SampleTable/`Factor Value[Sex]` and `Characteristics[Study Subject]` fields, plus the condition labels in `GLDS-516_rna_seq_SampleTable...csv` and the differential-expression grouping): for samples 367477 and 367478 (Source Name 79, 80) change `Factor Value[Sex]` Male -> Female and `Characteristics[Study Subject]` M2 -> F2 (suggested by the paper's Table 1; to be confirmed by the authors). Any re-analysis that models sex or donor (the paper uses donor effects) must be redone. The correct donor is proposed from the paper's table, not proven.

## Five-minute check
Open `GLDS-516_rna_seq_Normalized_Counts_GLbulkRNAseq.csv`, find genes XIST (ENSG00000229807) and RPS4Y1 (ENSG00000129824) in columns 367477 and 367478: XIST present, RPS4Y1 about 0; in any other 'Male' column the reverse. Compare with `Factor Value[Sex]` = Male in `s_OSD-516.txt`.

## Confidence
High for the sex; medium for the proposed donor F2. Raise: authors' sample sheet.

## Scripts and outputs
`checks/rnaseq_sex.py`, `proc_516.tsv`, `all_rnaseq_sex.py`, `call_and_mismatch.py/.out`, `scan_remote.sh`, `kmer_scan.py`, `rescan_all.py/.tsv`.
