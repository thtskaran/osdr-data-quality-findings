# V7-F  OSD-26: release date 1 December 2012 earlier than the mission (January-February 2015); scan of all studies for impossible date orders

## Claim as given
The public release date on record for OSD-26 (1 Dec 2012) is earlier than the mission it is attached to (Jan to Feb 2015). Scan all 650 studies for impossible date orders.

## What I would see if it were false
Mission dates before 2012, or a release date later than the mission end; or live record different from my copy.

## What NASA's record says today
Live `https://osdr.nasa.gov/osdr/data/osd/meta/26` (2026-12-18): `submissionDate` 01-Dec-2012, `publicReleaseDate` 01-Dec-2012; comments Mission Name "SpaceX-5", Mission Start "01/10/2015", Mission End "02/11/2015" (US month/day/year: 10 Jan - 11 Feb 2015, which matches the real SpaceX CRS-5 flight dates), Project "ISS Microbial Observatory (Microbial Tracking-1A)", data source PRJNA179105, PRJNA236117. Identical to local `i_*.txt`.
Both dates are the same day (submission = release), the pattern of a placeholder.

## What the original deposit and paper say (NCBI E-utilities, Europe PMC, 2026-12-18)
- BioProject PRJNA179105 (spacecraft hardware and cleanroom surfaces): registered 2012-11-06. BioProject PRJNA236117 (ISS vacuum cleaner bag): registered **2014-01-22**.
- Papers listed in the record: La Duc et al. AEM (PMID 22729532, 2012, spacecraft hardware destined for Mars); Venkateswaran et al. Appl Microbiol Biotechnol (PMID 24695826, first published 2014-04-04, ISS filter debris); Checinska et al. Microbiome (PMID 26502721, 2015-10-27; its abstract describes the ISS vacuum-cleaner-bag dust and JPL cleanrooms).
- Hence the ISS samples in OSD-26 existed and were sequenced before January 2015; they cannot belong to a mission that flew 10 Jan - 11 Feb 2015. The Dec 2012 date is plausible for the 2012 cleanroom BioProject but precedes the registration of the ISS BioProject (Jan 2014), so the release date is wrong for the ISS half of the data as well. Which half is the right one for the date: cannot be told from public data.

## Method
checks/f1_dates.py: for each of 634 ISA investigation files (the other 16 studies have no ISA folder locally; their release dates exist only in catalogue/studies.csv) parse Study Submission Date, Study Public Release Date and Comment[Mission Start]/[Mission End] (formats d-Mon-Y, Mon-d-Y, m/d/Y, 2-digit years, comma-separated multi-missions), flag: release < submission, mission end < start, release < earliest mission start, submission < earliest mission start. Positive control: OSD-26 is flagged. Negative control: ordinary studies (e.g. OSD-714: submission 10-Jun-2022, release 06-May-2024, missions 2016-2020) are not flagged. Parser: no parse failures except two real typos (below).

## Result (date_problems.csv; all flagged rows, local copy = live for 193, 195, 263, 542, 751, 773, 296, 26, checked 2026-12-18)
| study | what | values |
|---|---|---|
| OSD-26 | release and submission before mission start | sub = rel = 01-Dec-2012; mission 01/10/2015 - 02/11/2015 |
| OSD-193 | submission before mission start | sub 01-Aug-2012, rel 01-Mar-2018, mission SpaceX-5 (01/10/2015) |
| OSD-263 | release before submission | sub 19-Jan-2018, rel 20-Dec-2017 |
| OSD-296 | release before submission | sub 12-Apr-2023, rel 30-Nov-2009 (live release epoch 1259539200 = 2009-11-30) |
| OSD-542 | release before submission | sub 02-Nov-2022, rel 08-Oct-2022 |
| OSD-751 | release before submission | sub 08-Apr-2025, rel 10-Mar-2025 (mission SpaceX-4) |
| OSD-195 | typo year | sub "16-Oct-20717" (unparseable) |
| OSD-773 | mission end list has an empty first element | start "09/01/2022, 03/14/2023, 02/19/2022", end ", 04/15/2023, 06/22/2022" (SpaceX-26, 27, NG-17: first end missing) |
| OSD-28 | formatting only | mission end "Sep-11 2009" |
Not found: end before start (other than the OSD-773 list misalignment, an artefact), release in the future (the latest release in the scan is 2026-05-11, before today 2026-12-18).
Informational: 11 studies with submission = release before 2014 (OSD-7, 12, 17, 43, 149, 151, 154, 155, 176, 182, OSD-26).
Scan scope: 634 of 650 studies; the 16 without ISA folder (e.g. OSD-131, 158) not scanned except via the catalogue release date.

## Innocent explanations considered
- Release before submission (263, 296, 542, 751): the "submission" date is probably the date the data were curated into OSDR while the release date is the original public date (GEO 2009 for OSD-296; paper 2009). Not an impossible event in real life, but a field that cannot be both. For OSD-296 the 14-year gap is the clear case.
- OSD-26: a placeholder date plus a wrongly attached mission. The mission dates are not a US/European format confusion: read as 1 Oct 2015 - 2 Nov 2015 they would still be after Dec 2012.

## Verdict
CONFIRMED (OSD-26: release date, and also the mission link, inconsistent; in addition 4 studies with release before submission, 1 typo, 1 submission before mission). 

## Who appears to be wrong
NASA's curation: the mission link of OSD-26 (most likely wrong, because the ISS vacuum-bag data were published in 2014) and the placeholder submission/release date; the other rows are submission-date semantics or typos.

## Correction to request
- OSD-26: Study Public Release Date: cannot be set from public data with certainty. Evidence supports a date no earlier than 2014-01-22 for the ISS BioProject (PRJNA236117) and 2012-11-06 for PRJNA179105; ask the depositor (Venkateswaran lab) / NASA's records for the OSDR release date. Remove or correct the Mission Name/Start/End (SpaceX-5, 01/10/2015 - 02/11/2015) unless the later Microbial Tracking-1 samples are included.
- OSD-193: Study Submission Date 01-Aug-2012 -> correct date (before release 01-Mar-2018 but not before the 2015 mission); the mission link itself is plausible.
- OSD-195: "16-Oct-20717" -> probably 16-Oct-2017 (release 17-Oct-2018 follows; value inferred, ask NASA).
- OSD-263, 296, 542, 751: make Submission Date <= Release Date (use the original submission date, or relabel the field).
- OSD-773: remove the leading empty value in Mission End or supply the missing end date for the first mission.

## Five-minute check
Open https://osdr.nasa.gov/bio/repo/data/studies/OSD-26: release date; compare with the mission shown and with PRJNA236117 on NCBI (registered 22 Jan 2014).

## Confidence
High that the order is impossible as recorded; medium on which field is wrong for OSD-26.

## Scripts and outputs
checks/f1_dates.py/.out, checks/f1_all_dates.csv, date_problems.csv, live/meta_193.json etc.
