# Fourth batch: repository-wide audit for attachment errors of the OSD-3 kind

Written 19 December 2026 with Argus (argus.obvix.io), under the written protocol (`how-it-was-tested/PROTOCOL.md`). All 650 studies were read from the local copy of 17 December; every confirmed hit was re-fetched live from osdr.nasa.gov on 19 December (client research-client/1.0): the ISA files and run sheets are identical to the local copy.

## What was run (scripts and per-study tables in `checks/`)

| Check | Script | Studies it could be applied to | Embedded accessions / hits |
|---|---|---|---|
| A accessions and sample keys, sample table against assay table | checkA.py | 646 studies with an assay table (650 total; 4 have none); 313 carry at least one accession (GSM, SAMN, SAMD, SAMEA, ERS, SRS, SRR, ERR, DRR, SRX...) in either table; 276 have an accession of the same family on both sides (8,614 rows compared); 549 studies had sample keys (source names, lab codes) checkable | 5 studies disagree by accession (47 rows: OSD-3, 29, 288, 361, 793); 8 by sample key (42 rows: OSD-3, 29, 36, 61, 137, 572, 683, 970); foreign-accession extras in 5 (OSD-157, 205, 434, 455, 457) |
| B sample name against file-name tokens | checkB.py | 618 studies with file names; 373 with at least 3 testable rows | 61 studies with any mismatch, 37 with half or more; nearly all conventions (section "False alarms") |
| C run sheet against ISA | checkC.py (+ labelfree) | 269 run sheets in 259 studies (7,347 rows). 16 run sheets (10 studies) use renamed sample names and cannot be joined row by row (525 rows; limitation) | source name 4 studies, files 2 (OSD-418, 719; both known), factor values 6 (OSD-223 convention, 245 known, 253 convention, 272, 296, 331 convention) |
| D processed tables against ISA | checkD.py | 231 SampleTables in 222 studies; 1,008 processed tables (counts, VST, RSEM, STAR, normalised, differential expression) read by header only | 23 SampleTables with a column set that differs (all technical-replicate columns, tables of other design, or naming conventions); 3 studies with a group missing an ISA factor value (OSD-214 wording, 245 known, 272); contrasts: only multi-table studies (157, 936) falsely |
| E order artefacts | checkE.py | 842 assay files with at least 5 rows (612 studies) | 39 files flagged; only OSD-3, 29, 288 carry a source-versus-assay accession order below 0.9; the rest are reversed row order with correct attachment or naming conventions |
| F duplicates | checkF.py | 650; 372 studies have md5 lists | 107 studies with one raw file on several samples (bundled archives, two-colour arrays, pooled runs), 19 with one accession on several samples, 32 with an animal tag across groups (all conventions or tissues from one animal), 6 studies with identical checksums under different names (processed rRNA-removed copies equal to the unfiltered tables: not an error) |
| Archive comparison, GEO | archive_compare.py (fetch_archives.py) | 197 GEO series fetched (all linked to a study), 6,412 archive accessions in 237 studies, 5,124 informative (best fit score at least 0.15). This covers all studies with an archive record, not only a random 30 | see below |
| Archive comparison, BioSample (NCBI for SAMN; EBI BioSamples for SAMD and SAMEA, because NCBI efetch returned wrong records for SAMD) | same | 25 studies with sample-table BioSample accessions | OSD-288, OSD-289 |
| ENA run to sample mapping | ena_map.py | 14 studies whose sample table has experiment or sample accessions and assay table has runs (506 rows) | OSD-391 (46 rows) |
| Read counts, NASA QC against archive | readcount_check.py | 50 studies, 1,307 samples with GEO and QC tables | 1,272 equal their own archive run; 29 equal another sample's run (OSD-720: 6 visible, OSD-825: 10, OSD-871: 13); 6 equal neither |
| OSD-720 specific | osd720.py | 60 samples | 8 rows |
| Label-free | labelfree1-3.py | OSD-455, 900, 719, 61, 29 | see claims |
| Live check | live_check.py | 24 studies | no change since 17 Dec |

## Result

18 new findings (A02 to A18 plus the positive control A01 which is known): see `register.csv`, `verdicts.csv` and `claims/`. Tier 1: OSD-61, 29, 720, 871 (and OSD-3 known). Positive controls: OSD-3 found by checks A, E and the archive comparison (18 of 18 rows); OSD-289 and OSD-532 found only by reading the archive records (automated archive text comparison flags 3 of the 6 samples of OSD-289 and none of OSD-532). Known items re-found by the checks: OSD-719, 418, 970, 245, 205.

## False alarms (kinds)
1. Raw-file names renamed by NASA against the assay table's original names (about 830 rows in 45 run sheets).
2. Factor values written with units in run sheets and without in ISA; "NA" for "Not Applicable".
3. Sample tables listing accessions for one library type and assay tables for another (OSD-793: targeted RNA-seq against RRBS).
4. Placeholder accessions (OSD-361).
5. Two-colour arrays sharing one file; pooled runs and bundled archives shared by many samples.
6. SRX ascending against SRR descending (OSD-356) when ENA agrees.
7. Sample names that are bare accessions: the archive text comparison is uninformative (flags in OSD-1012, 722, 350, 972, 354, 990, 73, 136, 428, 993, 228, 519, 71, 295 were not followed up as errors; they come from sparse NASA names, not contradictions).
8. Replicate numbering restarting per group (OSD-37), animal tags used for several tissues.
9. Technical-replicate columns kept in RSEM tables but not in SampleTables.
10. Processed rRNA-removed tables identical to unfiltered ones.

## What could not be done
- OSD-61: no archive record, no label-free test that separates groups. OSD-871: single archive signal (read counts) plus GEO titles; run-level ENA check not done.
- Run-sheet rows of 10 studies with renamed sample names were not joined.
- Check B and the archive comparison are text-token methods and miss exchanges between samples with similar descriptions; check A's lab-code part depends on codes that occur in both tables.
- Studies without any embedded accession (337) can be caught only by checks B, C, D, E, F.
- No PDF or processed-table values were opened beyond the label-free tests listed.
