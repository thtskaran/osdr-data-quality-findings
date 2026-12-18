# V5-A: OSD-46 and OSD-320 are one experiment entered twice

## Claim as given
OSD-46 and OSD-320 are the same experiment entered twice: same title, description and samples, all 44 arrays identical in their data, one citing the ArrayExpress copy (E-GEOD-61484) and the other the GEO copy (GSE61484). Nothing in either record says so.

## What I would see if it were false
Different GSM ids, or the same ids with different CEL files; processed tables that differ beyond rounding; one record saying "derived from"/"same as" the other.

## What NASA's record says today
Live look 2026-12-18 ~11:03-11:05 UTC (`external/verification/v5_duplicates/live/OSD-46`, `OSD-320`; file lists identical to the 17 Dec manifest: 56 and 57 files, no size or `date_updated` differences; `checks/live_vs_local.out`).
- Title identical: "Gamma radiation and HZE treatment of seedlings in Arabidopsis". Release date identical, 18-Sep-2014. Both cite PMID 25136344 (OSD-46 also cites the 2016 corrigendum PMID 27877191).
- Description: the first ~1,790 characters are identical after ignoring punctuation (checks/a1_records.out); OSD-46's is longer (adds the "overall design" paragraph, 2,512 vs 1,789 characters).
- Data Source Accession: OSD-46 `E-GEOD-61484` (ArrayExpress), OSD-320 `GSE61484` (GEO). OSD-46: Ames, project title, LSDA link, funding in short form, 22 groups (age, dose, duration factors); OSD-320: no project fields, 20 groups.
- Samples: both 44 samples = GSM1506014..GSM1506057. OSD-46 names them "GSM1506014 1" (processed table headers `GSM1506014_1`); OSD-320 "GSM1506014".
- Neither ISA investigation file, live metadata JSON nor the visualization API record (`viz_46.json`, `viz_320.json`) mentions the other study (search for OSD-/GLDS- ids: only own ids). `scan_declared_refs.tsv`: no reference either way.

## What the original deposit says
GEO GSE61484 (public 18 Sep 2014, last update 26 Jun 2019): 44 samples GSM1506014-57, PMIDs 25136344 and 27877191 (`GSE61484_brief.txt`). ArrayExpress E-GEOD-61484 (BioStudies API) has a link `GSE61484` of type GEO, i.e. it is the ArrayExpress import of the same GEO series (`E-GEOD-61484.json`). So both NASA records point at one deposit through its two archive names.

## Method
1. Record comparison (`checks/a1_records.py`).
2. Normalised expression tables compared sample by sample on the shared 22,810 probesets (`a2_tables.py`).
3. Bytes: md5 of the 2 big tables of OSD-46 after removing the `_1` header suffix vs OSD-320 (`a3_bytes.sh`).
4. Raw CEL files: downloaded three from each study from NASA (GSM1506014, 040, 057; OSD-46 .CEL vs OSD-320 .CEL.gz decompressed) and compared md5 (`a4_cel_md5_compare.txt`).
Controls: the method (header-fixed byte comparison) would show a difference if any value differed; negative control = distinct samples within the table have correlation 0.97-0.998 and 0 exactly equal values.

## Result
- 44/44 samples: maximum absolute difference 0.0, Pearson 1.0, 100% of 22,810 values exactly equal; best-match sample is the same GSM for 44/44 (a2_tables.out).
- After deleting the `_1` suffix from the header line, OSD-46's `normalized_expression_probeset` and `normalized_intensities_probe` tables have the same md5 as OSD-320's (2939aff0..., 2d94ae4b...). The size difference (88 bytes = 44 x 2 characters) is exactly the suffixes. The raw-intensities table differs by the same 88 bytes (manifest sizes 263,537,720 vs 263,537,632).
- Raw CEL: md5 identical for 3/3 sampled files (a4).
- Different between the two: pipeline version (v1.0.5 vs v1.0.3), groups/contrasts (22 vs 20), hence `differential_expression` and `contrasts` tables differ; annotation, sample ids, extra metadata.
- NASA's md5sum lists differ (e.g. 87f5ac5... vs 2939aff...) only because of the header suffix.

## Innocent explanations considered
- Intended re-analysis with a different design: the data are the same samples; only the grouping differs. This is possible but the records do not say it.
- Different samples with similar values: excluded; same GSM ids and identical CEL bytes.

## Verdict
CONFIRMED. (Claim said "all 44 arrays identical in their data": true, byte-identical after the header fix. "Same description": true for the common part; OSD-46's is longer.)

## Who appears to be wrong
NASA's curation: the same deposit was imported twice (once via ArrayExpress as OSD-46/GLDS-46, once via GEO as OSD-320/GLDS-320, processed in 2024 with two pipeline versions). The depositors/archives did nothing wrong.

## Correction to request
Keep one as primary (OSD-46 has the richer metadata), and in OSD-320 add a note/related-study field "Same samples and data as OSD-46 (GEO GSE61484 = ArrayExpress E-GEOD-61484)" and the reverse in OSD-46; or mark OSD-320 as superseded. Fields: study description and a structured "related studies" field; also make the Data Source Accession in both read "GSE61484 / E-GEOD-61484". Do not delete (both have DOIs 10.26030/gvz9-3b88 and 10.26030/ks24-9880 and may be cited).

## Five-minute check
Open https://osdr.nasa.gov/bio/repo/data/studies/OSD-46 and OSD-320, compare title, publication, data source accessions (E-GEOD-61484 vs GSE61484) and sample ids in the file list (GSM1506014-57 in both). Download the `normalized_expression_probeset` csv of both, delete `_1` in the header, compare checksums.

## Confidence
High. Nothing further needed.

## Scripts and outputs
checks/a1_records.py/.out, a2_tables.py/.out, a3_bytes.sh/.out, a4_cel_md5_compare.txt, live_vs_local.out; external/verification/v5_duplicates/{live,cel,GSE61484_brief.txt,E-GEOD-61484.json}.
