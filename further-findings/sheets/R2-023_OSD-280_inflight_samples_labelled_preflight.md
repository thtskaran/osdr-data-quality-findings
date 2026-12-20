# R2-023, Three OSD-280 samples collected 14 days before return are labelled 'pre-flight' instead of 'during flight'

*Finding R2-023 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-023 |
| Working id (needed only to find the evidence files) | LB02 |
| Studies | [OSD-280](https://osdr.nasa.gov/bio/repo/data/studies/OSD-280) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-280_inflight_samples_labelled_preflight.py](../../verification-kit/OSD-280_inflight_samples_labelled_preflight.py) |
| Evidence sheets | [LB02.md](../evidence/label-reading/verification_B/claims/LB02.md), [F2.md](../evidence/label-second-check-x9/claims/F2.md) |

## What is wrong

In the OSD-280 sample table, three saliva samples have the Source Name 'R-14' and the sample collection timepoint '14 days before return', yet their Time factor is 'pre-flight'. The archive records the same three samples as collected in flight on the International Space Station. NASA's table gives the fourth sample with the same Source Name 'R-14' the Time 'during flight'.

## Where

Study OSD-280, sample table s_OSD-280.txt, column 'Factor Value[Time]', 3 of 91 rows: Sample Name SRR8985925 (BioSample SAMN11515304, subject 5), SRR8985945 (SAMN11515313, subject 6) and SRR8985898 (SAMN11515323, subject 7); NASA uses the run accession as the Sample Name. Of the 28 rows that have 'pre-flight', 25 have a Source Name beginning 'L-' and these 3 have 'R-14'.

## What NASA's record says

In s_OSD-280.txt, SRR8985925, SRR8985945 and SRR8985898 each have Source Name 'R-14', 'Factor Value[Time]' 'pre-flight' and 'Parameter Value[Sample Collection Timepoint]' '14 days before return'. SRR8985928 (SAMN11515262, subject 1), also Source Name 'R-14' and '14 days before return', has 'Factor Value[Time]' 'during flight'.

## What the independent source says

The BioSample records SAMN11515304, SAMN11515313, SAMN11515323 and SAMN11515262 each give 'flight_time_ref' 'R-14', 'collection point' 'in' and 'geo loc name' 'USA: International Space Station'. The paper (Urbaniak et al., Microbiome 2020, PMID 32312311, PMC7171750) says that samples were collected '(i) two times pre-flight, at 180 days (L-180) and 90 (L-90) days before launch, (ii) three times during flight, at early (1–2 months on ISS) and mid (2–4 months on ISS), and late (10 days before landing) time points'. The paper does not use the label 'R-14'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

NASA's own Source Name and collection timepoint text for these rows say 14 days before return, which is a time in the mission, not before launch, and the BioSample records of the same samples give collection point 'in' and the International Space Station. The naming rule (L- days before launch, R- days relative to return) is shared by NASA's Source Names and the BioSample attribute 'flight_time_ref'. NASA labels the fourth R-14 sample and the two R-1 samples 'during flight'. A curator could argue that the label is a deliberate choice; we found nothing that says so.

## What is built on it

No NASA processed table uses this value. The processed files of OSD-280 are amplicon count and taxonomy tables per sample, with no group comparison. Anyone grouping the samples by Time puts 3 samples collected in flight into the pre-flight group (28 becomes 25 pre-flight, 22 becomes 25 during flight).

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The three rows carry 'pre-flight' with 'R-14' and '14 days before return', and the archive records collection in flight on the ISS. |
| Second, independent check | Confirmed. A separate run of the tool found the same three rows; two further free-text rows of the same study (samples SRR8985910 and SRR8985976, Source Name 'R+18'), handled separately, are the finding R2-092 of seriousness 3 in section 5. |
| Defence review | Stands with a caveat. The defence review, a separate run of the tool arguing NASA's side, agreed the three rows are 'pre-flight' with their own Source Name 'R-14' and text '14 days before return', found that the fourth R-14 sample is 'during flight', and judged seriousness 1 overstated because no NASA group table exists and the label could be a curator's choice. We keep seriousness 1 because the scale counts a sample recorded in the wrong group or condition, as the three samples are here (recorded 'pre-flight' although the archive says they were collected in flight), whether or not a NASA processed result uses the value. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and BioSample: of the 4 samples with Source Name 'R-14', 3 are 'pre-flight' in NASA's table although the archive says in flight, and 1 is 'during flight'. |

## Limits

No NASA processed table depends on the label. A curator could have chosen 'pre-flight' deliberately, but NASA's table gives the same Source Name 'R-14' two different Time values (three 'pre-flight', one 'during flight'), so no single rule is applied; we found nothing in the record that says the three samples were reassigned to a baseline.

## Check it yourself

1. Open s_OSD-280.txt in study OSD-280 and find Sample Name SRR8985925: Source Name 'R-14', 'Parameter Value[Sample Collection Timepoint]' '14 days before return', 'Factor Value[Time]' 'pre-flight'.
2. Find Sample Name SRR8985928: the same Source Name and timepoint text, 'Factor Value[Time]' 'during flight'.
3. Open BioSample SAMN11515304: 'flight_time_ref' 'R-14', 'collection point' 'in', 'geo loc name' 'USA: International Space Station'.

## Correction requested

In s_OSD-280.txt, column 'Factor Value[Time]': rows Sample Name SRR8985925, SRR8985945 and SRR8985898 (Source Name 'R-14'), present 'pre-flight', requested 'during flight', the value on the fourth 'R-14' row, SRR8985928. No processed table uses the value, so none needs regeneration.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-280_inflight_samples_labelled_preflight.py](../../verification-kit/OSD-280_inflight_samples_labelled_preflight.py). Evidence sheets: [LB02.md](../evidence/label-reading/verification_B/claims/LB02.md), [F2.md](../evidence/label-second-check-x9/claims/F2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
