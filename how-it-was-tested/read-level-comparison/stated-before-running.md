# Stated before running

Predictions and decision rules written down before the checks in this folder were run.

## Written before the checks were run

### Fixed definitions (written before running; changes after seeing results are logged at the end of this file)

Reads: first N=5000 reads of read 1 (R1) of a file, taken from a Range request of the first 2.5 MB (decompressed in streaming mode; the last, cut record is dropped). R2 is used for disputed rows as a second check.

For a NASA read file X and a candidate archive run E (first N reads of ENA's file E_1.fastq.gz):
- inorder_exact = share of i<N with X[i] == E[i] (sequence lines only; names ignored).
- inorder_contained = share of i<N with len(X[i])>=20 and X[i] a substring of E[i] (covers NASA files whose reads were trimmed).
- set32 = share of X reads of length >=32 whose central 32-mer occurs in any E read (any position, either strand not tried; same strand only). This is the order-free measure.
- Noise floor: the same three numbers between X and a third, unrelated run (same study, different animal or sample). Reported per row.

Row verdict (fixed thresholds): a file is IDENTICAL to a run if inorder_contained >= 0.95 (for untrimmed raw files inorder_exact >= 0.95). It is NOT that run if inorder_contained <= 0.02 and set32 <= 0.10 (order-free share well below identity). Anything between is UNCLEAR and is reported as such.
Row outcome for a disputed row (the claim: NASA's file holds the claimed run, not the sample's own run): CONFIRMED AT READ LEVEL if identical to the claimed run and not the own run. CONTRADICTED if identical to the own run and not the claimed run. UNCLEAR otherwise.
Control row (claim says correctly attached): CONFIRMED if identical to own run, and not to the third run.

Study verdict words: STANDS (all rows tested confirmed, controls all behave, noise floor near zero), STANDS WITH A CAVEAT (all confirmed but some part of the claim not testable by reads), WEAKENED (some rows unclear or contradicted, claim still mostly stands), FALLS (most contradicted).

Studies whose NASA files are named by SRR (OSD-86, 340, 350, 391): NASA serves each run's reads under the run's own accession, so the reads in the file can only show that the file is that run (file = accession). Which sample that run belongs to is a statement of the archive and of NASA's tables; reads of the file cannot show it. Those studies are tested for (a) file = run and (b) for OSD-350 and 391 species of the reads by k-mer containment (method below).

Species method (OSD-350, 391): for each NASA assembly in the study folder (GCA/GCF files), build a FracMinHash sketch (canonical 21-mers, kept if hash mod 64 == 0). For a run, take the first 20,000 reads of R1, make the same sketch of the reads, and compute containment = share of read-sketch k-mers present in the assembly sketch. Best assembly = highest containment. The species of the reads = the archive's species name of that best assembly (from ENA/NCBI assembly records already tabulated by earlier work, re-fetched where possible). Compared with NASA's organism name on the row.

### Changes made (before any result was seen)
- N reduced from 5000 to 4000 reads and the Range request from 2.5 MB to 350 KB. All thresholds in the protocol apply to N=4000. Allowed range is 2000 to 5000 reads.
- The SRS-named input file (file A) is fetched for disputed rows and for every sixth row only; the GSM-named raw file (file B) for every row.

## Changes made after seeing results

### Change made after seeing the first results (720)
- The order-free measure set32 is not a usable noise-floor measure for RNA-seq: reads of an unrelated run of the same tissue share 32-mers with the tested file in 39 to 41 percent of reads (abundant transcripts, rRNA, mitochondrial). The condition "set32 <= 0.10" was therefore dropped from the NOT rule. NOT now means in-order contained share <= 0.02 only. In-order identity has a noise floor of 0.000 in all unrelated-run comparisons. set32 is still reported but is not used for any verdict.
- ENA's gzip files hold fewer reads per byte than NASA's, so a 350 KB request gave 1,000 to 2,500 ENA reads against 4,000 NASA reads; the number compared is n = the smaller (column own_n, claimed_n). A row with n below 1,000 is marked in the tables.

### Second change after seeing results (871)
- OSD-871 NASA serves a raw file named by the archive sample (SRS), which the run sheet points to (file A), and a GSM-named file that exists only in trimmed form (file B; reads dropped or cut by the quality trimmer, so the in-order measure breaks). For file B, rows whose in-order verdict is UNCLEAR are re-judged by the order-free measure set32 with these thresholds, fixed now after seeing that unrelated-run set32 for this study (human organoid RNA) is 0.16 to 0.33 at most: disputed row CONFIRMED_ORDER_FREE if claimed-run set32 >= 0.95, own-run set32 <= 0.5 and third-run set32 <= 0.5; control OK_ORDER_FREE if own-run set32 >= 0.95 and third <= 0.5. File A (untrimmed) is judged by the original in-order rule. Used for 871 file B only.

### Third change (OSD-340 rows)
- The OSD-340 first reads are 7 bases long (the minimal-length stub at the head of these exome files), so the "contained" measure (needs length >= 20) is zero for every pair. The verdict rule now uses max(exact, contained). The raw table keeps both columns. Because 7-mers are weak evidence, for OSD-340 identity is judged on the in-order exact share over 4,000 reads against the same share for the unrelated run (0.000 each time).

### Fourth change (species method)
- Reads used for species: first 6,000 R1 reads from a 800 KB Range request (instead of 20,000 from 6 MB). The containment of the read sketch in each assembly sketch is unchanged. For OSD-391 the unit is one NASA run file per strain row.
