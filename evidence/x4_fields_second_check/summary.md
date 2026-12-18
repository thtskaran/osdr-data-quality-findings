# x4: second, blind check of individual field values (NASA OSDR records)

Live service looked at on 2026-12-18 (about 13:10-13:35 UTC; the machine clock). Live ISA zips (metadata tables) of every study named below that I refetched were byte-identical to the local copy of 17 Dec 2026 (169 files, `checks/live_vs_local.out`): NASA has corrected none of these. The live web-service JSON is a lossy view (see NEW-1), so the downloadable tables are the reference throughout. I did not open any `v1_`..`v8_` folder.

| id | study | verdict | who is wrong | correction (one line) | confidence |
|---|---|---|---|---|---|
| X4-A | OSD-576, 525 | CONFIRMED (both); NEW same error OSD-665 (3 rows) | NASA sample tables | 576 GC euthanasia date 14->17 Jan 2021 (9 rows); 525 VIV 17->20 Jan (9 rows); 665: G1 techrep1 14->17, V1 techrep1/2 17->20 | high |
| X4-B | OSD-162 | CONFIRMED IN PART (exchange incomplete: flight 6/6 = 550, ground 6/7 = 549, G1 = 550) | NASA table | flight 550->549, ground G2-G7 549->550 (confirm with ALSDA) | medium-high |
| X4-C | OSD-667 | CONFIRMED (29 of 39 rows; basal right) | NASA table | age at euthanasia flight 15-16->18-19, ground/vivarium ->19-20 | high |
| X4-D | OSD-771 | CONFIRMED (16/80; 6 of 10 computed groups mixed) | NASA curation + processing | Factor Value[Age] to name/euthanasia-age value for 16 rows, rerun DE | high |
| X4-E | OSD-457 / 690 | strain field vs protocol text CONFIRMED on documents; substrain itself CANNOT DETERMINE from reads | documents: 457 strain field; reads unresolved | do not change until depositors confirm; if confirmed 6NCrl->6J | medium / low |
| X4-F | OSD-478, 343 | both CONFIRMED (478: right tag probably 2C38) | NASA curation | 478 F4 Post RFID 2C39->2C38; 343 sample 22 NEG label ->Ground Control | high (478: medium on value) |
| X4-G | OSD-26, 193, 195, 263, 296, 542, 751 | 195 and 542 CONFIRMED; 26 and 193 CONFIRMED IN PART; 263, 296, 751 CONFIRMED IN PART (likely convention: release = original public date) | NASA metadata | 195 year 20717->2017; 193 submission 2012->2017; 26 drop SpaceX-5; 542 release | high / medium |
| X4-H | OSD-297 | CONFIRMED (16/26 samples) | NASA metadata | "by parabolic flight" -> "by sounding rocket" | high |
| X4-I | OSD-92 (74, 117, 153) | CONFIRMED IN PART: mix real, units are stated per row; 74/117/153 zeros only as claimed | curation choice; web-service export | one unit (gray) | high |
| X4-J | 12 studies | CONFIRMED (12/12) | NASA JSON conversion | fix heading spaces or parser | high |
| X4-K | OSD-758/759/1003 | CONFIRMED (low severity) | NASA curation | 758/759 0.66G -> 0.67G | high / medium |
| X4-L | OSD-970 | CONFIRMED (12/16; file is xlsx) | NASA record | Extract Name = Sample Name; rename file .xlsx | high |
| X4-M | OSD-569 | CONFIRMED (gene: DESeq2 and pipeline; m6A) and acknowledged in the authors' repository readme | depositors' analysis, passed on by NASA | flip sign in 5 RP sheets of both workbooks or relabel | high |
| X4-N | OSD-952 | CONFIRMED (10 clips; 3 day numbers) | NASA sample table (light); behaviour table (day) | 10 clips Light->Dark; 3 clips Day-1 | high / medium |

Differences from the claims as stated: B (not a clean exchange, G1 unchanged); E (reads could not settle it; liver reads lean 6N-like); G (193's mission is correct, its submission date is wrong; 26's date is explicable; three "release before submission" cases have a probable innocent reading); I (units are stated; not ambiguous in the table); F-478 (correct tag inferred, not proven).

## NEW findings (verified to the same standard)
- NEW-1. NASA's live meta JSON (`/osdr/data/osd/meta/<n>`) omits many factor values: in 19 of 49 studies tested, 33 to 100% of the factor-value cells present in the downloadable table are absent from the JSON (e.g. OSD-92 dose and time values: only the unit remains; OSD-74; OSD-140, 542, 569 and others lose all factor values; OSD-758/759/1003 lose the whole Altered Gravity factor; OSD-771 loses Age). Table comparison: `checks/new_fv_cmp.out`. Cause not known; looks like the same converter family as X4-J. Anyone consuming the JSON sees no doses, no ages, no gravity levels.
- NEW-2. OSD-665: 3 rows with RR-23 dates of death wrong as in X4-A (see sheet A).
- NEW-3 (negative). OSD-39 and OSD-94 also have spaced `Characteristics [..]` headings but in quotes, and are not affected in the live JSON (OSD-94 shows garbled category names such as `dose,http://www.ebi.ac.uk/efo/EFO_0000428,EFO`).
- NEW-4 (low). The live meta endpoint returned HTTP 500/502/504 for OSD-26 and 193 on first requests, and large studies (OSD-457, 478) came back cut at 1,572,864 / 2,355,840 bytes and not valid JSON on repeated tries.
- Unverified leads, not claims: OSD-288, 289, 532, 714 have mixed C57BL/6J and 6NCrl strain values in one table (not checked against papers).

## What I could not settle
- X4-E: the read test did not validate (6J- and 6N-labelled kidney not separated; liver separation rests on 3 versus 32 reads). Exploratory 457 liver counts lean 6N-like, KO more than WT, which contradicts the documents; needs 10-100x more reads and genotyping.
- X4-B: which subject IDs are right needs the ALSDA record.
- X4-G 263/751: GenBank/paper publication dates not retrieved; the "convention" reading is plausible, not proven. 193's launch date from one secondary source.
- X4-N: video frames not inspected, so "Dark is physically right" rests on the protocol and the behaviour table.
- X4-M: the processed workbooks were not re-downloaded; live sizes equal local sizes.
