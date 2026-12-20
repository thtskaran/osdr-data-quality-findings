# Label reading: side-by-side tables of NASA sample records and the original archive records

Prepared 19 December 2026 with Argus (argus.obvix.io). These are tables for runs; they carry no judgement.

## Why
The mechanical archive comparison of the fourth batch matches text tokens and missed two errors a person finds at once (OSD-289, OSD-532): NASA's label for a sample contradicts the original deposit, and nothing in NASA's own tables disagrees. A reader going through NASA's description and the archive's description side by side, row by row, can see such things.

## What is here
| Path | Content |
|---|---|
| `tables/OSD-<n>.csv` | one row per NASA sample that has an archive accession: NASA columns, then archive columns |
| `tables/OSD-<n>.txt` | study header: title, organism, assay types, series accessions, sample counts, factor names with distinct levels, plant yes/no |
| `batch_R1.csv` to `batch_R4.csv` | non-plant reading batches (study, n_rows), about 2,230 rows each |
| `batch_RP.csv` | all plant studies (study, n_rows) |
| `index.csv` (not included) | the list of known findings by id, which the runs were not given: study, organism, is_plant, n_samples_with_archive_record, n_factors, table path, known_cases (ids of findings already recorded: `2:`, `3:`, `4:` = second, third, fourth batch consolidated lists, `rep:` = the report of 42), mentioned_only_in_findings_about_other_studies (sibling studies named in a finding about another study), note |
| `positive_controls_hidden_from_readers.csv` | the planted known cases per batch |
| `scripts/` | all code (`common.py`, `fetch_geo.py`, `fetch_ena.py`, `fetch_biosample.py`, `build_tables.py`, `stats_and_controls.py`, `added_stats.py`) and fetch logs |

The runs were not given `index.csv` or the positive-control file. Each run got one batch (`batch_*.csv` names their studies) and the matching `tables/` files.

## Columns of a table
1. `study`, `sample_name`, `source_name`, `nasa_sample_file` (the sample table the row came from).
2. NASA columns: every `Factor Value[...]` and every `Characteristics[...]` column of the sample table, named exactly as in the ISA file, value with its unit appended (for example `8 week`). Columns that two sample tables of one study do not share are blank in the other.
3. `nasa_parameters`: all `Parameter Value[...]` columns as one cell (dose, duration, habitat, diet...); `nasa_comments`: all `Comment[...]` columns as one cell.
4. `nasa_archive_accessions`: every archive accession NASA lists for that sample, each tagged with where it was found: `sample_table`, `assay_table` (matched to the sample by Sample Name), or `name` (the sample name itself is the accession). `nasa_accessions_without_record` lists any of them for which no archive record was found.
5. `archive_records_found`: which of geo, biosample, ena had a record for the row.
6. `geo_*`: accession, title, source name (and channel 2 for two-colour arrays), organism, characteristics (every `!Sample_characteristics` line, "key: value", joined with ` | `), description lines.
7. `biosample_*`: accession, title, sample name, organism, attributes (every attribute as "key: value", joined with ` | `), description, `biosample_admin_fields` (INSDC and submission bookkeeping, kept apart so the attribute cell reads cleanly), `biosample_found_via` (`listed by NASA`, or `mapped by ENA from the run, experiment or sample NASA lists` where NASA lists only run or experiment accessions).
8. `ena_*`: accessions, mapped sample accession, sample title and alias, experiment title and alias, library name, sample description, organism.
Where NASA lists several records of one archive for a sample, each is prefixed by its accession and joined with ` || `. Archive text is verbatim.

## How they were built
- NASA side: the local ISA copy of 17 December (`data/OSD-<n>/*ISA*/s_*.txt`, `a_*.txt`, `i_Investigation.txt`) read with the fourth batch's `isalib.py`. Accessions were collected from the sample table and from assay-table rows joined by Sample Name (same pattern as the fourth batch: GSM, SAMN, SAMD, SAMEA, SRS, ERS, DRS, SRR, ERR, DRR, SRX, ERX).
- Archive side: raw records of the fourth batch (`<downloaded copy, not redistributed>`: GEO series files, NCBI BioSample XML for SAMN, EBI BioSamples JSON for SAMD and SAMEA, ENA run tables) plus the records fetched now (below). Raw responses of the new fetches: `<downloaded copy, not redistributed>`.
- Plant study: the organism column of the sample table names a plant genus (Arabidopsis, Brassica, Lactuca, Solanum, Raphanus, Triticum, Glycine, Ceratopteris, Marchantia, and others). Algae (Chlamydomonas, Euglena) are counted as not plant. No tabled study mixes plant and non-plant organisms.
- Batches: non-plant studies, row counts as written; seeded shuffle (seed 20261219) then greedy filling of the lightest of four batches; OSD-289 and OSD-532 land in different batches (R1 and R2). Plant studies form batch RP (OSD-416 is its control).

