# R2-049, One animal tag is '645' in OSD-240 and '646' in OSD-241 for the same mouse

*Finding R2-049 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-049 |
| Working id (needed only to find the evidence files) | N25 |
| Studies | [OSD-240](https://osdr.nasa.gov/bio/repo/data/studies/OSD-240) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-240_241_animal_tag_645_against_646.py](../../verification-kit/OSD-240_241_animal_tag_645_against_646.py) |
| Evidence sheets | [N25.md](../evidence/second-batch/y2/claims/N25.md), [S11.md](../evidence/second-batch/x5/claims/S11.md) |

## What is wrong

OSD-240 and OSD-241 list 19 animals in common, and 18 of them carry the same animal tag in Comment[ALSDA Source Name]. Animal GC1-LAR has '645' in OSD-240 and '646' in OSD-241. NASA's study OSD-417 (titled 'Specific Host Metabolite and Gut Microbiome Alterations Are Associated with Bone-loss During Spaceflight') has the tag '0646' and no tag '0645', so '645' has no support in the records we read, and '646' lacks the leading zero of the four-character form. The link to OSD-417 is by tag value alone: that study names its animals differently (see "What the independent source says").

## Where

Study OSD-240, sample table s_OSD-240.txt, column 'Comment[ALSDA Source Name]', 1 of 20 rows: Source Name 'GC1-LAR' (Sample Name 'Mmus_BAL-TAL_DSKN_GC_Rep1_G1'), value '645'. For comparison: study OSD-241, sample table s_OSD-241.txt, same column, 1 of 19 rows: Source Name 'GC1-LAR' (Sample Name 'Mmus_BAL-TAL_FSKN_GC_Rep1_G1'), value '646'. The 19 animals in both tables are all the animals of OSD-241; the one animal only in OSD-240 is 'F8-LAR'.

## What NASA's record says

In s_OSD-240.txt the row GC1-LAR has Comment[ALSDA Source Name] '645', Comment[ALSDA Biospecimen Subject ID] '608' and Comment[ALSDA Biospecimen ID] '5795'. In s_OSD-241.txt the row GC1-LAR has '646', '608' and '5796'. The value '608' in Comment[ALSDA Biospecimen Subject ID] is carried by all 10 ground-control rows of each table, so it does not identify the animal. The other 18 animals present in both tables have identical tags, for example 'F1-LAR' '4D34' and 'GC2-LAR' '591C'. In s_OSD-417.txt the column 'Comment[RFID(last 4 digit)]' contains '0646' (in the 7 rows that study names 'GC2-LAR', whereas 'GC2-LAR' in OSD-240 and OSD-241 has '591C') and the column 'Comment[RFID(complete or last 4 digit)]' contains '6D5E0B0646'; neither column contains '0645' or any value ending in '0645'.

## What the independent source says

No deposit or paper that we found gives these animal tags. The only other record of them is NASA's own table for OSD-417, which names its animals differently, so the match with OSD-417 is made by tag value alone. Of the 18 other animals shared by OSD-240 and OSD-241, all 18 tags appear in OSD-417 (16 as written, '302' as '0302' and '6.00E+50' as '6E50'), but only 1 of the 18 (F1-LAR) has the same animal name there; for example '591C', the tag of GC2-LAR in OSD-240 and OSD-241, is given in OSD-417 to the animals named 'GC8-LAR' and 'GC10-LAR'. The name 'GC2-LAR' beside '0646' in OSD-417 therefore says nothing about GC1-LAR in OSD-240 and OSD-241. Of the ten ground-control tags of OSD-240, nine (all but GC1-LAR) are in OSD-417, '302' as '0302' and '6.00E+50' as '6E50'; the tenth, '645', is not, whereas '646' of OSD-241 is, as '0646'. So the match is by tag value, but within a set in which the other tags of the same group all match. That all 18 other tags are in OSD-417 suggests that it holds the tags of these animals, so the tag of GC1-LAR should be there too; of '0645' and '0646' only '0646' is.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

Two NASA tables for the same animal disagree. '645' matches no tag in OSD-417; '646' matches '0646' there, but only by value, because OSD-417 names its animals differently (see "What the independent source says"). This is an inference from agreement between NASA tables: we cannot see whether the error arose at NASA or in the file NASA received.

## What is built on it

No NASA processed table uses this value. The processed tables identify samples by Sample Name, not by animal tag.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: GC1-LAR is '645' in OSD-240 and '646' in OSD-241, the other 18 shared animals have identical tags, and OSD-417 contains '0646' and not '0645' among its 60 distinct tags. |
| Second, independent check | Confirmed: a separate run of the tool joined the two tables on Source Name, found the same single difference (1 of 19 shared animals), and noted that both values have three characters where most tags have four. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: GC1-LAR is the only one of 19 shared animals whose tags differ ('645' against '646') and OSD-417 contains '0646' and not '0645'; reproduced. |

## Limits

The correct tag is not documented outside NASA's own tables. The match of '646' with '0646' in OSD-417 is by value alone, and the animal names in OSD-417 differ from those in OSD-240 and OSD-241 for 17 of the 18 other shared tags; the match could therefore be coincidental, and '0646' is the only candidate we found, not a confirmed tag. Two other tags in both tables are also shortened ('302' and '6.00E+50', which OSD-417 gives as '0302' and '6E50'), so a lost leading zero is common in these columns; we report only the pair that disagrees between the two studies.

## Check it yourself

1. Open s_OSD-240.txt and s_OSD-241.txt, find the row with Source Name 'GC1-LAR', and read the column 'Comment[ALSDA Source Name]': '645' in OSD-240 and '646' in OSD-241. The column 'Comment[ALSDA Biospecimen Subject ID]' reads '608' in both.
2. Open s_OSD-417.txt and search the column 'Comment[RFID(last 4 digit)]' for '0646' (present) and '0645' (absent).
3. In s_OSD-417.txt read 'Source Name' of the rows with 'Comment[RFID(last 4 digit)]' '0646': 'GC2-LAR' (7 rows). In s_OSD-240.txt the row 'GC2-LAR' has '591C' in 'Comment[ALSDA Source Name]', and in s_OSD-417.txt '591C' belongs to rows named 'GC8-LAR' and 'GC10-LAR'.

## Correction requested

First ask NASA's animal database for the tag of the animal 'GC1-LAR' (the only candidate we found is '0646', the form of a tag in s_OSD-417.txt, column 'Comment[RFID(last 4 digit)]'; see caveat). Then: in s_OSD-240.txt, row Source Name 'GC1-LAR' (Sample Name 'Mmus_BAL-TAL_DSKN_GC_Rep1_G1'), column 'Comment[ALSDA Source Name]', replace '645' with that tag; in s_OSD-241.txt, row Source Name 'GC1-LAR' (Sample Name 'Mmus_BAL-TAL_FSKN_GC_Rep1_G1'), same column, replace '646' with the same tag in the same format. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-240_241_animal_tag_645_against_646.py](../../verification-kit/OSD-240_241_animal_tag_645_against_646.py). Evidence sheets: [N25.md](../evidence/second-batch/y2/claims/N25.md), [S11.md](../evidence/second-batch/x5/claims/S11.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
