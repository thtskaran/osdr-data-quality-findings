# X3-F  Undeclared sharing of identical samples between OSDR studies (7 pairs)

## Claim as given
Identical samples are shared, without declaration, between: OSD-193 and OSD-218 (16 samples), OSD-218 and OSD-281 (16), OSD-55 and OSD-128 (24), OSD-56 and OSD-129 (10), OSD-147 and OSD-205 (10), OSD-14 and OSD-15 (2), OSD-313 and OSD-314 (6). For each pair: are the data identical (checksums or values), is the sharing declared anywhere in either record or in the original deposit's structure, and is it an error or legitimate reuse lacking a cross-reference?

## What I would see if it were false
Different values/checksums for samples with the same name; or a cross-reference in the NASA records.

## What NASA's record says today
Local copy and live listing (read 2026-12-18 13:10-13:50 UTC, `external/.../live/`) agree. In none of the 14 investigation files (`i_Investigation.txt`) or dossier descriptions is another OSD/GLDS accession mentioned (the only extra accessions found are the studies' own GEO twins of their E-GEOD number: GSE57400, GSE57408, GSE16970); `checks/f7_crossref_grep.out`. I did not read every field of the live API for these studies.

## What the original deposits say (fetched from GEO)
(`external/.../xf/`, `x218/`; GEO text records)
- OSD-193 = GSE95582, OSD-218 = GSE95373, OSD-281 = GSE95620: three separate GEO series, separate BioProjects (PRJNA377558, PRJNA376779, PRJNA377717), separate GSM numbers. **GEO states the reuse at sample level**: e.g. GSM2516735 (GSE95582) has `!Sample_relation = Reanalysis of: GSM2509415`; GSM2509415 (GSE95373) has `Reanalyzed by: GSM2516735`; GSM2519315 (GSE95620) `Reanalysis of: GSM2509430`; GSM2509430 `Reanalyzed by: GSM2519315`. The series text of each treats the wild type as its own experiment.
- OSD-55 = GSE57400, OSD-128 = GSE20120; OSD-56 = GSE57408, OSD-129 = GSE20173; OSD-147 = GSE81442, OSD-205 = GSE95388; OSD-14 = GSE16970, OSD-15 = GSE22684: here the **same GSM accessions are members of both series** (24, 10, 10, 2 shared; GSE57400 and GSE57408 are sub-series of GSE57418 and re-use samples of the 2012 series GSE20120/GSE20173). Text: GSE22684 overall design: "Two RWV samples also examined (did not re-analyze them, only compared the outputs)". GSE57400: "gene expression profiles on the same samples assayed for miRNA profiling". GSE95388 and GSE81442 both describe the same BRIC-17 plate composition.
- OSD-313/314: no GEO accession for either; data deposited only in OSDR (papers: Villacampa et al. 2020 iScience, PMC7607443 [313]; Villacampa et al. 2021, PMID 33477454, PMC7830483 [314]).

## Method
Per pair: (1) the sample sets from ISA/runsheets; (2) values: identity of STAR/RSEM unnormalised count columns over all genes (`checks/f2_rnaseq_pairs.py`, `f4_near_identical.py`, `f5_313_314.py`); (3) raw reads: first reads of NASA-held R1 fastq compared, ENA read counts compared (`checks/e1_reads_compare.py`, ENA tables in `x218/`); for arrays: md5 of NASA-held raw files of both studies after download (`checks/f6_microarray_pairs.py`); (4) sizes/md5 lists from NASA (`checks/f3_manifest_sizes.py`); (5) GEO series/sample records for declarations.
Controls: unrelated pair OSD-193 vs OSD-281: 0 identical columns, 0 shared read counts, so a match is informative.

## Result
| pair | shared | values/bytes | declared in the deposit? | declared by NASA? |
|---|---|---|---|---|
| 193/218 | 16 Col-0 (4 d/8 d, flight/ground x 4) | STAR counts: 16/16 columns identical over 32,833 genes; first ~90,700 and ~91,900 reads of two pairs: sequence and quality 100% identical (read headers differ: SRR accession); ENA: 320 runs with the same read count in the two projects; NASA raw fastq md5 lists share 0 values (file sizes differ ~12% because read names differ) | yes, GEO sample relation "Reanalysis of / Reanalyzed by" | no |
| 218/281 | 16 WS | STAR: 14/16 columns exactly identical, 2/16 near-identical (r 0.99999 / 0.99993; +-1 count in ~2,200 genes, total difference 439 and 7,921 counts of ~12-13 M; the larger one has one gene differing by 3,928: STAR multithread non-determinism); RSEM: identical for the exact ones, differences up to ~190 in these 2; 98,185 and 97,160 first reads identical (4/4 pairs identical in sequence and quality) | yes, GEO relation | no |
| 55/128 | 24 of OSD-128's 72 | all 24 raw files byte-identical (md5 after gunzip; OSD-55's 231 KB zip vs OSD-128's 1 MB tar) | yes, same GSM accessions in both series (and superseries GSE57418) | no |
| 56/129 | 10 of OSD-129's 20 | all 10 raw files identical (OSD-56 zip of 10 txt vs OSD-129 txt.gz) | yes, same GSMs | no |
| 147/205 | 10 WT cell-culture arrays (5 FLT + 5 GC) | 10/10 CEL.gz byte-identical (md5); ISA sample names identical (10); OSD-147 ISA lacks GSM numbers | yes, same GSMs in GSE81442 and GSE95388 | no |
| 14/15 | 2 RWV samples (GSM424832-33) | 2/2 CEL byte-identical | yes, same GSMs and explicit text "Two RWV samples also examined (did not re-analyze them...)" | no |
| 313/314 | 6 WT 1 g ground-reference samples (3 RED, 3 DARK) | STAR and RSEM unnormalised counts identical for 6/6 over 32,833 genes; raw file names and sizes identical (R1, R2); Normalized_Counts differ (24,004 vs 24,039 genes, different design; totals about 4-5% higher in 314: different normalisation set, not a data difference) | not in GEO; sample names identical; 314 paper describes the same 1 g Ground Reference Run but I found no sentence saying the data were already deposited as GLDS-313 | no |
(Outputs: `checks/f2_rnaseq_pairs.out`, `f3_manifest_sizes.out`, `f4_near_identical.out`, `f5_313_314.out`, `f6_microarray_pairs.out`, `e1_reads_compare.out`.)

## Innocent explanations considered
- Deliberate re-use of control/wild-type samples across mutant studies (the Sku5/Sku6 papers compare mutants to the same-flight wild type): yes for all seven pairs. The shared samples were physically the same plants and libraries.
- Different pipelines would give non-identical counts: the exact identity shows the same pipeline run on the same reads; the two near-identical samples are explained by STAR non-determinism.
- For 55/128, 56/129, 14/15, 147/205 NASA copies exactly what GEO's series membership says.

## Verdict
For the claim "identical data shared": CONFIRMED for all 7 pairs (identical at the level of reads, files or counts).
For "undeclared": CONFIRMED IN PART. Undeclared in NASA's records for all 7 pairs (no cross-reference field, no mention). Declared in the original deposit's structure for 6 of the 7 (GEO sample relation "Reanalysis of" for 193/218 and 218/281; shared GSM accessions for 55/128, 56/129, 147/205; shared GSMs plus explicit text for 14/15). 313/314 is not declared anywhere I could read (sample names identical and the same experiment).
Error or legitimate reuse: legitimate reuse, with a missing cross-reference in OSDR. Not an error of data. The risk is double counting (e.g. a "DE atlas", cross-study meta-analyses, counts of samples) and md5-based duplicate detection failing for 193/218/281 (raw md5 lists share nothing though reads are identical).

## Who appears to be wrong
Nobody wrong in the data. NASA's catalogue lacks the cross-reference (an omission); the depositors' resubmission of the same reads into three GEO/SRA projects (193/218/281) is a deposit practice that hides identity from file-level checks.

## Correction to request
Add to each of the 14 records a "shared samples" note/field (e.g. in `Study Description` or a `Comment[Shared samples with]`) with the other OSD number and the sample list; mark the shared samples in the sample tables; for 193/218/281 note the SRA run accessions differ for identical reads. Keep the data.

## Five-minute check
1. 193/218: in the two `GLDS-xxx_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv` compare column GSM2516735 (OSD-193) and SAMN06465201 (OSD-218): identical; or open GEO GSM2516735 and read "Reanalysis of: GSM2509415".
2. 147/205: both studies list GSM2152569-578 with identical CEL.gz sizes (e.g. 1,688,065 bytes for GSM2152569).
3. 313/314: compare columns `21H5_WT_RED_Col0_1g_Rep1` in the two STAR count files.

## Confidence
High on identity; high on GEO declarations (read directly); medium-high on "not declared by NASA" (checked ISA text and dossiers, but not every field in the live API).

## Scripts and outputs
See Method; downloads `external/verification/x3_samples_second_check/{x218,xf,x219}/`.
