# R2-034, Row SRR11948415 is named 'Thermus amyloliquefaciens', the archive says Bacillus; one 'Source Name' repeats

*Finding R2-034 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-034 |
| Working id (needed only to find the evidence files) | LA07 |
| Studies | [OSD-303](https://osdr.nasa.gov/bio/repo/data/studies/OSD-303) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-303_wrong_taxon_and_duplicate_source_name.py](../../verification-kit/OSD-303_wrong_taxon_and_duplicate_source_name.py) |
| Evidence sheets | [LA07.md](../evidence/label-reading/verification_A/claims/LA07.md) |

## What is wrong

One of 30 isolates carries the organism 'Thermus amyloliquefaciens' in NASA's sample table, while the archive records the isolate as Bacillus amyloliquefaciens, as NASA's table does for the 8 other amyloliquefaciens rows. A taxon named 'Thermus amyloliquefaciens' exists in NCBI Taxonomy (taxon identifier 1449080), so the problem is that it is the wrong organism for this isolate, not that the name is invalid. A second, smaller fault: the 'Source Name' 'WGS of ISS Bacillus : IIF7SW-P1' is used by two rows, SRR11948398 and SRR11948426, although SRR11948398 is strain 'IIF7SG-B4'.

## Where

Study OSD-303, sample table s_OSD-303.txt (sample name is the run accession). Organism: column 'Characteristics[Organism]', 1 of 30 rows, SRR11948415 (strain 'IIF7SW-P5'). Source Name: column 'Source Name', 2 of 30 rows share one value, SRR11948398 and SRR11948426; the fault belongs to SRR11948398.

## What NASA's record says

SRR11948415: 'Characteristics[Organism]' is 'Thermus amyloliquefaciens'; 'Characteristics[Strain]' and 'Factor Value[Strain]' are 'IIF7SW-P5'. SRR11948398: 'Source Name' is 'WGS of ISS Bacillus : IIF7SW-P1' (as written, with two spaces after 'of'), while 'Characteristics[Strain]' and 'Factor Value[Strain]' are 'IIF7SG-B4'. SRR11948426 also has 'Source Name' 'WGS of ISS Bacillus : IIF7SW-P1' and strain 'IIF7SW-P1'. The other 8 amyloliquefaciens rows say 'Bacillus amyloliquefaciens'.

## What the independent source says

ENA run records and BioSample, read on 20 December 2026 (UTC): SRR11948415 is BioSample SAMN15163228, scientific name 'Bacillus amyloliquefaciens', strain 'IIF7SW-P5'. SRR11948398 is SAMN15163236, scientific name 'Bacillus thuringiensis', strain 'IIF7SG-B4'. SRR11948426 is SAMN15163227, scientific name 'Bacillus amyloliquefaciens', strain 'IIF7SW-P1'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** Independently of the archive, NASA's own table gives 'Bacillus amyloliquefaciens' to the 8 other amyloliquefaciens rows (for example the isolates IIF7SW-P1 to IIF7SW-P4 of the same series) and, in its own strain columns, 'IIF7SG-B4' to SRR11948398, in agreement with the archive.

## How we know

The strain 'IIF7SW-P5' of SRR11948415 is the one ENA lists as Bacillus amyloliquefaciens, and NASA's other amyloliquefaciens rows say Bacillus. For SRR11948398, NASA's own strain columns say 'IIF7SG-B4', so only the 'Source Name' disagrees with them.

## What is built on it

No NASA processed table uses this value. The study holds assemblies and raw files, with no group table. A filter on organism would miss this isolate among the Bacillus amyloliquefaciens isolates.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed against ENA and BioSample for both rows. |
| Blind check | Confirmed by a blind check (a separate run of the tool that was not told our finding), which agreed on both points. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: exactly one row says 'Thermus amyloliquefaciens' where ENA says 'Bacillus amyloliquefaciens', exactly one 'Source Name' is used twice, and ENA gives SRR11948398 the strain 'IIF7SG-B4'. The check also found that a taxon named 'Thermus amyloliquefaciens' exists in NCBI Taxonomy. |

## Limits

The 'Source Name' duplication is a smaller fault than the organism name. For SRR11948398 we do not know which of 'Source Name' or the strain columns the laboratory intended, but ENA agrees with the strain columns.

## Check it yourself

1. In study OSD-303 open s_OSD-303.txt and filter 'Characteristics[Organism]' for 'Thermus': one row, 'SRR11948415' (strain 'IIF7SW-P5').
2. On ENA open run SRR11948415: scientific name 'Bacillus amyloliquefaciens', strain 'IIF7SW-P5'.
3. In s_OSD-303.txt filter 'Source Name' for 'IIF7SW-P1': two rows, 'SRR11948398' (strain 'IIF7SG-B4') and 'SRR11948426' (strain 'IIF7SW-P1').

## Correction requested

In s_OSD-303.txt, rows keyed by 'Sample Name'. Row SRR11948415, column 'Characteristics[Organism]': present 'Thermus amyloliquefaciens', requested 'Bacillus amyloliquefaciens'. Row SRR11948398, column 'Source Name': present 'WGS of ISS Bacillus : IIF7SW-P1' (two spaces after 'of'), requested 'WGS of ISS Bacillus : IIF7SG-B4', the pattern of the other 29 rows. No processed table needs regenerating.

## Open for the depositing laboratory

Confirmation by the depositors that run SRR11948398 is strain 'IIF7SG-B4', as ENA and NASA's strain columns give, and not 'IIF7SW-P1', which NASA's 'Source Name' gives. The correction of the organism of SRR11948415 does not depend on it.

## Script and evidence

Script on the live record: [OSD-303_wrong_taxon_and_duplicate_source_name.py](../../verification-kit/OSD-303_wrong_taxon_and_duplicate_source_name.py). Evidence sheets: [LA07.md](../evidence/label-reading/verification_A/claims/LA07.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
