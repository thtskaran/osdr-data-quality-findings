# X1-B: OSD-539 (human bone-marrow stem-cell cartilage): donor ADR4 recorded female but male by Y genes; paper says 3 male + 3 female donors, data give 4 male + 2 female

## Claim as given
OSD-539: the donor called ADR4 (three replicate samples) is recorded female but is male by Y-chromosome genes; the paper states 3 male and 3 female donors while the data give 4 male and 2 female.

## What I would see if it were false
ADR4 samples with XIST at the level of the other female donors (ADR5, ADR6) and no Y-gene reads.

## What NASA's record says today
Live 2026-12-18 14:31 UTC (`checks/live_check.out`); ISA zip and counts date_updated 2026-04-24; sex field identical to local copy. `s_OSD-539.txt`: `Factor Value[Sex]` Male for donors 1, 2, 3 (GSM6238894 to 902), **Female for donors 4, 5, 6** (GSM6238903 to 911); `Characteristics[Donor ID]` 4 for ScADR4a/b/c = GSM6238903/904/905. The three ADR4 samples are Female in NASA's record.

## What the original deposit and paper say
- GEO GSE206008 (series matrix text, `external/.../geo/GSM62389*.txt`): GSM6238903/904/905 (ScADR4a/b/c_S36-38) `Sex: F`, `donor: 4`; donors 1-3 `Sex: M`, donors 5-6 `Sex: F`. Series growth protocol: "bone marrow aspirates were collected from ... three male (ages 57-64) and three female (ages 59-64) donors", "12 pools in total" (RNA of 4 constructs per donor and condition pooled). So NASA = GEO.
- Paper: Transcriptomic response of bioengineered human cartilage to parabolic flight microgravity is sex-dependent, npj Microgravity 2023 (PMID 36658138, doi 10.1038/s41526-023-00255-6, PMC9852254): "three male and three female donors", Table 1 donors M1 (57 y), M2 (64), M3 (58), F1 (64), F2 (59), F3 (64); "RNA sequencing ... 6 donors (3 females and 3 males)". Presumably the data donor numbers 1 to 6 correspond to M1-M3, F1-F3 in this order (the paper does not state the mapping).

## Method
1. NASA RSEM counts (`checks/rnaseq_sex.py`, output `proc_539.tsv`): XIST and 7 Y genes (DDX3Y, KDM5D, UTY, EIF1AY, RPS4Y1, USP9Y, ZFY).
2. Raw reads: first 200,000 reads of NASA's raw R1 fastq (`GLDS-539_rna-seq_<GSM>_R1_raw.fastq.gz`) for ADR4a/b/c, males ADR1a, 1b, 3a and females ADR5a, 5b, 6a; exact 31-mer counts of Y-gene coding sequences (shared X-gametolog k-mers removed). Results `checks/raw_539n_scan.tsv`.
Controls: donors 1-3 (male) and 5-6 (female) in the same study; and 3,349 NASA RNA-seq samples (error rate of the call: see X1-C).

## Result
Processed: Y-gene CPM sum / XIST CPM: ADR4a 457.3 / 0.00, ADR4b 394.1 / 0.04, ADR4c 451.0 / 0.23 (7 of 7 Y genes detected); male donors 1-3: Y 361 to 465, XIST 0 to 0.18; female donors 5-6: Y 0 to 0.14, XIST 154 to 401. So ADR4 is indistinguishable from the male donors and has no XIST at all (no female component).
Raw reads (Y-gene reads in first 200k reads): ADR4a 51, ADR4b 43, ADR4c 52; males ADR1a 65, ADR1b 68, ADR3a 67; females ADR5a 0, ADR5b 0, ADR6a 0. XIST reads (not used: XIST k-mers have some background): ADR4 18 to 33, males 21 to 24, females 74 to 88.
Donor count by data: male donors 1, 2, 3, 4 (12 samples); female donors 5, 6 (6 samples): 4 male + 2 female, versus 3 + 3 in GEO and in the paper.

## Innocent explanations considered
- Cultured-cell loss of Y or XIST: a female cannot gain Y genes; a male culture does not gain XIST; ADR4 shows full male Y expression in all three conditions.
- Tissue not expressing markers / platform: same for all donors.
- Pooled samples: each sample is a pool of 4 constructs of one donor; a female-donor pool cannot contain 100 percent male reads and 0 XIST unless all four constructs were male cells.
- Mixture: XIST essentially zero rules out a female component.
- Sample swap inside study: if ADR4 were swapped with another donor, another donor would be female-looking-male; no. Not exchangeable between named samples: donors 5, 6 are female as recorded. The simplest reading is that donor 4 (all three samples) is a male donor whose sex was entered as F, or the paper's 'three male and three female' statement is a summary of the plan not the outcome.
- Recording error in paper/deposit: yes the deposit and the paper both state 3 + 3; the data say 4 + 2. Donor ages in the paper table (M: 57, 64, 58; F: 64, 59, 64) are the same for the 4th donor either way, so the paper's table cannot show which of the six donor rows is the mis-sexed one.

## Verdict
**CONFIRMED** (ADR4 = GSM6238903, 904, 905 are male by Y genes in processed data and raw reads; the study contains 4 male and 2 female donors, not 3 + 3).

## Who appears to be wrong
The original deposit and the paper (authors' donor sex information or a sample-to-donor mix-up in the laboratory); NASA copied GEO faithfully.

## Correction to request
`s_OSD-539.txt`: `Factor Value[Sex]` for GSM6238903, GSM6238904, GSM6238905 (Source Name ScADR4a_S36, 4b_S37, 4c_S38; `Characteristics[Donor ID]` 4): Female -> Male, with a note of the evidence. Also the corresponding runsheet and SampleTable condition labels in `data/OSD-539/GLDS-539_rna_seq_*` and the differential-expression contrasts; GEO GSE206008 `Sex: F` for the same samples; and the paper's statement. The correct value for the donor is known from the data (male); what is not known is which donor of the paper's Table 1 it corresponds to. The authors (University of Alberta) could say whether donor 4 was a male donor (so the donor set is 4 M + 2 F) or the bone-marrow samples were mixed up.

## Five-minute check
In `GLDS-539_rna_seq_Normalized_Counts_GLbulkRNAseq.csv` find XIST (ENSG00000229807) and RPS4Y1 (ENSG00000129824): in columns GSM6238903/904/905 XIST is ~0 and RPS4Y1 is high, exactly as in GSM6238894-902 (male donors), whereas GSM6238906-911 have XIST high and RPS4Y1 0. `s_OSD-539.txt` says Female for the first three.

## Confidence
High.

## Scripts and outputs
`checks/rnaseq_sex.py`, `proc_539.tsv`, `scan_queue/scan_parallel/scan_remote.sh`, `kmer_scan.py`, `raw_539n_scan.tsv`, `queue_539n.tsv`.
