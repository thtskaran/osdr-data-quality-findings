# V4-D. Cause: NASA's processing, or read files assigned to the wrong samples?

## Claim as given
The cause is unresolved: either NASA's processing mixed or mis-assigned the libraries, or the read files in the
sequence archive are assigned to the wrong samples.

## What I would see under each explanation
- NASA mixed/merged/shuffled libraries: NASA columns would not match the reads of the archive run they cite, or
  would be duplicates or sums (correlated near 1 across organs, equal library sizes, etc.).
- Archive runs attached to the wrong GEO samples: the reads of a GEO sample would contradict all of that sample's
  descriptions.
- Sample descriptions wrong: the reads and NASA's counts would agree with each other and with one part of the GEO
  description but not another.

## What NASA's record says today
ISA assay file (live, unchanged since 2024-06-26): each sample name lists three runs, e.g. Atha_Ws_root_FLT_Rep1
= GSM2516797 = SRR5305995/96/97 (all 12 listed in checks/c10_file_assignment.out). Merged files
`GLDS-217_rna_seq_Atha_Ws_<label>_<GSM>_R1/R2_raw.fastq.gz`, 2022-03-01. NASA sample labels follow the GEO titles.

## What the original deposit and paper say
- GEO GSE95586, 12 samples, 3 SRA runs each (36 runs, SRP100952 / PRJNA377574). Paper: "12 barcoded RNA-seq
  libraries ... sequenced on three flow cell lanes", so the 3 runs per sample are lanes of one library.
- GEO titles and source descriptions vs characteristics disagree for GSM2516797-802 (V4-B).

## Method
1. File assignment (checks/c10): NASA's run list per sample vs ENA's run table (run -> sample alias); NASA's
   merged-file read totals (NASA raw MultiQC `multiqc_fastqc.txt`, downloaded live) and ISA read depth vs the sum
   of the archive's read counts; file sizes.
2. Reads (checks/c08, c09, c14): first 16 MB of every one of the 36 archive runs and of NASA's 12 merged R1 files
   (NASA: HTTP range on the OSDR download URL; archive: ENA's file server refused range requests with
   403 Forbidden on 2026-12-18 (checks/c08_ena_attempts.txt), so the archive reads were taken from NCBI SRA's own
   FASTQ stream, cut after 16 MB, mate 1 only). ~200,000 reads per archive run, 250,000 per NASA file.
   Exact 25-mer matching against all Ensembl (REST, TAIR10) cDNA isoforms of the 43 panel genes (20 leaf, 16 root,
   7 reference); k-mers shared between classes removed; a read counts for a gene with >= 2 sampled k-mer hits.
   Organ call: LEAF if leaf-panel reads > 20,000 per million and root-panel < 200 per million; ROOT if root-panel
   > 500 per million and leaf-panel < 10,000 per million. (My first, pre-set rule, log2 leaf/root ratio beyond +-2,
   left the root controls "unclear" because root libraries contain photosynthesis reads at roughly the level of root
   markers; the rule above was set from the controls before reading the OSD-217 calls; first-pass output kept in
   checks/c09_out/firstpass_*.)
   Controls: OSD-427 runs SRR7694672, SRR7694684 (Col-0 leaf) and SRR7694719, SRR7694731 (Col-0 root), whose
   organ labels pass the table test (V4-A).
3. Identity of NASA's files: overlap of the first 2,000 read sequences of each NASA R1 file with the first 2,000
   mate-1 sequences of each of the 36 runs.
4. Processing-fault tests from the tables (checks/c01, c03): column order vs sample table, library sizes, column
   correlations, one-to-one match to the authors' samples.

## Result
File assignment (c10): for all 12 samples NASA's three runs = ENA's three runs for that GSM; NASA's merged read
total = ENA sum = ISA read depth exactly (e.g. GSM2516797: 52,012,574). Merged-file sizes are 0.04-0.06 % below
the sum of ENA's gzip sizes (recompression), except GSM2516802 (+30 % R1, +45 % R2) because ENA's files for
SRR5306010 and SRR5306012 are unusually compact (39 bytes per read vs ~61 for every other run) with identical read
and base counts: an ENA re-encoding of those two runs, not a content difference. NASA publishes no checksums for
its raw merged files (its md5 list covers processed files only), so checksums cannot be compared.

