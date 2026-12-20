# R2-037, Two in-flight simulated-Earth-gravity samples of OSD-1005 are named random positioning machine samples

*Finding R2-037 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-037 |
| Working id (needed only to find the evidence files) | LA45 |
| Studies | [OSD-1005](https://osdr.nasa.gov/bio/repo/data/studies/OSD-1005) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-1005_in_flight_1g_reference_named_as_RPM.py](../../verification-kit/OSD-1005_in_flight_1g_reference_named_as_RPM.py) |
| Evidence sheets | [LA45.md](../evidence/label-reading/verification_A/claims/LA45.md) |

## What is wrong

NASA's 'Altered Gravity' factor gives GSM8954641 and GSM8954642 as '1G by random positioning machine' with 'Space Flight'. GEO and the paper describe them as samples with simulated Earth gravity and cosmic radiation that flew in the ISS incubator; the random positioning machine was used on the ground for the simulated-microgravity samples, which had no cosmic radiation.

## Where

Study OSD-1005, sample table s_OSD-1005.txt, column 'Factor Value[Altered Gravity]'. 2 of 23 rows: GSM8954641 and GSM8954642 (Source Name equals Sample Name).

## What NASA's record says

'Factor Value[Spaceflight]' is 'Space Flight' and 'Factor Value[Altered Gravity]' is '1G by random positioning machine' for GSM8954641 and GSM8954642. The ground simulated-microgravity rows GSM8954651 to GSM8954658 say 'Ground Control' and 'uG by random positioning machine'.

## What the independent source says

Read on 20 December 2026 (UTC). Gene Expression Omnibus (GEO) series GSE295652: GSM8954641 (title '-NC, SEG, CR, rep1') has 'treatment: without nanoceria, with simulated Earth gravity, with cosmic radiation'. GSM8954642 (title 'NC, SEG, CR, rep1') has 'treatment: with nanoceria, with simulated Earth gravity, with cosmic radiation'. The paper (PMID 42112470, PMC13154917) lists experimental classes C (-NC, s1g, +CR) and D (+NC, s1g, +CR) and defines 's1g = simulated Earth gravity', 'sµg = simulated microgravity', 'CR = cosmic radiation' (-NC and +NC: without and with nanoceria). It describes inserting the experiment containers 'into the Kubik incubator aboard the ISS' and, in a figure legend, 'EUs [experimental units] positioning inside the Kubik incubator/centrifuge'. For the ground work it says: 'An identical experimental protocol was reproduced on the ground by using an RPM [random positioning machine] to obtain sµg [simulated microgravity]', for classes E and F (-CR).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** The paper's stated design: classes C and D (simulated Earth gravity, with cosmic radiation) were in the Kubik incubator aboard the ISS, and the random positioning machine classes E and F are without cosmic radiation.

## How we know

Cosmic radiation (+CR) applies only to the flight classes, and the random positioning machine classes are without cosmic radiation, so the two samples cannot be random positioning machine samples. The device for the in-flight 1 g reference is our inference from the paper's 'Kubik incubator/centrifuge' legend.

## What is built on it

No NASA processed table uses this value. The study files hold the ISA archive and a raw-data checksum list.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed against GEO and the paper. |
| Blind check | Confirmed. A blind check (a separate run of the tool that was not told our finding) was asked to compare the Altered Gravity factor of each sample with the archive records and the paper. It reported exactly GSM8954641 and GSM8954642 as disagreeing ('1G by random positioning machine' on 'Space Flight' rows), judged NASA's label to be the side in error and gave medium confidence; it noted that the random positioning machine is used only for the ground simulated-microgravity samples GSM8954651 to GSM8954658. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: exactly GSM8954641 and GSM8954642 are 'simulated Earth gravity' in GEO and 'random positioning machine' at NASA. |

## Limits

The text of the paper that we read does not say in one sentence that the in-flight 1 g samples were on a centrifuge; the device is inferred from the figure legend and from the absence of cosmic radiation in the random positioning machine classes.

## Check it yourself

1. Open s_OSD-1005.txt and read 'Factor Value[Altered Gravity]' for GSM8954641 and GSM8954642: '1G by random positioning machine', with 'Factor Value[Spaceflight]' 'Space Flight'.
2. Open GEO GSM8954641: 'treatment: without nanoceria, with simulated Earth gravity, with cosmic radiation'.
3. In the paper (PMC13154917) find the list of experimental classes: C and D are 's1g' (simulated Earth gravity) with '+CR' (with cosmic radiation), E and F are 'sµg' (simulated microgravity) with '-CR'.

## Correction requested

In s_OSD-1005.txt, column 'Factor Value[Altered Gravity]', rows keyed by 'Sample Name' GSM8954641 and GSM8954642: present '1G by random positioning machine', requested a value that names the device of the in-flight simulated Earth gravity reference, to be given by the depositors (see the open question). If they confirm a centrifuge, the value is '1G by centrifugation', which NASA's sample table s_OSD-426.txt uses in 'Factor Value[Altered Gravity]' for 6 'Space Flight' samples of OSD-426. No processed table needs regenerating.

## Open for the depositing laboratory

Confirmation of the device used for the in-flight 1 g reference.

## Script and evidence

Script on the live record: [OSD-1005_in_flight_1g_reference_named_as_RPM.py](../../verification-kit/OSD-1005_in_flight_1g_reference_named_as_RPM.py). Evidence sheets: [LA45.md](../evidence/label-reading/verification_A/claims/LA45.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