## Coverage (numbers as built)
- 312 studies have a table: 10,208 sample rows, 11,885 distinct archive accessions listed by NASA for them. 266 are non-plant studies (8,917 rows; R1 62 studies 2,230 rows, R2 68 studies 2,229, R3 68 studies 2,228, R4 68 studies 2,230) and 46 are plant studies (1,291 rows).
- Of the 237 studies the fourth-batch audit covered, 236 have a table (OSD-285 does not: its GEO series was matched by title text only, NASA lists no sample accession). 76 studies are new.
- Rows by archive record present: GEO 7,879, BioSample 2,470, ENA 3,162 (rows can have several). Every row has at least one archive record. Three rows also list an accession for which no record exists (2 in OSD-361; 1 in OSD-205, where GEO deleted GSM2152587); they are named in `nasa_accessions_without_record`.
- Not covered: 4 studies have no sample table (OSD-97, 131, 158, 232); 333 studies list no archive accession in their ISA sample or assay tables (so there is nothing to attach a record to); OSD-140 lists 36 GSM, all deleted by GEO staff (2018), so it has no table. Within the 312 tabled studies, 132 samples have no accession listed (not in the tables).
- 4 tabled studies have no Factor Value columns (OSD-28, 39, 132, 306).

## Records fetched for this job (item 3)
Client `research-client/1.0`, at most 3 requests per second (throttled across threads), resumable by file existence.
- GEO: 1,733 sample records requested one by one (GSM listed by NASA, not in the audit's series files); 1,696 returned (37 were deleted by GEO staff and came back as a notice page; OSD-140's 36 and one in OSD-205). Adds 51 studies.
- ENA (portal search API, 50 accessions per request): 1,052 runs (1,051 returned), 1,991 experiments, 180 sample accessions (179 returned), then 2,957 sample records for the BioSample accessions that ENA maps. Adds 39 studies by run and 37 by experiment.
- BioSample: 1,800 records (774 SAMN by NCBI efetch in chunks of 100; 1,026 SAMEA/SAMD/SAMN by EBI BioSamples JSON) for accessions NASA lists (32 in OSD-193) and for the BioSample ENA maps to listed runs or experiments where no GEO record exists. (NCBI efetch is not used for SAMD or SAMEA, where the earlier audit found it returned wrong records.)
- Altogether 119 studies gained at least one NASA-listed record that the audit had not fetched (some of them already had GEO records for part of their samples); 76 of them are studies without any earlier archive table.

## Known gaps
- Archive records exist only where NASA lists a sample-level accession. Studies that cite only a series (GSE, E-MTAB, PRJ) in the investigation file are not matched to samples by name here (333 studies without accession; 2 with GSE: OSD-140, 285; 11 with E-MTAB only; 7 with PRJ only). This includes OSD-61 and others where NASA's sample names carry no accession.
- The GEO text form used is the "brief" view; fields not asked for (protocols, supplementary files) are not in the tables. GEO sample records are as of fetch time (19 December), the NASA copy is that of 17 December.
- ENA experiment and run records give titles and aliases only; for studies listing only SRX or ERX the BioSample record is added where the mapping exists, else only the ENA text is available (37 rows have ENA only; OSD-734 has 962 rows from ENA).
- Two-colour arrays: channel 2 text is appended in square brackets.
- Rows are per NASA sample-table row; a sample name that occurs twice appears twice with the same archive records.
- Units are appended to a value only when a `Unit` column directly follows it.
- Known-case ids in `index.csv` come from entries whose final verdict was confirmed, confirmed in part, or known; unconfirmed leads are not listed. Findings about sibling studies are listed separately.
- Plant detection is by genus list; studies with no usable organism column fall back to a title keyword (stated in each header file).
