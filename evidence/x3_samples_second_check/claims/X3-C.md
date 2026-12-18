# X3-C  OSD-44: assay table carries GSM360120-GSM360131, which belong to the nematode study OSD-40

## Claim as given
OSD-44's assay table lists original sample numbers GSM360120 to GSM360131, which belong to a nematode worm study (OSD-40), not to this study. Establish what the numbers refer to in the original archive, what OSD-44's samples really are, and whether the data files attached to OSD-44 are the right ones.

## What I would see if it were false
- GEO GSM360120-131 would be Arabidopsis (BRIC-16) arrays, i.e. OSD-44's own samples under a second accession; or ArrayExpress E-MTAB-3011 would itself use these numbers.
- OSD-40's table would not contain the same numbers.

## What NASA's record says today
- Live `https://osdr.nasa.gov/osdr/data/osd/meta/44` and `/files/44`, read 2026-12-18 ~13:10 UTC (`external/.../live/meta44.json`, `files44.json`); ISA zip date_updated 2024-08-05; identical to the local copy.
- Assay table `a_OSD-44_transcription-profiling_dna-microarray_affymetrix.txt`: for each of the 12 samples the columns Extract Name ("GSM360125 extract 1"), Labeled Extract Name ("GSM360125 LE 1"), Hybridization Assay Name ("GSM360125") and Scan Name ("GSM360125") hold a number from GSM360120-GSM360131 (WT GC Rep1-3 = 360125, 126, 127; WT FLT = 360120, 121, 124; act2-3 GC = 360128, 129, 130; act2-3 FLT = 360122, 360123, 360131). The "Original Submitted Sample Name" column holds "Sample 1".."Sample 12". The numbers are not used by the processing: `GLDS-44_array_microarray_v0_runsheet.csv` points to the CEL files by their original names.
- OSD-40 (C. elegans temperature series, source E-GEOD-14475) has exactly the numbers GSM360120-131 in the same columns (Sample Names "C.elegans_Temperature 10 degrees_1" ... "25 degrees_3").

## What the original deposit and paper say
- GEO `GSM360120`, `GSM360125`, `GSM360131` (`external/.../x44/`): "C.elegans_Temperature 10 degrees_1", "15 degrees_3", "25 degrees_3"; organism Caenorhabditis elegans N2; platform GPL7727; series GSE14475; submitted Jan 2009. Nothing to do with Arabidopsis.
- OSD-44's real source is ArrayExpress E-MTAB-3011 (BioStudies API; SDRF fetched `x44/sdrf.txt`): 12 samples named "Sample 1"-"Sample 12", Arabidopsis thaliana, 2-week etiolated seedlings, genotype wild type or act2-3, growth condition ground or microgravity, Affymetrix ATH1 (A-AFFY-2), raw files `2_Ground_WT_Col_2_052510.CEL` ... `16_Flight_Act2_4_052710.CEL`. No GSM accessions anywhere in that record (the ArrayExpress record has no GEO counterpart). Paper: Kwon et al. 2015 Am J Bot (PMID 25587145), BRIC-16, STS-131.

## Method
1. Read GEO text records for GSM360120/125/131 and the OSD-40 and OSD-44 ISA tables.
2. Download ArrayExpress E-MTAB-3011.raw.1.zip and the 12 CEL files NASA serves for OSD-44; md5 of each (`checks/c1_osd44_cel_md5.sh`).
3. Check the genotype and treatment of each array against the data: expression of ACT2 (AT3G18780) must collapse in act2-3 mutants (`checks/c2_osd44_genotype_check.py`).
4. Compare "Source Name" numbering of each CEL between the ArrayExpress SDRF and NASA's runsheet (`checks/c3_osd44_source_names.out`).
- Controls: ACT2 knock-out is a built-in positive control for genotype; md5 identity is exact.

## Result
- The 12 identifiers GSM360120-131 are C. elegans temperature-series samples of GSE14475, which are legitimately the samples of OSD-40 (verified in OSD-40's ISA). OSD-44's own samples are 12 Arabidopsis ATH1 arrays from E-MTAB-3011; the original archive has no GSM numbers for them. The numbers in OSD-44's assay table come from neither archive record: they are a copy of OSD-40's identifiers (same set of 12 numbers, same column pattern).
- Data files: all 12 CEL files on NASA for OSD-44 are byte-identical (md5 equal, sizes equal) to the ones in ArrayExpress E-MTAB-3011.raw.1.zip. (`checks/c1_osd44_cel_md5.out`: 12 SAME.) The processed tables (`GLDS-44_array_*`) are keyed on the right sample names.
- Content check: ACT2 probe set log2 expression 12.8-13.6 in the six WT arrays and 5.3-5.9 in the six act2-3 arrays: genotype labels correct. CEL file names carry Flight/Ground and WT/Act2 and match NASA's factor values for 12/12 arrays.
- Minor, NEW in this sheet: within each of the four groups the "Sample N" numbers in NASA's runsheet/ISA are permuted relative to ArrayExpress for 9 of 12 arrays (e.g. NASA "Sample 1" = file 4_Ground_WT_Col_4, ArrayExpress "Sample 3" = that file). Group (genotype x treatment) is always right; only the replicate numbering of "Sample N" differs. Harmless for analysis, but "Original Submitted Sample Name" is therefore not the original name. (`checks/c3_osd44_source_names.out`)

## Innocent explanations considered
- OSD-44's arrays also carry GEO numbers GSM360120-31 (dual deposit): no, GEO says C. elegans; E-MTAB-3011 uses "Sample N".
- A coincidence of numbering: no, exactly the same 12 consecutive numbers as OSD-40 (each used once), though assigned to OSD-44's samples in a scrambled order.
- A GeneLab template convention for placeholder names: possible origin (curator started from the OSD-40 template), but the result is a wrong identifier in a field that claims to hold the original accession.

## Verdict
CONFIRMED for the metadata (OSD-44 assay table carries OSD-40's identifiers). NOT an error in the data: the attached CEL files and processed tables are the right ones (12/12 md5 identical to the original archive; genotypes correct).

## Who appears to be wrong
NASA's metadata record (the ISA assay table), through curation or template copy; not the depositor, not the data.

## Correction to request
In `a_OSD-44_transcription-profiling_dna-microarray_affymetrix.txt` replace Extract Name, Labeled Extract Name, Hybridization Assay Name and Scan Name values "GSM360xxx ..." by the ArrayExpress names ("Sample N", "Sample N:biotin", e.g. "2_Ground_WT_Col_2_052510"). Optionally restore the ArrayExpress numbering of "Sample N" in the sample table.

## Five-minute check
1. Open the assay table of OSD-44 (ISA zip, `a_OSD-44_...affymetrix.txt`): "GSM360125" in the Hybridization Assay Name column.
2. Open `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM360125`: "C.elegans_Temperature 15 degrees_3".
3. Open `https://www.ebi.ac.uk/biostudies/studies/E-MTAB-3011` (12 samples "Sample 1-12", Arabidopsis).

## Confidence
High for the metadata fault; high for the data being right (checksums).

## Scripts and outputs
`checks/c1_osd44_cel_md5.sh/.out`, `c2_osd44_genotype_check.py/.out`, `c3_osd44_source_names.out`; downloads `external/verification/x3_samples_second_check/x44/` (E-MTAB-3011 SDRF, raw zip, NASA CELs).
