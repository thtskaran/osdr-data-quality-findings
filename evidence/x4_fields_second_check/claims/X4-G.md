# X4-G. Impossible or inconsistent dates (OSD-26, 193, 195, 263, 296, 542, 751)

## Claim as given
OSD-26 (release 1 Dec 2012, mission that flew in 2015; the mission link, not the date, is wrong); OSD-193 (submission before its mission, same mission text as OSD-26); OSD-195 (submission year 20717); OSD-263, 296, 542, 751 (release before submission).

## What I would see if it were false
Mission and date consistent with the data deposit; releases after submissions or documented as "original release".

## What NASA's record says today (live, 2026-12-18, `osdr.nasa.gov/osdr/data/osd/meta/<n>`, ISA zip identical to local; `checks/g_live.out`)
| OSD | submission | release | other |
|---|---|---|---|
| 26 | 01-Dec-2012 | 01-Dec-2012 | mission SpaceX-5, 01/10/2015-02/11/2015, project Microbial Tracking-1A |
| 193 | 01-Aug-2012 | 01-Mar-2018 | mission SpaceX-5 same dates |
| 195 | 16-Oct-20717 | 17-Oct-2018 | |
| 263 | 19-Jan-2018 | 20-Dec-2017 | |
| 296 | 12-Apr-2023 | 30-Nov-2009 | |
| 542 | 02-Nov-2022 | 08-Oct-2022 | |
| 751 | 08-Apr-2025 | 10-Mar-2025 | mission SpaceX-4 |

## What the original deposit and paper say (`external/verification/x4_fields_second_check/deposit/`)
- OSD-26: data sources PRJNA179105 (spacecraft hardware and cleanrooms; NCBI registered 2012-11-06, ENA first public 2013-05-31) and PRJNA236117 (ISS vacuum cleaner bag; registered 2014-01-22, first public 2014-01-28). The ISS dust data were public a year before SpaceX-5 launched (10 Jan 2015). The date 1 Dec 2012 matches the first BioProject (Nov 2012). So the mission link SpaceX-5 is wrong; the date is the (early) date of one of two deposits, not impossible.
- OSD-193: GEO GSE95582: submitted 1 Mar 2017, public 7 Jun 2019. APEX03-2 did fly on SpaceX CRS-5, launched 10 Jan 2015 (Califar et al. 2020, Front Plant Sci; secondary source). So the mission text is right for 193 and the submission date 01-Aug-2012 is wrong. Same mission text as OSD-26 is therefore coincidence for 193, error for 26.
- OSD-195: GEO GSE104999: submitted 16 Oct 2017, public 16 Mar 2018. "16-Oct-20717" is "16-Oct-2017" with a stray 7 (exact day match).
- OSD-542: GSE103605: submitted 7 Sep 2017, public 18 Oct 2022. NASA release 08-Oct-2022 precedes the GEO public date by 10 days and NASA submission (2 Nov 2022) by 25 days.
- OSD-296: E-MEXP-1957 (EMBO J 2009). Release 30-Nov-2009 is the original public date; submission 12-Apr-2023 is clearly OSDR ingestion.
- OSD-263: GenBank WGS PISD/PISE/PISK/PISJ, Genome Announcements Dec 2017: release 20-Dec-2017 is the original/public date, submission 19-Jan-2018 OSDR ingestion (not retrieved from NCBI in this check: date of GenBank release not verified).
- OSD-751: Cells 14(6):417, MDPI, March 2025 (publication date not retrieved here); release 10-Mar-2025 coincides with the paper, submission 8-Apr-2025 with ingestion.

## Verdict per item
- OSD-26: CONFIRMED IN PART: the mission link is wrong (confirmed from deposit dates); the date is not impossible (explained by the first of two BioProjects) but is only right for the earlier part.
- OSD-193: CONFIRMED IN PART: submission 2012 is wrong (GEO says 2017); the "mission text" is correct, so the claim that it shares OSD-26's error is NOT confirmed.
- OSD-195: CONFIRMED (typo; correct value 16-Oct-2017).
- OSD-263, 296, 751: CONFIRMED IN PART: release < submission is real but has a probable innocent explanation: "release" = date the data were first public elsewhere, "submission" = date submitted to OSDR; the fields are undocumented, so the table looks impossible. Not value errors unless NASA defines release as OSDR release.
- OSD-542: CONFIRMED (release 08-Oct-2022 is before both the OSDR submission and the GEO release; no innocent reading).

## Who appears to be wrong
NASA metadata (26 mission link; 193 submission date; 195 typo; 542 release date). Fields 263/296/751: NASA, for an undocumented convention.

## Correction to request
26: remove or replace Mission Name/Start/End (SpaceX-5) (ISS dust, no mission). 193: Study Submission Date 01-Aug-2012 -> 01-Mar-2017 (GEO submission; or the OSDR submission date if different). 195: 16-Oct-20717 -> 16-Oct-2017. 542: Study Public Release Date to the actual OSDR release (not before 02-Nov-2022; GEO public 18-Oct-2022). 263/296/751: document release date definition or add original-release date field.

## Five-minute check
Open each study page, Study Submission/Release dates; for 195 and 542 open GEO GSE104999 and GSE103605 and read "Submission date" and "Public on".

## Confidence
High for 195, 542, 26 mission link; medium for 193 (APEX03-2 launch date from one secondary source), medium for 263/296/751 explanations.

## Scripts and outputs
`checks/g_live.py/.out`; `deposit/geo_dates.txt`, `deposit/ena_osd26.txt`.
