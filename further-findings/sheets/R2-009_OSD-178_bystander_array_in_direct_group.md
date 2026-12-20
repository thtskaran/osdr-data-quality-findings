# R2-009, Bystander array GSM526647 is recorded as directly irradiated, giving groups of 5 and 3

*Finding R2-009 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-009 |
| Working id (needed only to find the evidence files) | LB05 |
| Studies | [OSD-178](https://osdr.nasa.gov/bio/repo/data/studies/OSD-178) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-178_bystander_array_in_direct_group.py](../../verification-kit/OSD-178_bystander_array_in_direct_group.py) |
| Evidence sheets | [LB05.md](../evidence/label-reading/verification_B/claims/LB05.md), [F5.md](../evidence/label-second-check-x9/claims/F5.md) |

## What is wrong

In the OSD-178 sample table, array GSM526647 is recorded as 'directly irradiated (outer dish)' at 4 hours. The depositors' record in the Gene Expression Omnibus (GEO) and the ArrayExpress record of the same array both say bystander. As a result NASA's 4-hour groups hold 5 directly irradiated arrays and 3 bystander arrays, while every other irradiated group in the study holds 4.

## Where

Study OSD-178, sample table s_OSD-178.txt, 1 of 72 rows (Sample Name GSM526647, Source Name 'GSM526647 1'), three fields of the row: 'Factor Value[Radiation Distance]', 'Parameter Value[ionizing radiation categorized by source]' and 'Comment [Sample_description]'. The same value is in the run sheet GLDS-178_array_microarray_v0_runsheet.csv (column 'Factor Value[Radiation Distance]') and in the SampleTable file GLDS-178_array_SampleTable_GLmicroarray.csv (column 'group').

## What NASA's record says

In s_OSD-178.txt, GSM526647 has 'Factor Value[Ionizing Radiation]' 'He-4 ion radiation', 'Factor Value[Radiation Distance]' 'directly irradiated (outer dish)' and a time of 4 hour. In GLDS-178_array_SampleTable_GLmicroarray.csv its group is '(He-4 ion radiation & directly irradiated (outer dish) & 4 hour)', together with GSM526642, GSM526643, GSM526644 and GSM526645. The group '(He-4 ion radiation & bystander (inner dish) & 4 hour)' has only GSM526646, GSM526648 and GSM526649.

## What the independent source says

GEO sample GSM526647 (series GSE21059) has the title 'IMR90 4 h bystander rep2', the source name 'Lung fibroblast, bystander, 4.0 hr, rep2' and the characteristic 'treatment: bystander'. The ArrayExpress record E-GEOD-21059 (sample table) gives the same sample the source name 'Lung fibroblast, bystander, 4.0 hr, rep2' and 'Characteristics[treatment]' 'bystander'. In the GEO numbering the 4-hour alpha-particle samples are GSM526642 to GSM526645 ('4 h alpha rep1' to 'rep4') and the 4-hour bystander samples are GSM526646 to GSM526649 ('4 h bystander rep1' to 'rep4'). Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** A p53-response gene score fixed in advance places GSM526647 with the non-directly-irradiated 4-hour arrays (score -0.42, against 1.01 to 1.51 for the four undisputed directly irradiated arrays; area under the curve 1.00 among the 11 undisputed 4-hour arrays); the score cannot separate bystander from sham-irradiated arrays.

## How we know

NASA's row follows the directly irradiated pattern in all three fields above, and it is the only one of the 72 rows that disagrees with the depositors' GEO title, source name and treatment, the ArrayExpress record and the position of the sample in the GEO numbering (GSM526646 to GSM526649 are the bystander samples), which all say bystander. The depositors' records could in principle be the side in error; we found no sign of that.

## What is built on it

A NASA processed result is built on it: GLDS-178_array_SampleTable_GLmicroarray.csv puts GSM526647 in the 4-hour directly irradiated group (5 arrays) and leaves the 4-hour bystander group with 3. In GLDS-178_array_contrasts_GLmicroarray.csv, 66 of the 306 contrasts involve one of these two groups, 2 of them both; the matching columns of GLDS-178_array_differential_expression_GLmicroarray.csv are computed with the wrong membership.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. GSM526647 is the only one of 72 rows whose Radiation Distance differs from the GEO title, source name and treatment. |
| Second, independent check | Confirmed. A separate run of the tool compared all 72 rows with the GEO records and found 1 mismatch, GSM526647; a p53-response gene score for the 4-hour arrays placed it with the non-directly-irradiated arrays. |
| Blind check | Two separate runs of the tool, one asked to compare group sizes with the paper and one asked to compare the time stated in comment fields with the time factor, each reported that GSM526647 is directly irradiated at NASA and bystander in GEO, without being told of our finding. The scoring of the blind check verified this from GEO and s_OSD-178.txt. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, found that every label source it read (the GEO title, source name and treatment and the ArrayExpress record) agrees with the archive and none with NASA's Radiation Distance value, and that its own expression score of 13 p53 target genes also agrees (0.03 for GSM526647 against 0.95 to 1.18 for the four undisputed directly irradiated arrays). |
| Reprocessing with corrected labels | Confirmed. The prediction written beforehand was that GSM526647 scores with the non-directly-irradiated arrays on a score of p53-response genes (14 of the 15 chosen genes were on the array). It scored -0.42, against 1.01 to 1.51 for the four undisputed directly irradiated 4-hour arrays and -1.06 to 0.32 for the seven undisputed non-directly-irradiated 4-hour arrays; direct against not-direct among these 11 undisputed arrays gave an area under the curve of 1.00 (exact permutation P = 0.003). The score cannot separate bystander from sham-irradiated arrays, so it supports 'not directly irradiated', not 'bystander' by itself. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: 1 of 72 rows disagrees (GSM526647, NASA 'directly irradiated (outer dish)', GEO bystander); NASA's 4-hour groups hold 5 and 3, GEO's hold 4 and 4. |

## Limits

The expression score separates directly irradiated from not directly irradiated arrays, not bystander from sham-irradiated arrays, so 'bystander' rests on the GEO and ArrayExpress records.

## Check it yourself

1. Open s_OSD-178.txt in study OSD-178 and find Sample Name GSM526647: 'Factor Value[Radiation Distance]' is 'directly irradiated (outer dish)' and the time is 4.
2. Open GEO sample GSM526647: the title is 'IMR90 4 h bystander rep2' and the characteristic is 'treatment: bystander'.
3. Open GLDS-178_array_SampleTable_GLmicroarray.csv and count the rows in the group '(He-4 ion radiation & directly irradiated (outer dish) & 4 hour)': 5, against 4 in every other directly irradiated group.

## Correction requested

In s_OSD-178.txt, row Sample Name GSM526647 (Source Name 'GSM526647 1'): column 'Factor Value[Radiation Distance]', present 'directly irradiated (outer dish)', requested 'bystander (inner dish)'; column 'Parameter Value[ionizing radiation categorized by source]', present 'particle accelerator' (the following 'Term Accession Number' http://purl.obolibrary.org/obo/RBO_00000121), requested 'bystander effect' (http://purl.obolibrary.org/obo/RBO_010003); column 'Comment [Sample_description]', present 'Gene expression after 0.5 hr in 0.5 Gy alpha-particles irradiated lung fibroblast', requested 'Gene expression after 4 hr in bystander lung fibroblast'. These requested values are the ones the 4-hour bystander rows GSM526646, GSM526648 and GSM526649 already carry. Make the first change also in column 'Factor Value[Radiation Distance]' of GLDS-178_array_microarray_v0_runsheet.csv, and regenerate GLDS-178_array_SampleTable_GLmicroarray.csv, GLDS-178_array_contrasts_GLmicroarray.csv and GLDS-178_array_differential_expression_GLmicroarray.csv so that the 4-hour groups hold 4 and 4 arrays.

## Open for the depositing laboratory

Nothing is needed for the 4-hour group sizes. The only point the depositors alone could confirm is that GSM526647 is a bystander sample and not a sham-irradiated one; its GEO title, source name and treatment, the ArrayExpress record and its place in the accession numbering all say bystander.

## Script and evidence

Script on the live record: [OSD-178_bystander_array_in_direct_group.py](../../verification-kit/OSD-178_bystander_array_in_direct_group.py). Evidence sheets: [LB05.md](../evidence/label-reading/verification_B/claims/LB05.md), [F5.md](../evidence/label-second-check-x9/claims/F5.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
