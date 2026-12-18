# X1-G: OSD-949 (mouse soleus muscle): sample GSM7711944 (male) carries a minor female component

## Claim as given
OSD-949: sample GSM7711944 (male) carries a minor female component.

## What I would see if it were false
Xist in GSM7711944 at the level of the other 14 males (0 to 1.3 CPM), no excess.

## What NASA's record says today
Live 2026-12-18 14:31 UTC: ISA zip date_updated 2026-04-22, processed counts 2026-04-22; sex fields identical to local copy (`checks/live_check.out`). `Factor Value[Sex]` GSM7711944 = Male (15 males, 15 females, C57BL/6J, soleus).

## What the original deposit and paper say
GEO sample GSM7711944 (series for Am J Physiol Endocrinol Metab 2023, doi 10.1152/ajpendo.00261.2023, "Skeletal muscle-specific inducible AMPKa1/a2 knockout mice ..."): sex as recorded by NASA (NASA copied from the deposit). The PMC copy retrieved contained only the abstract page (`external/.../papers/ampk2023.xml`, 3,911 characters), so I could not read the methods for the sexes; the study has both sexes by design (15 + 15).

## Method
NASA STAR and RSEM counts (`checks/osd949_xist_excess.py`, `.out`; `rnaseq_sex.py` -> `proc_949.tsv`); transcriptome-wide male-fraction score (`mixture_fraction.py`, `mix_949.out`); raw reads (first ~150k reads of NASA raw R1 fastq for GSM7711944 and males 942, 945, females 928, 943) with blacklisted Xist/Y k-mers (`rescan_all.tsv`). Read headers of these files have no index sequence (SRA-style headers), so barcode cross-talk could not be examined.

## Result
- Xist STAR counts: GSM7711944 149 (CPM 7.6); the other 14 males: 0 to 23 (median 2; CPM max 1.3). Female Xist CPM 322 to 1780 (median 444). So GSM7711944 has Xist at **1.7 percent of the female median**, about 6 times the next-highest male (max 0.3 percent).
- Y genes in GSM7711944: 145.7 CPM (males 75 to 196; 1.13 of the male mean): a clear male.
- Transcriptome-wide male score is uninformative in soleus (female range -0.9 to 2.0), so it cannot confirm a female share.
- Raw reads, first 153k: Xist k-mer reads 1 (blacklisted set) vs 1 and 2 in male controls and 75 to 77 in females; Y reads 5 (males 7 and 13). So the first 153k reads do not show the excess (expected about 1.7 percent of 500 per million x 153k = 1 read; the test cannot resolve it).

## Innocent explanations considered
- Cross-sample leakage on the flow cell (index hopping on patterned NovaSeq flow cells is typically about 0.1 to 2 percent): a 1.7 percent female-derived read share is of that order; not testable here.
- Contamination at dissection/library prep: possible at the same level.
- Tumour/cell-culture phenomena: not applicable (muscle tissue).
- Biological: some Xist transcript in males? Xist is silent in male somatic tissue; 14 of 15 males show about 0.
- Record error: no. The Y signal makes the label correct.

## Verdict
**CONFIRMED IN PART**: a statistically clear excess of Xist counts exists (149 vs <= 23), but it amounts to about 1.7 percent of the female level; it does not contradict the recorded sex and is not a metadata error. "Carries a minor female component" is a fair description of the number, but it is a minor technical/contamination signal, not a record problem.

## Who appears to be wrong
Nobody; at most minor cross-contamination in the laboratory or sequencing run.

## Correction to request
None for NASA's record. Optional: none. (If NASA keeps a QC comment field, "Xist 7.6 CPM in a male sample (1.7 percent of female level), probably technical" would suffice.)

## Five-minute check
`GLDS-774_rna_seq_Normalized_Counts_GLbulkRNAseq.csv`: look up Xist (ENSMUSG00000086503) for the 15 male columns; GSM7711944 stands out (about 7 vs under 1.4 normalised units) but is far below any female (over 300).

## Confidence
High that the excess exists and is small; low for its origin.

## Scripts and outputs
`checks/osd949_xist_excess.py/.out`, `rnaseq_sex.py`, `proc_949.tsv`, `mixture_fraction.py`, `mix_949.out`, `rescan_all.tsv`.