Reads (c09_out/all.tsv, c14_read_summary.out):
| GSM (NASA label)                | 3 archive runs          | NASA R1 head | leaf-panel / root-panel reads per M | call |
|---------------------------------|-------------------------|--------------|-------------------------------------|------|
| 2516794-796 (root GC)           | ROOT x 9                | ROOT x 3     | 911-1,192 / 926-1,118               | ROOT |
| 2516797-799 (**root FLT**)      | LEAF x 9                | LEAF x 3     | 103,017-109,424 / 35-81             | LEAF |
| 2516800-802 (**leaf GC**)       | ROOT x 9                | ROOT x 3     | 1,103-2,319 / 860-1,103             | ROOT |
| 2516803-805 (leaf FLT)          | LEAF x 9                | LEAF x 3     | 77,836-102,653 / 35-88              | LEAF |
Controls: 4/4 correct (leaf 90,063-108,042 / 60-65; root 938-1,503 / 943-964). Error rate on controls 0/4; all
48 OSD-217 files fall far inside one class (no file between 2,400 and 77,000 leaf reads per M).
- Read calls agree with GEO's "material type" for 48/48 files and with the GEO title organ for 24/48.
- The three lanes of every sample agree; no run is a duplicate of another: across all 630 pairs of the 36 runs,
  the first 2,000 read sequences share at most 18 sequences (median 3), i.e. only common high-abundance
  transcripts (checks/c15_run_duplicates.out). (Profiles of the three lanes of one library are near-identical,
  as expected for one library split over three lanes.)
- Each NASA merged R1 file begins with the first archive run of its own GSM (1,969-1,992 of the first 2,000
  sequences identical to that run's first 2,000; <= 18 with any other run). NASA's merged totals equal the sum of
  the three runs, so the merge is complete and in archive order.

Processing-fault tests (c01, c03): columns in sample-table order; library sizes 28.9-40.4 M distinct per column;
replicate correlations 0.98-0.995 within the true groups; each NASA column matches exactly one of the authors'
12 samples (r 0.983-0.988). No merged sample, no summing across organ, no column shuffle, no technical re-runs of
one pool, no annotation fault (photosynthesis and root genes behave correctly within the true groups).

Flight/ground identity of the two relabelled blocks (brief item 3): no expression marker reports flight status
independently. It rests on (a) the authors' own sample labels (X02/04/06 = GC1-3.LEAF, X07/09/11 = FT1-3.ROOT;
V4-B), and (b) the design: GSM2516794-796 are ground-control roots and GSM2516803-805 flight leaves by every
source (title, source name, material type, reads, authors), and the paper has 3 replicates per organ x condition,
so the other root block must be flight and the other leaf block ground control. An external check against OSD-427
flight responses (c11) gave positive correlations under this assignment (Spearman +0.24 leaf, +0.25 root) but
replicate-vs-replicate differences within blocks correlate with the same signature from -0.43 to +0.26, so it is
not informative and is not used. NASA's DE grouping matches its sample table (all four Group.Mean columns = means
of the sample-table columns; c05).

## Innocent explanations considered
- NASA deliberately followed the depositor's titles (documented convention): it did, but the titles contradict
  the same records' material-type field, which NASA's curation could have caught; the result is still wrong.
- Index/barcode swap at sequencing: would not produce a clean block-of-three exchange consistent with the
  authors' own columns; the authors' analysis (and the paper) used the correct identities.
- WGBS sister series (GSE95594) has the same title/characteristics conflict for GSM2517005-010; there the reads
  follow the titles (C12/NEW-2), so the organ labels NASA carries for the bisulfite samples are right. This shows
  the GEO characteristics were filled by a fixed pattern, and that the RNA-seq titles, not the reads, are wrong.

