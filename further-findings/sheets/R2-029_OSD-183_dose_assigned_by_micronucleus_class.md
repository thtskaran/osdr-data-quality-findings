# R2-029, Absorbed dose in OSD-183 follows the micronucleus index: 20 of 50 rows contradict their treatment

*Finding R2-029 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-029 |
| Working id (needed only to find the evidence files) | LA46 |
| Studies | [OSD-183](https://osdr.nasa.gov/bio/repo/data/studies/OSD-183) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-183_dose_assigned_by_micronucleus_class.py](../../verification-kit/OSD-183_dose_assigned_by_micronucleus_class.py) |
| Evidence sheets | [LA46.md](../evidence/label-reading/verification_A/claims/LA46.md) |

## What is wrong

In the sample table the 'absorbed radiation dose' is 1 gray for the groups with 'Factor Value[Micronucleus Index]' 'less than 3' and 0 gray for the groups with 'greater than 20', both among the directly irradiated cells and among the bystander cells. The micronucleus index is a result of the experiment, not a treatment. Cells of the same treatment therefore carry different doses: the two directly irradiated groups carry 0 and 1 gray, and so do the two bystander groups. For 20 of 50 rows the stated dose contradicts the treatment, whichever dose is taken to apply to the bystander cells.

## Where

Study OSD-183. Sample table s_OSD-183.txt, column 'Parameter Value[absorbed radiation dose]' (unit 'gray') against 'Factor Value[Ionizing Radiation]', 'Factor Value[Radiation Distance]' and 'Factor Value[Micronucleus Index]'. 50 rows in five groups of 10 (5 'Rad9 normal' and 5 'Rad9 deficient' each); each row is identified below by the GSM number that begins its 'Source Name' (for example 'GSM1347818 1') and 'Sample Name' (for example 'GSM1347818 extract 1'). Direct, 'greater than 20', dose '0': GSM1347818 to GSM1347822 (Rad9 normal) and GSM1347793 to GSM1347797 (Rad9 deficient). Direct, 'less than 3', dose '1': GSM1347808 to GSM1347812 and GSM1347783 to GSM1347787. Bystander, 'greater than 20', dose '0': GSM1347823 to GSM1347827 and GSM1347798 to GSM1347802. Bystander, 'less than 3', dose '1': GSM1347813 to GSM1347817 and GSM1347788 to GSM1347792. Sham controls (dose '0'): GSM1347803 to GSM1347807 and GSM1347778 to GSM1347782. The 20 rows in question are the direct 'greater than 20' rows and one of the two bystander groups (which one depends on the dose taken for bystander cells).

## What NASA's record says

Factor Value[Ionizing Radiation] 'alpha-particle', Factor Value[Radiation Distance] 'direct irradiation (6 micron Mylar)', Micronucleus Index 'greater than 20': absorbed radiation dose '0' gray (10 rows); same with Micronucleus Index 'less than 3': '1' gray (10 rows). Factor Value[Radiation Distance] 'bystander (34 micron Mylar)', 'greater than 20': '0' gray (10 rows); 'less than 3': '1' gray (10 rows). 'sham-irradiated' rows: '0' gray (10 rows). In the column 'Comment [Sample_description]' the sample descriptions name the groups 'irradiated corresponding to bystander positive' and 'irradiated corresponding to bystander negative' for the direct groups.

## What the independent source says

Archive records and paper read on 20 December 2026 (UTC). Paper: PMID 25234738 (PMC4261775), Methods: 'The choice of samples was based on the percentage of binucleated cells with micronuclei: 1) unirradiated (micronuclei <3%); 2) bystander positive (BP; micronuclei >20%); 3) directly irradiated corresponding to bystander positive (DBP; micronuclei >50%); 4) bystander negative (BN; micronuclei <3%), and 5) directly irradiated corresponding to bystander negative (DBN; micronuclei >50%).' For the H1299 cells the Methods say: 'Irradiations were carried out as described above, using a dose of 1 Gy α particles.' and 'Cells from directly irradiated (6 μm Mylar) and corresponding bystander (34 μm Mylar) dishes were processed for scoring micronuclei (MN) and for RNA isolation.' The Discussion says: 'While all cell populations directly irradiated with 1 Gy α particles showed >50% micronuclei frequency, bystander cells, on the other hand, showed a wide range of micronuclei responses, from background levels to a frequency >20%.' GEO sample GSM1347793 (series GSE55869; 'H1299shRAD9_4 h_direct bystander positive_rep1'): 'Cells were exposed to 0 (sham irradiated) or 1 Gy 4He ions (125 KeV per micron)'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

**Basis note.** Within NASA's sample table, rows with the same 'Factor Value[Ionizing Radiation]' and 'Factor Value[Radiation Distance]' carry two different doses, and the dose follows 'Factor Value[Micronucleus Index]'. The paper and the Gene Expression Omnibus (GEO) sample record GSM1347793 (a directly irradiated sample) give 1 Gy.

## How we know

NASA's own table gives the same treatment two different doses, 0 and 1 gray, and the dose follows the micronucleus index, which is an outcome of the experiment. The paper's Discussion says that all directly irradiated populations received 1 Gy, and the Gene Expression Omnibus (GEO) treatment protocol gives 0 (sham) or 1 Gy. The ArrayExpress record of the deposit (E-GEOD-55869, read on 20 December 2026 (UTC)) has no dose, radiation-type, radiation-distance or micronucleus column, so the dose column is not copied from it. We take the dose column to be the side in error; the paper does not state a separate dose for the bystander cells, so which dose they should carry is not given by the paper.

## What is built on it

No NASA processed table uses this value. The group definitions in NASA's run sheet, SampleTable file and contrasts file use Factor Values (genotype, ionizing radiation, radiation distance, micronucleus index), and none of them contains a dose.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 10 direct 'greater than 20' rows carry 0 gray while the 10 direct 'less than 3' rows carry 1 gray, and the two bystander groups differ (0 and 1 gray); with the rule that direct cells received 1 gray and bystander cells 0 gray, 20 of 50 rows contradict their treatment. |
| Blind check | Agrees in part. A blind check (a separate run of the tool that was not told what we had found) was asked to compare the dose of each group with GEO and the paper's group definitions and to say which side is right. The blind check reported 20 of 50 samples in disagreement (the 10 direct 'greater than 20' samples with 0 gray, and the 10 bystander 'less than 3' samples with 1 gray while the bystander 'greater than 20' samples carry 0 gray), judged NASA's dose fields to be the side in error and said they appear keyed to the micronucleus index. The blind check had not read the paper's Methods in full and noted that, if the paper defines the bystander dose as the 1 gray delivered to the dish, only the 10 direct samples would be an error. That remark does not hold in NASA's table: the two bystander groups would still carry different values, so 20 rows would still be wrong, 10 of them bystander rows. |
| Defence review | Stands. Nothing was found against it; the dose is a parameter value and the study's groups are defined by factor values. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: with the rule direct 1 gray and bystander 0 gray, 20 of 50 rows contradict their treatment. |

## Limits

The paper does not give a separate dose for the bystander cells. If the dose is defined as the dose delivered to the dish, the bystander groups should carry 1 gray; if as the dose absorbed by the cells themselves, 0 gray. In either case the two bystander groups should carry the same value, so one of them is wrong, and the two directly irradiated groups should both carry 1 gray, so the 10 rows with 0 gray are wrong. NASA's Micronucleus Index for the two directly irradiated groups ('greater than 20' and 'less than 3') follows the matched bystander group, while the paper gives more than 50% for both; this is a separate point that this finding does not cover.

## Check it yourself

1. In study OSD-183 open s_OSD-183.txt (56 columns; column U is 'Factor Value[Radiation Distance]', X is 'Factor Value[Micronucleus Index]', AI is 'Parameter Value[absorbed radiation dose]'): the rows 'direct irradiation (6 micron Mylar)' with 'greater than 20' show '0' in AI, and with 'less than 3' show '1'.
2. In the same file the rows 'bystander (34 micron Mylar)': 'greater than 20' shows '0' and 'less than 3' shows '1'.
3. On GEO open sample GSM1347793: the title says direct, and the treatment protocol says 'exposed to 0 (sham irradiated) or 1 Gy 4He ions'.

## Correction requested

In s_OSD-183.txt, column 'Parameter Value[absorbed radiation dose]', rows keyed by 'Source Name' (for example 'GSM1347793 1'). First request, which does not depend on any open question: rows 'GSM1347793 1' to 'GSM1347797 1' and 'GSM1347818 1' to 'GSM1347822 1' (directly irradiated, 'Factor Value[Micronucleus Index]' 'greater than 20'): present '0', requested '1'. Second request: the bystander rows 'GSM1347788 1' to 'GSM1347792 1' and 'GSM1347813 1' to 'GSM1347817 1' ('less than 3', present '1') and 'GSM1347798 1' to 'GSM1347802 1' and 'GSM1347823 1' to 'GSM1347827 1' ('greater than 20', present '0') must carry one and the same value: '0' if the dose means the dose absorbed by the bystander cells, '1' if it means the dish dose. The paper does not say which; the depositors' statement of how the bystander dose is defined gives it. The directly irradiated rows with 'less than 3' and the sham rows do not change. No processed table needs regenerating.

## Open for the depositing laboratory

Which dose the depositors report for the bystander cells (the dish dose or the dose absorbed by the bystander cells).

## Script and evidence

Script on the live record: [OSD-183_dose_assigned_by_micronucleus_class.py](../../verification-kit/OSD-183_dose_assigned_by_micronucleus_class.py). Evidence sheets: [LA46.md](../evidence/label-reading/verification_A/claims/LA46.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
