# R2-055, OSD-476: Harvest age 21 days on 16 of 20 plants; NASA's own protocol text says day 20

*Finding R2-055 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-055 |
| Working id (needed only to find the evidence files) | LP24 |
| Studies | [OSD-476](https://osdr.nasa.gov/bio/repo/data/studies/OSD-476) |
| Seriousness | 2 |
| Where the error is | The original deposit, copied by NASA |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-476_harvest_age_21_for_20_days.py](../../verification-kit/OSD-476_harvest_age_21_for_20_days.py) |
| Evidence sheets | [LP24.md](../evidence/label-reading/verification_P/claims/LP24.md) |

## What is wrong

NASA's sample table gives 16 of the 20 plants of OSD-476, all 12 Apollo-regolith plants and JSC-1A plants 5 to 8, an age at harvest and a growth time of 21 days; JSC-1A plants 1 to 4 have 20 days. NASA's own sample-collection protocol for the study says that the plants were harvested on day 20, as the paper does, and GEO's source name of all 20 samples says '20 day-old plants harvested'. NASA's 21-day values equal GEO's per-sample 'age' characteristic, which contradicts GEO's own source names.

## Where

Study OSD-476, sample table s_OSD-476.txt, columns 'Parameter Value[Age at sample harvest]' and 'Parameter Value[Growth Time]'; 16 of 20 rows: all 12 Apollo-regolith rows (GSM5691012 to GSM5691026 except GSM5691015, GSM5691019 and GSM5691023) and the four JSC-1A rows GSM5691027 to GSM5691030.

## What NASA's record says

Parameter Value[Age at sample harvest] and Parameter Value[Growth Time] are 21 (Unit 'day') on these 16 rows and 20 on GSM5691011, GSM5691015, GSM5691019 and GSM5691023 (JSC-1A replicates 1 to 4). The 'sample collection' protocol in i_Investigation.txt of the same study reads: 'On day 20 the aerial portions of the plants (leaves and hypocotyl) were harvested by cutting at soil-level with scissors to labeled micro-centrifuge tubes and snap-frozen in liquid nitrogen.'

## What the independent source says

GEO series GSE188852, read on 19 December 2026 (UTC): the source name of all 20 samples reads '20 day-old plants harvested and flash frozen in Liquid Nitrogen' after the growth medium (for example GSM5691012, 'plant grown in A11 Lunar regolith, 20 day-old plants harvested and flash frozen in Liquid Nitrogen'), and the characteristic 'organism part' of all 20 reads 'All leaves from 20 day-old seedling'; the characteristic 'age' reads '21 day-old plants, 16/8 hr light/ dark cycle' on the 16 samples above and '20 day-old plants, 16/8 hr light/ dark cycle' on the other four. The paper (Paul et al. 2022, Commun Biol 5:382, PMID 35552509, PMC9098553), which describes the 12 Apollo-regolith plants and JSC-1A plants 1 to 4 but not plants 5 to 8, Methods: 'On day 20 the aerial portions of the plants (leaves and hypocotyl) were harvested by cutting at soil-level with scissors'.

## Where the error is, in our judgement

**The original deposit, copied by NASA.**

Basis: NASA's own files contradict each other.

## How we know

NASA's 21-day values equal GEO's per-sample 'age' characteristic on all 20 plants, so they come from the deposit, which contradicts itself: GEO's source names and 'organism part' say 20 days for all 20. For the 12 Apollo-regolith plants, which the paper describes, the paper and NASA's own protocol text give day 20, and we judge the 21-day values wrong; for JSC-1A plants 5 to 8, which lie outside the four-plate design described by the paper and by NASA's protocol text, the record does not show which value is right.

## What is built on it

No NASA processed table uses this value. NASA's groups are built from Factor Value[Treatment] only. The record shows a one-day age difference between the four simulant controls the paper used and every lunar-regolith plant, which the paper, NASA's protocol text and GEO's source names do not support; a user who models age, or compares with other studies, would carry this difference, and it is aligned with the treatment.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: GEO's source name says 20 days on 20 of 20 records and its 'age' characteristic says 21 days on 16 of 20; NASA follows the characteristic; the paper gives one harvest day, day 20. |
| Blind check | A separate run of the tool, asked to compare plant age at harvest in each row with the archive and the paper and not told what we had found, reported the same 16 of 20 rows, in both Age at sample harvest and Growth Time, and gave 20 days from the paper and GEO's source names. |
| Defence review | Stands: GEO's own source names and the paper say day 20. The defence review's objection: NASA's values are those of GEO's 'age' characteristic. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: 16 of 20 plants have a NASA harvest age of 21 days while GEO's source text says 20. Finding reproduced. |

## Limits

The deposit contradicts itself, and for JSC-1A plants 5 to 8 only the laboratory's own harvest record can settle which value is right.

## Check it yourself

1. Open s_OSD-476.txt from the OSD-476 metadata archive: Parameter Value[Age at sample harvest] (column 59) is 20 (Unit 'day') for GSM5691011, GSM5691015, GSM5691019 and GSM5691023 and 21 for the other 16 rows; Parameter Value[Growth Time] (column 42) is the same.
2. In i_Investigation.txt of the same archive, the 'sample collection' protocol reads 'On day 20 the aerial portions of the plants (leaves and hypocotyl) were harvested'.
3. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM5691012: source name 'plant grown in A11 Lunar regolith, 20 day-old plants harvested and flash frozen in Liquid Nitrogen'; characteristic 'age: 21 day-old plants, 16/8 hr light/ dark cycle'.
4. Open the paper PMC9098553, Methods: 'On day 20 the aerial portions of the plants (leaves and hypocotyl) were harvested'.

## Correction requested

In s_OSD-476.txt, columns 'Parameter Value[Age at sample harvest]' and 'Parameter Value[Growth Time]', on the 12 Apollo-regolith rows (GSM5691012 to GSM5691026 except GSM5691015, GSM5691019 and GSM5691023), change the present value 21 to 20 (Unit 'day'), as the paper, NASA's protocol text and GEO's source names give. For GSM5691027 to GSM5691030 (JSC-1A plants 5 to 8) the right value is not known: the depositing laboratory's harvest record for plates 5 to 8 (sample codes P5J4JSC2 to P8J4JSC2) would give it, and we ask for no change to these four rows until then. No processed table needs to be regenerated.

## Open for the depositing laboratory

The harvest age of JSC-1A plants 5 to 8 (sample codes P5J4JSC2 to P8J4JSC2), which the paper does not describe, and a correction of GEO's 'age' characteristic, which gives 21 days for the 12 Apollo-regolith plants while GEO's source names and the paper give day 20.

## Script and evidence

Script on the live record: [OSD-476_harvest_age_21_for_20_days.py](../../verification-kit/OSD-476_harvest_age_21_for_20_days.py). Evidence sheets: [LP24.md](../evidence/label-reading/verification_P/claims/LP24.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
