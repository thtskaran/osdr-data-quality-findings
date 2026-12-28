# R2-033, 'Space Flight' labels all 65 OSD-279 samples, including 4 from Kourou and 13 negative controls

*Finding R2-033 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-033 |
| Working id (needed only to find the evidence files) | LB11 |
| Studies | [OSD-279](https://osdr.nasa.gov/bio/repo/data/studies/OSD-279) |
| Seriousness | 2 |
| Where the error is | Side not determined |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-279_non_station_samples_labelled_space_flight.py](../../verification-kit/OSD-279_non_station_samples_labelled_space_flight.py) |
| Evidence sheets | [LB11.md](../evidence/label-reading/verification_B/claims/LB11.md) |

## What is wrong

'Factor Value[Spaceflight]' is 'Space Flight' for all 65 samples, the only value in the study. Of the 65, 48 are swabs from the space station, 4 are from the Kourou clean room in French Guiana (three swabs and one Kourou negative control, none of which flew) and 13 are laboratory negative controls (extraction, wipe, Amicon and PCR blanks). The factor therefore does not distinguish samples collected on the station from samples that were not. The paper says the Kourou clean room was sampled 'for comparative purposes'. Whether the label is an error for these 17 samples depends on the rule of NASA's Open Science Data Repository (OSDR) for this factor: if the factor gives each sample's condition they are wrong, and if it gives the study's condition they are correct by that rule.

## Where

Study OSD-279, sample table s_OSD-279.txt, column 'Factor Value[Spaceflight]' (with 'Factor Value[Sample Location]'). 65 of 65 rows carry 'Space Flight': 48 station swabs, 4 Kourou rows and 13 negative controls. Kourou rows, 'Sample Name' ERR3294840 ('Factor Value[Sample Location]' 'Korou clean room floor', as written), ERR3294841 ('Korou clean room REPA platform', as written), ERR3294842 ('Korou clean room TAM platform', as written) and ERR3294873 ('Kourou negative control PCR'). The 13 negative controls, by accession and kind: ERR3294866 extraction wipe, ERR3294867 PCR session, ERR3294868 Amicon, ERR3294869 PCR session, ERR3294870 extraction wipe, ERR3294871 Amicon, ERR3294872 extraction wipe, ERR3294900 extraction wipe, ERR3294901 PCR session, ERR3294902 Amicon, ERR3294903 extraction wipe, ERR3294904 Amicon and ERR3294905 extraction wipe (in the column 'Factor Value[Sample Location]' each reads 'Negative Control' followed by the kind and a letter).

## What NASA's record says

'Factor Value[Spaceflight]' is 'Space Flight' in all four rows, and in all 65 rows of the table. NASA spells the location 'Korou' in three rows.

## What the independent source says

BioSample records of the runs (ENA), read on 20 December 2026 (UTC): ERR3294840, ERR3294841, ERR3294842 and ERR3294873 are BioSamples Kourou_1, Kourou_2, Kourou_3 and Kourou_NTC, each with geographic location 'French Guiana', environment (biome) 'clean room' and collection date '2014-03-19'. The paper (Mora et al., Nature Communications 2019, PMC6728350) says: 'For comparative purposes, an ISS-relevant clean room and a therein housed cargo-spacecraft were sampled, namely clean room S5C at the Centre Spatial Guayanais near Kourou in French Guiana with an ATV spacecraft.'

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's own files contradict each other.

## How we know

In NASA's own table the 'Factor Value[Sample Location]' of these four rows names a clean room near Kourou or a Kourou blank, which is not a station location, while 'Factor Value[Spaceflight]' says 'Space Flight'; BioSample (French Guiana, clean room, collection date 2014-03-19) and the paper agree. The study has one level of this factor for all 65 samples, so the value may be an OSDR convention that gives every sample the study's level; if it is, the four rows are correct by that convention. OSDR's rule for this factor decides which applies.

## What is built on it

No NASA processed table uses this value. The processed files of this study are per-sample count and taxonomy tables and none contains a group built on 'Factor Value[Spaceflight]'. A user who selects 'Space Flight' takes the 4 Kourou samples and the 13 negative controls as station samples.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 17 of 65 rows (3 Kourou clean-room swabs, 1 Kourou blank and 13 other negative controls) are labelled 'Space Flight', as are the other 48. Recounted on 20 December 2026 from s_OSD-279.txt: 48 station, 4 Kourou, 13 negative controls. |
| Blind check | Confirmed by a blind check (a separate run of the tool that was not told our finding): all 65 samples carry 'Space Flight', there is no ground group, and the 3 Kourou clean-room samples are ground samples in the wrong condition (ENA: French Guiana, collection date 2014-03-19). The blind check also named the Kourou blank and 13 other negative controls as carrying 'Space Flight' and said they need a not-applicable label, which is a curator's choice. |
| Defence review | Weakened for the 13 negative controls: the factor is study-wide and the controls inherit it, so only the 3 Kourou clean-room swabs and the 1 Kourou blank are clearly not station samples. The finding is stated for the factor as a whole, with the 4 Kourou samples the clearest case and the 13 controls dependent on OSDR's rule. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: the script lists 17 clean-room or negative-control samples labelled 'Space Flight', among them the 3 Kourou clean-room swabs and the Kourou blank; 'Space Flight' is the only level in the study. |

## Limits

Whether the 13 negative controls and the 4 Kourou samples should carry another value depends on OSDR's rule for a single-level factor, which we do not know; a single-level factor may be a convention for laboratory blanks. The Kourou samples are the clearest case because the archive records them as collected in French Guiana.

## Check it yourself

1. In study OSD-279 open s_OSD-279.txt and filter 'Factor Value[Sample Location]' for 'Korou': 3 rows, each with 'Factor Value[Spaceflight]' 'Space Flight'; the row 'Kourou negative control PCR' is a fourth.
2. On ENA open run ERR3294840: BioSample SAMEA5577532, name Kourou_1, geographic location 'French Guiana', environment (biome) 'clean room', collection date '2014-03-19'.

## Correction requested

First we ask NASA's curators to state OSDR's rule for 'Factor Value[Spaceflight]' in the study description: whether it gives each sample's condition or the study's. If it gives each sample's condition: in s_OSD-279.txt, column 'Factor Value[Spaceflight]', rows keyed by 'Sample Name': ERR3294840, ERR3294841, ERR3294842, ERR3294873 and the 13 negative-control rows ERR3294866 to ERR3294872 and ERR3294900 to ERR3294905: present 'Space Flight', requested a value that distinguishes them from the 48 station swabs; the value for each kind is to be confirmed by NASA's curators, because no record we hold names one. If it gives the study's condition, no change is needed and we ask only that the study description state it. No processed table needs regenerating.

## Open for the depositing laboratory

Nothing for the laboratory. The open point is OSDR's rule for 'Factor Value[Spaceflight]': whether it describes the study or each sample.

## Script and evidence

Script on the live record: [OSD-279_non_station_samples_labelled_space_flight.py](../../verification-kit/OSD-279_non_station_samples_labelled_space_flight.py). Evidence sheets: [LB11.md](../evidence/label-reading/verification_B/claims/LB11.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
