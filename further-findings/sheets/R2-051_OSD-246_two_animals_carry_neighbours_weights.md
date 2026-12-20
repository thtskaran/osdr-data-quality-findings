# R2-051, Two OSD-246 animals carry the carcass weights of animals absent from the study

*Finding R2-051 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-051 |
| Working id (needed only to find the evidence files) | N30 |
| Studies | [OSD-246](https://osdr.nasa.gov/bio/repo/data/studies/OSD-246) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-246_two_animals_carry_neighbours_weights.py](../../verification-kit/OSD-246_two_animals_carry_neighbours_weights.py) |
| Evidence sheets | [N30.md](../evidence/second-batch/y2/claims/N30.md), [S8.md](../evidence/second-batch/x5/claims/S8.md) |

## What is wrong

s_OSD-246.txt gives Parameter Value[Carcass Weight] '36.7' to 'ISS-T Flight 7' (tag '326F') and '22.3' to 'ISS-T GC 6' (tag '3E6E'). NASA's sibling tables give these two animals '28.8' and '28', and give '36.7' to 'ISS-T Flight 6' (tag '3800') and '22.3' to 'ISS-T GC 7' (tag '2A77'), two animals that OSD-246 does not contain: 'ISS-T Flight 7' carries the weight that the sibling tables give to 'ISS-T Flight 6', and 'ISS-T GC 6' the weight they give to 'ISS-T GC 7'. For the other 42 rows with a tag that OSD-245 and OSD-248 also have, the weights are identical.

## Where

Study OSD-246, sample table s_OSD-246.txt, column 'Parameter Value[Carcass Weight]', 2 of 44 rows: Source Name 'ISS-T Flight 7' (Sample Name 'Mmus_C57-6T_SPL_FLT_ISS-T_Rep4_F7'), value '36.7'; Source Name 'ISS-T GC 6' (Sample Name 'Mmus_C57-6T_SPL_GC_ISS-T_Rep4_G6'), value '22.3'.

## What NASA's record says

In s_OSD-246.txt the row 'ISS-T Flight 7' has Comment[ALSDA Source Name] '326F' and weight '36.7'; the row 'ISS-T GC 6' has '3E6E' and '22.3'; the file has no row 'ISS-T Flight 6' and no row 'ISS-T GC 7'. In s_OSD-244.txt, s_OSD-245.txt and s_OSD-248.txt the tag '326F' ('ISS-T Flight 7') has weight '28.8' and the tag '3E6E' ('ISS-T GC 6') has '28'; the tag '3800' ('ISS-T Flight 6') has '36.7' and the tag '2A77' ('ISS-T GC 7') has '22.3'. s_OSD-243.txt and s_OSD-247.txt, which carry the tag in the column 'Comment[LSDA Source Name]' (written without the A in these two files; the other files use 'Comment[ALSDA Source Name]'), give the same '28.8' for tag '326F' and '28' for tag '3E6E'.

## What the independent source says

We found no source outside NASA's tables that lists per-animal carcass weights for these mice. The paper PMC11362537 reports group means of carcass mass only: '28.4 g−1 (±1.4)' for the ISS ground-control group (GC_ISS; n = 9) and '32.9 g−1 (±1.0)' for the ISS flight group (FLT_ISS; n = 7), with the unit and the sign as the paper writes them; the paper does not say whether ± is a standard deviation or an error of the mean. In NASA's sibling table s_OSD-248.txt the 10 'ISS-T GC' animals have a mean weight of 28.0 g (standard deviation 4.5; 4.5 divided by the square root of 10 is 1.4) and the 10 'ISS-T Flight' animals 33.9 g (standard deviation 3.0; 0.95 as error of the mean), so the paper's ± values are of the size of an error of the mean. The weights of the two animals cannot be decided from group means: both 22.3 and 28 lie within the range of the ten ground weights (21.3 to 33.5), and 28.8 and 36.7 within that of the ten flight weights (28.8 to 38.6). If the values of OSD-246 were the right ones for these two animals, the ten-animal means would be 27.5 g (ground) and 34.7 g (flight); with the sibling values they are 28.0 g and 33.9 g, which are closer to the paper's means (28.4 g and 32.9 g) by 0.6 g and 0.8 g. The paper's groups have 9 and 7 animals, not 10, so this is at most a weak indication in favour of the sibling values.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

Five other NASA tables (OSD-243, 244, 245, 247 and 248) agree on the weights of the two animals when matched by animal tag, and the two values in OSD-246 are exactly those that the sibling tables give to 'ISS-T Flight 6' and 'ISS-T GC 7', which OSD-246 lacks. The sibling tables are all NASA's and are not independent of one another.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 'ISS-T Flight 7' has '36.7' and 'ISS-T GC 6' has '22.3' in OSD-246, while OSD-243, 244 and 245 give '28.8' and '28'. |
| Second, independent check | Confirmed: a separate run of the tool joined OSD-246 to OSD-244, 245 and 248 on the animal tag and found exactly these 2 weights different (44 tags compared with OSD-245 and OSD-248, 43 with OSD-244), with the same sibling value in every study. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: both animals have a weight in OSD-246 that differs from the single value in OSD-243, 244 and 245 ('36.7' against '28.8', '22.3' against '28'); reproduced. |

## Limits

No weight outside NASA's tables was available to say which value is right; the correction rests on agreement among NASA's own tables.

## Check it yourself

1. Open s_OSD-246.txt and s_OSD-248.txt and filter the column 'Comment[ALSDA Source Name]' on '326F': 'Parameter Value[Carcass Weight]' is '36.7' in OSD-246 and '28.8' in OSD-248.
2. Filter the same column on '3E6E': '22.3' in OSD-246 and '28' in OSD-248.
3. In s_OSD-248.txt filter on '3800' and '2A77': '36.7' and '22.3'. These tags do not occur in s_OSD-246.txt.

## Correction requested

In s_OSD-246.txt, column 'Parameter Value[Carcass Weight]': row Source Name 'ISS-T Flight 7' (Sample Name 'Mmus_C57-6T_SPL_FLT_ISS-T_Rep4_F7'), replace '36.7' with '28.8'; row Source Name 'ISS-T GC 6' (Sample Name 'Mmus_C57-6T_SPL_GC_ISS-T_Rep4_G6'), replace '22.3' with '28'. The values come from the other NASA tables for the same animal tags; NASA's animal records can confirm them first. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-246_two_animals_carry_neighbours_weights.py](../../verification-kit/OSD-246_two_animals_carry_neighbours_weights.py). Evidence sheets: [N30.md](../evidence/second-batch/y2/claims/N30.md), [S8.md](../evidence/second-batch/x5/claims/S8.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
