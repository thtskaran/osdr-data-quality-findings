# R2-036, Genotype level 'Col-0' instead of 'Wild Type' on 1 of 16 samples, a wild-type control

*Finding R2-036 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-036 |
| Working id (needed only to find the evidence files) | LP15 |
| Studies | [OSD-625](https://osdr.nasa.gov/bio/repo/data/studies/OSD-625) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-625_one_wild_type_control_has_genotype_Col-0.py](../../verification-kit/OSD-625_one_wild_type_control_has_genotype_Col-0.py) |
| Evidence sheets | [LP15.md](../evidence/label-reading/verification_P/claims/LP15.md) |

## What is wrong

OSD-625 has eight wild-type (Col-0) samples and eight elp2-5 mutant samples, half grown in spaceflight and half as ground controls. NASA's Genotype factor gives seven wild-type samples the value 'Wild Type' and one, the ground control with sample accession SRS13753913, the value 'Col-0', so the factor has three levels instead of two. Any grouping by this factor puts SRS13753913 in a group of its own and leaves the wild-type ground-control group one sample short.

## Where

Study OSD-625, sample table s_OSD-625.txt, column 'Factor Value[Genotype]'; 1 of 16 rows: Sample Name SRS13753913, a sample accession (Source Name 'Ground control, Col-0, Roots, replicate 4'). NASA's raw files of OSD-625 are named GLDS-648.

## What NASA's record says

Factor Value[Genotype] is 'Col-0' for SRS13753913, with no Term Source REF or Term Accession Number. The other seven wild-type rows (SRS13753904, SRS13753905, SRS13753912, SRS13753914, SRS13753915, SRS13753916, SRS13753917) have 'Wild Type' with Term Source REF 'NCIT' and Term Accession Number 'http://purl.obolibrary.org/obo/NCIT_C62195', and the eight mutant rows have 'elp2-5'. All 16 rows have Characteristics[ecotype] 'Col-0'.

## What the independent source says

BioSample SAMN29601545 (sample accession SRS13753913, sample name 'GCR4'), read on 19 December 2026 (UTC), gives genotype 'wild type', cultivar 'wild type', ecotype 'Col-0' and description 'Ground Control Col Roots rep4', the same genotype as the other wild-type ground controls (for example SAMN29601544, 'GCR3', genotype 'wild type'). Its ENA run SRR20049390 has the experiment title 'Sequel II sequencing: Ground Control Col Roots rep4'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The archive gives this sample the same genotype as the other seven wild-type samples, and NASA's own Source Name and ecotype columns describe it like them; only NASA's factor value differs.

## What is built on it

No NASA processed table uses this value. NASA holds the raw reads and a raw-read quality report only for this study.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 1 of 16 rows; the archive names the sample 'Ground Control Col Roots rep4', one of four wild-type ground controls. |
| Blind check | A separate run of the tool, asked to compare the genotype factor of each sample with its archive record and not told what we had found, reported the same row (1 of 16) and gave 'Wild Type' as the correct value from BioSample SAMN29601545. |
| Defence review | Stands with a caveat. Col-0 is the wild type, and no NASA processed table is computed from the factor. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and ENA: exactly one sample (SRS13753913) has Genotype 'Col-0', and the wild-type ground group has 3 'Wild Type' members. Finding reproduced. |

## Limits

Col-0 is the wild type of this study, so the value is not false in meaning; the fault is that it is a third factor level for a member of the wild-type group.

## Check it yourself

1. Open s_OSD-625.txt from the OSD-625 metadata archive and list the distinct values of Factor Value[Genotype] (column 6): 'Wild Type' (7 rows), 'elp2-5' (8 rows) and 'Col-0' (1 row, SRS13753913).
2. In NCBI BioSample (www.ncbi.nlm.nih.gov/biosample), open SAMN29601545: genotype 'wild type', description 'Ground Control Col Roots rep4'.

## Correction requested

In s_OSD-625.txt set Factor Value[Genotype] of SRS13753913 from 'Col-0' (with empty Term Source REF and Term Accession Number) to 'Wild Type', with Term Source REF 'NCIT' and Term Accession Number 'http://purl.obolibrary.org/obo/NCIT_C62195' as on the other wild-type rows. No processed table exists to regenerate.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-625_one_wild_type_control_has_genotype_Col-0.py](../../verification-kit/OSD-625_one_wild_type_control_has_genotype_Col-0.py). Evidence sheets: [LP15.md](../evidence/label-reading/verification_P/claims/LP15.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