## Verdict
RESOLVED; the claim's two candidate causes are both NOT CONFIRMED. The read files are distinct, correctly
attached to their GEO samples, and correctly merged and processed by NASA. The fault is the sample annotation:
GEO titles and source names of GSM2516797-799 and GSM2516800-802 (and therefore NASA's sample names, Organism Part
and Spaceflight factor values, sample table and DE groups) exchange "Spaceflight, Root" with "Ground Control,
Leaf". Correct identities:
- GSM2516797, 798, 799 (SRR5305995-SRR5306003) = Ground Control, Leaf Rep. 1, 2, 3 (authors' X02, X04, X06)
- GSM2516800, 801, 802 (SRR5306004-SRR5306012) = Spaceflight, Root Rep. 1, 2, 3 (authors' X07, X09, X11)

## Who appears to be wrong
The depositing laboratory's GEO sample titles/source descriptions (original deposit), copied by NASA's metadata
record; NASA's processed tables inherit the labels. NASA's processing is not at fault.

## Correction to request
To NASA (OSD-217 / GLDS-217):
1. `s_OSD-217.txt` and the RNA-seq assay file: for Sample Names Atha_Ws_root_FLT_Rep1/2/3 (GSM2516797/798/799) set
   Factor Value[Organism Part] = leaf, Factor Value[Spaceflight] = Ground Control, Material Type = leaf, growth
   environment = ISSES, Sample name notes = "Ground Control, Leaf Rep. 1/2/3"; rename to Atha_Ws_leaf_GC_Rep1/2/3.
   For Atha_Ws_leaf_GC_Rep1/2/3 (GSM2516800/801/802): Organism Part = root, Spaceflight = Space Flight, Material
   Type = root, growth environment = ISS, notes "Spaceflight, Root Rep. 1/2/3"; rename to Atha_Ws_root_FLT_Rep1/2/3.
   (Hardware, light and age are identical for all samples and need no change.)
2. Rename the per-sample files (raw/trimmed FASTQ, BAM, RSEM `.genes/.isoforms.results`, trimming reports, FastQC)
   accordingly, keeping the GSM in each name, and rerun the DE step (or simply relabel the count columns and rerun
   DESeq2): `GLDS-217_rna_seq_SampleTable.csv`, `_contrasts.csv`, `_Unnormalized_Counts.csv`,
   `_Normalized_Counts.csv` column names, `_differential_expression.csv`. No realignment is needed.
3. Meanwhile, a notice on the study page; users should not use the flight-vs-ground contrasts of the current DE
   table (they are root-vs-leaf). The count tables are usable if the six columns are relabelled as above.
To the depositing laboratory / GEO: correct the titles and source_name of GSM2516797-802 (and BioSamples
SAMN06468121/119/117 and SAMN06468115/112/110); also correct "material type"/"organism part" of the bisulfite
samples GSM2517005-010 (NEW-2). The University of Florida laboratory (Paul / Ferl) can confirm.

## Five-minute check
1. GEO GSM2516797: title "Spaceflight, Root Rep. 1", characteristics "material type: Leaves".
2. NASA `GLDS-217_rna_seq_Unnormalized_Counts.csv`, row AT1G67090 (Rubisco small subunit): column
   Atha_Ws_root_FLT_Rep1 = 603,499 (leaf level), Atha_Ws_leaf_GC_Rep1 = 5,862 (root level).
3. NASA's own author file `..._ROOTFT.vs.ROOTGC_diff_exp.xlsx` names its columns X02_GC1.LEAF etc.; the values of
   any gene in X02/X04/X06 match NASA's "root_FLT" columns, and X07/X09/X11 match NASA's "leaf_GC" columns.

## Confidence
High for the organ identities (reads, counts, authors, GEO material type all agree). High-medium for the
flight/ground identities of the two exchanged blocks (authors' labels plus the balanced design; no independent
flight marker); the depositing laboratory could confirm from its sample sheet.

## Scripts and outputs
checks/c08_fetch_read_heads.sh, c08_fetch_log.tsv, c08_ena_attempts.txt; c09_kmer_organ.py, c09_out/all.tsv,
all.log, firstpass_*; c10_file_assignment.py/.out; c11_flight_direction.py/.out (not used for the verdict);
c14_read_summary.py/.out; c15_run_duplicates.py/.out; external/verification/v4_plant_root_leaf/{reads,ena,ensembl,nasa_live}/
