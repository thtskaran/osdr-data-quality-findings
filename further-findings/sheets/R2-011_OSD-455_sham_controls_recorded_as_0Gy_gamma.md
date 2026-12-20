# R2-011, OSD-455: two of ten day-7 controls are labelled gamma radiation while the other eight are sham-irradiated

*Finding R2-011 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-011 |
| Working id (needed only to find the evidence files) | LB22 |
| Studies | [OSD-455](https://osdr.nasa.gov/bio/repo/data/studies/OSD-455) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-455_sham_controls_recorded_as_0Gy_gamma.py](../../verification-kit/OSD-455_sham_controls_recorded_as_0Gy_gamma.py) |
| Evidence sheets | [LB22.md](../evidence/label-reading/verification_B/claims/LB22.md) |

## What is wrong

In the OSD-455 sample table, ten animals form the day-7 control group at 0 gray. Eight have the Ionizing Radiation value 'sham-irradiated' and two have 'Cesium-137 gamma radiation'. NASA's processed tables therefore split the ten controls into a group of 8 and a separate group of 2.

## Where

Study OSD-455, sample table s_OSD-455.txt, column 'Factor Value[Ionizing Radiation]', 2 of 10 day-7 controls: Sample Name GSM3537826 (Source Name 'Day7 Control rep9') and GSM3537827 (Source Name 'Day7 Control rep10'). The same value is in the run sheet GLDS-455_array_microarray_v0_runsheet.csv (column 'Factor Value[Ionizing Radiation]', rows GSM3537826 and GSM3537827) and gives the group of the two rows in GLDS-455_array_SampleTable_GLmicroarray.csv (column 'group').

## What NASA's record says

In s_OSD-455.txt, GSM3537826 and GSM3537827 have 'Factor Value[Ionizing Radiation]' 'Cesium-137 gamma radiation', 'Factor Value[Absorbed Radiation Dose]' '0' (unit gray), 'Parameter Value[absorbed radiation dose rate]' '0' and 'Parameter Value[ionizing radiation categorized by source]' 'Not applicable'. GSM3537818 to GSM3537825 ('Day7 Control rep1' to 'Day7 Control rep8') have 'sham-irradiated' with the same dose, rate and source values. In GLDS-455_array_SampleTable_GLmicroarray.csv the two rows are in the group '(Cesium-137 gamma radiation & 0 gray & 7 day)' and the eight in '(sham-irradiated & 0 gray & 7 day)'. At days 1, 2, 3 and 5, all ten 0 gray controls of each day are '(sham-irradiated & 0 gray & N day)'.

## What the independent source says

GEO series GSE124612: samples GSM3537818 to GSM3537827 are titled 'Day7 Control rep1' to 'Day7 Control rep10'. GSM3537825, GSM3537826 and GSM3537827 each have the source name 'whole blood_Day7 Control' and the characteristic 'treatment: Day7 Control'; the GEO records do not distinguish the last two from the other controls. The series description says: 'Male C57BL/6 mice were either sham irradiated as controls or exposed to 1.5, 3, 6 or 10 Gy of gamma-rays.' and 'Ten biological replicates, representing independent mice, were done for each dose and time point, with the exception of the 10Gy dose on day 7, for which only 8 replicates were obtained.' Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The ten GEO sample records are alike, and the GEO series description says that the control mice were sham irradiated and that each dose and time point has ten replicates. NASA's own dose, dose rate and source fields are identical for all ten rows, and the controls of every other time point carry 'sham-irradiated'; only the Ionizing Radiation value of these two rows differs.

## What is built on it

A NASA processed result is built on it: GLDS-455_array_SampleTable_GLmicroarray.csv has the separate group '(Cesium-137 gamma radiation & 0 gray & 7 day)' with 2 samples, and the 8-sample group '(sham-irradiated & 0 gray & 7 day)'. In GLDS-455_array_contrasts_GLmicroarray.csv, 50 of the 650 contrasts involve the 2-sample group, 50 involve the 8-sample group and 2 involve both; the matching columns of GLDS-455_array_differential_expression_GLmicroarray.csv use them. Contrasts meant to use all ten day-7 controls use 8 or 2.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. Of 10 day-7 controls, 8 are 'sham-irradiated' and exactly GSM3537826 and GSM3537827 are 'Cesium-137 gamma radiation'. |
| Blind check | A separate run of the tool that was asked to compare the radiation factor of the day-7 control animals with the group definitions in the paper and GEO, and not told what we had found, reported a discrepancy for these two samples; the scoring of the blind check rated the answer as agreeing with ours, and noted that the two samples enter NASA's contrasts as a separate group of 2. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: of 10 zero-dose day-7 rows, 8 are 'sham-irradiated' and 2 are 'Cesium-137 gamma radiation' (GSM3537826 and GSM3537827). |

## Limits

None.

## Check it yourself

1. Open s_OSD-455.txt in study OSD-455 and compare 'Factor Value[Ionizing Radiation]' for GSM3537825 ('sham-irradiated') and GSM3537826 ('Cesium-137 gamma radiation'); the dose is '0' for both.
2. Open GLDS-455_array_SampleTable_GLmicroarray.csv: GSM3537826 and GSM3537827 are in '(Cesium-137 gamma radiation & 0 gray & 7 day)', GSM3537818 to GSM3537825 in '(sham-irradiated & 0 gray & 7 day)'.
3. Open GEO samples GSM3537825 and GSM3537826: both are 'Day7 Control' with the same source name and treatment.

## Correction requested

In s_OSD-455.txt, column 'Factor Value[Ionizing Radiation]': rows Sample Name GSM3537826 (Source Name 'Day7 Control rep9') and GSM3537827 (Source Name 'Day7 Control rep10'), present 'Cesium-137 gamma radiation', requested 'sham-irradiated', the value of the other 0 gray controls at all five time points. Make the same change in column 'Factor Value[Ionizing Radiation]' of GLDS-455_array_microarray_v0_runsheet.csv, and regenerate GLDS-455_array_SampleTable_GLmicroarray.csv, GLDS-455_array_contrasts_GLmicroarray.csv and GLDS-455_array_differential_expression_GLmicroarray.csv so that the day-7 control group has 10 samples.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-455_sham_controls_recorded_as_0Gy_gamma.py](../../verification-kit/OSD-455_sham_controls_recorded_as_0Gy_gamma.py). Evidence sheets: [LB22.md](../evidence/label-reading/verification_B/claims/LB22.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
