# R2-054, Three ground animals in OSD-270 and OSD-352 carry baseline animals' carcass weights

*Finding R2-054 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-054 |
| Working id (needed only to find the evidence files) | N16 |
| Studies | [OSD-270](https://osdr.nasa.gov/bio/repo/data/studies/OSD-270), [OSD-352](https://osdr.nasa.gov/bio/repo/data/studies/OSD-352) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-270_352_ground_animals_carry_baseline_weights.py](../../verification-kit/OSD-270_352_ground_animals_carry_baseline_weights.py) |
| Evidence sheets | [N16.md](../evidence/second-batch/y1/claims/N16.md), [S12.md](../evidence/second-batch/x5/claims/S12.md) |

## What is wrong

In s_OSD-270.txt and s_OSD-352.txt the animals 'RR3_GC_G7', 'RR3_GC_G8' and 'RR3_GC_G9' have Parameter Value[Carcass Weight] '20.1', '18.8' and '19.5'. OSD-161 gives these three ground animals '22.1', '20' and '23.2', and gives '20.1', '18.8' and '19.5' to the baseline animals 'RR3_BSL_B7', 'RR3_BSL_B8' and 'RR3_BSL_B9'. OSD-137 and OSD-162 also give 'RR3_GC_G7' '22.1' and 'RR3_BSL_B7' '20.1'.

## Where

Study OSD-270, sample table s_OSD-270.txt, column 'Parameter Value[Carcass Weight]': 22 of 46 rows, the rows of Source Names 'RR3_GC_G7' (9 rows), 'RR3_GC_G8' (7 rows) and 'RR3_GC_G9' (6 rows). Study OSD-352, sample table s_OSD-352.txt, same column: 9 of 18 rows, 3 rows for each of the same three Source Names. Every row of the three animals carries the value; the sample names of the 31 rows (22 and 9) are listed in the repository table further-findings/tables/R2-054_OSD-270_OSD-352_carcass_weights.csv.

## What NASA's record says

Carcass weights by Source Name and study. RR3_GC_G7: OSD-137 '22.1', OSD-161 '22.1', OSD-162 '22.1', OSD-270 '20.1', OSD-352 '20.1'. RR3_GC_G8: OSD-161 '20', OSD-270 '18.8', OSD-352 '18.8'. RR3_GC_G9: OSD-161 '23.2', OSD-270 '19.5', OSD-352 '19.5'. RR3_BSL_B7: OSD-137, OSD-161 and OSD-162 '20.1'. RR3_BSL_B8: OSD-161 '18.8'. RR3_BSL_B9: OSD-161 '19.5'. The sample table of OSD-163 has a carcass weight column ('Parameter Value[Carcass weight]') but no rows for RR3_GC_G7, RR3_GC_G8, RR3_GC_G9, RR3_BSL_B7, RR3_BSL_B8 or RR3_BSL_B9.

## What the independent source says

We found no source outside NASA's tables that lists per-animal carcass weights for these mice.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-054_OSD-270_OSD-352_carcass_weights.csv](../tables/R2-054_OSD-270_OSD-352_carcass_weights.csv).

| row_key_sample_name | study | file | column | present_value | requested_value | source_name | weight_OSD-161_gives_the_baseline_animal_B7-9 | weights_OSD-137_and_OSD-162_give_this_animal |
|---|---|---|---|---|---|---|---|---|
| Lev1_GC_Rep1_TecRep1_V19L29_043_A1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev2_GC_Rep1_TecRep1_V19L29_044_A1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev2_GC_Rep1_TecRep2_V19L29_044_B1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev3_GC_Rep1_TecRep1_V19L29_045_A1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev3_GC_Rep1_TecRep2_V19L29_045_B1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev4_GC_Rep1_TecRep1_V19L29_046_A1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev4_GC_Rep1_TecRep2_V19L29_046_B1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev5_GC_Rep1_TecRep1_V19L29_047_A1_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| RR3_HRT_GC_G7 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| Lev1_GC_Rep2_TecRep1_V19T26_014_A1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev1_GC_Rep2_TecRep2_V19T26_014_B1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev2_GC_Rep2_TecRep1_V19T26_015_A1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev2_GC_Rep2_TecRep2_V19T26_015_B1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev3_GC_Rep2_TecRep1_V19T26_016_A1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev3_GC_Rep2_TecRep2_V19T26_016_B1_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| RR3_HRT_GC_G8 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| Lev1_GC_Rep3_TecRep1_V19T26_017_A1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| Lev1_GC_Rep3_TecRep2_V19T26_017_B1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| Lev2_GC_Rep3_TecRep1_V19T26_107_A1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| Lev2_GC_Rep3_TecRep2_V19T26_107_B1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| Lev3_GC_Rep3_TecRep1_V19T26_108_A1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| Lev3_GC_Rep3_TecRep2_V19T26_108_B1_G9 | OSD-270 | s_OSD-270.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| GC_Rep1_tRep1_V10A13_159_A1_G7 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| GC_Rep1_tRep2_V10A13_159_B1_G7 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| RR3_BRN_GC_G7 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 20.1 | 22.1 | RR3_GC_G7 | 20.1 | OSD-137 '22.1'; OSD-162 '22.1' |
| RR3_BRN_GC_G8 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| GC_Rep2_tRep1_V10T03_304_C1_G8 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| GC_Rep2_tRep2_V10T03_304_D1_G8 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 18.8 | 20 | RR3_GC_G8 | 18.8 |  |
| RR3_BRN_GC_G9 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| GC_Rep3_tRep1_V10T03_304_A1_G9 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |
| GC_Rep3_tRep2_V10T03_304_B1_G9 | OSD-352 | s_OSD-352.txt | Parameter Value[Carcass Weight] | 19.5 | 23.2 | RR3_GC_G9 | 19.5 |  |

Table file: [R2-054_OSD-270_OSD-352_carcass_weights.csv](../tables/R2-054_OSD-270_OSD-352_carcass_weights.csv)

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

In OSD-270 and OSD-352 all three ground animals carry exactly the value that OSD-161 gives to the baseline animal with the same number (G7 and B7, G8 and B8, G9 and B9); three equal pairs are not what separate weighings of different animals would be expected to give. OSD-137, OSD-161 and OSD-162 agree on '22.1' for G7, and for G8 and G9 the only comparison study is OSD-161. OSD-270 and OSD-352 carry the same values, so they are not independent of each other.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: the three ground animals in OSD-270 and OSD-352 carry the weights of baseline animals B7 to B9 in OSD-161, while OSD-161 gives them 22.1, 20 and 23.2. |
| Second, independent check | Confirmed for the weights: a separate run of the tool found the same three values in both studies and the same equality with the baseline animals. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: all 3 ground animals in both studies (6 of 6 animal records) carry the weight of the matching baseline animal in OSD-161 and not their own; reproduced. |

## Limits

The correct values rest on OSD-161 (and, for G7, also on OSD-137 and OSD-162), which are NASA's own tables from the same project, not on an outside source.

## Check it yourself

1. Open s_OSD-161.txt and read 'Parameter Value[Carcass Weight]' for Source Names 'RR3_GC_G7', 'RR3_GC_G8' and 'RR3_GC_G9' ('22.1', '20', '23.2') and for 'RR3_BSL_B7', 'RR3_BSL_B8' and 'RR3_BSL_B9' ('20.1', '18.8', '19.5').
2. Open s_OSD-270.txt (or s_OSD-352.txt) and read the same column for 'RR3_GC_G7', 'RR3_GC_G8' and 'RR3_GC_G9': '20.1', '18.8', '19.5'.

## Correction requested

In s_OSD-270.txt and s_OSD-352.txt, column 'Parameter Value[Carcass Weight]', in every row whose Source Name is 'RR3_GC_G7' (present '20.1', requested '22.1'), 'RR3_GC_G8' (present '18.8', requested '20') or 'RR3_GC_G9' (present '19.5', requested '23.2'); the rows are 22 in OSD-270 and 9 in OSD-352 and their Sample Names are in further-findings/tables/R2-054_OSD-270_OSD-352_carcass_weights.csv. The requested values are those of s_OSD-161.txt (and, for G7, of s_OSD-137.txt and s_OSD-162.txt); we ask NASA to confirm them against its animal records first. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-270_352_ground_animals_carry_baseline_weights.py](../../verification-kit/OSD-270_352_ground_animals_carry_baseline_weights.py). Evidence sheets: [N16.md](../evidence/second-batch/y1/claims/N16.md), [S12.md](../evidence/second-batch/x5/claims/S12.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
