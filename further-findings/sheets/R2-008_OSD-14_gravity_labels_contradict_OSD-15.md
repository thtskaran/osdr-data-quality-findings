# R2-008, Gravity labels of five of eight OSD-14 arrays contradict NASA's protocol text; two also contradict OSD-15

*Finding R2-008 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-008 |
| Working id (needed only to find the evidence files) | LA02 |
| Studies | [OSD-14](https://osdr.nasa.gov/bio/repo/data/studies/OSD-14) |
| Seriousness | 1 |
| Where the error is | Side not determined |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-14_gravity_labels_contradict_OSD-15.py](../../verification-kit/OSD-14_gravity_labels_contradict_OSD-15.py) |
| Evidence sheets | [LA02.md](../evidence/label-reading/verification_A/claims/LA02.md), [F6.md](../evidence/label-second-check-x9/claims/F6.md) |

## What is wrong

OSD-14 assigns the three arrays grown in the horizontal rotating wall vessel (RWV) to the simulated-microgravity group and the two arrays grown in the vertical vessel to the normal-gravity group. The protocol text in NASA's own OSD-14 investigation file says the reverse: vertical position is LSMMG (low-shear modelled microgravity) and horizontal position is NG (normal gravity). NASA's OSD-15 also labels the same two vertical arrays as simulated microgravity, so OSD-14 and OSD-15 disagree about the same arrays.

## Where

Study OSD-14, sample table s_OSD-14.txt, column 'Factor Value[Microgravity Simulation]', 5 of 8 rows (GSM numbers are sample accessions of the Gene Expression Omnibus, GEO): Paer_PA01_cells_RWV-H_Rep1 (GSM424829), Paer_PA01_cells_RWV-H_Rep2 (GSM424830), Paer_PA01_cells_RWV-H_Rep3 (GSM424831), Paer_PA01_cells_RWV-V_Rep1 (GSM424832), Paer_PA01_cells_RWV-V_Rep2 (GSM424833). The same groups appear in the processed files GLDS-14_array_SampleTable_GLmicroarray.csv (column 'group'), GLDS-14_array_contrasts_GLmicroarray.csv and GLDS-14_array_differential_expression_GLmicroarray.csv, and in the run sheet GLDS-14_array_microarray_v0_runsheet.csv (column 'Factor Value[Microgravity Simulation]', same 8 rows, same values). The comparison is with the protocol text in the investigation file i_E-GEOD-16970_investigation.txt of OSD-14 and with the sample table s_OSD-15.txt, column 'Factor Value[Microgravity Simulation]', rows Paer_PA01_cells_RWV-V_Rep1 (GSM424832) and Paer_PA01_cells_RWV-V_Rep2 (GSM424833).

## What NASA's record says

In s_OSD-14.txt the three RWV-H rows (GSM424829, GSM424830, GSM424831) have 'uG by RWV' and the two RWV-V rows (GSM424832, GSM424833) have '1G by RWV'. The three RPoM rows (GSM424834, GSM424835, GSM424836) have 'uG by random positioning machine' and are not affected. In s_OSD-15.txt the same two arrays, GSM424832 and GSM424833, have 'uG by rotating wall vessel'. The investigation file i_E-GEOD-16970_investigation.txt of OSD-14 contains the protocol sentence 'Identical bioreactors were mounted in triplicate on (i) a RWV device in vertical position (LSMMG) (Cellon), (ii) a RWV device in horizontal position (NG) and (iii) the center of the inner Random Positioning Machine (RPM) frame (RG) (Fokker Space)'.

## What the independent source says

GEO series GSE16970 gives GSM424829, GSM424830 and GSM424831 the titles 'RWV horizontal - biological replicate 1', 'RWV horizontal - biological replicate 2' and 'RWV horizontal - biological replicate 3', the source name 'normal gravity' and the characteristic 'culture: bacteria cultured in a RWV device in horizontal position (NG)'. GSM424832 and GSM424833 are titled 'RWV vertical - biological replicate 1' and 'RWV vertical - biological replicate 2', with the source name 'RWV' and the characteristic 'culture: bacteria cultured in a RWV device in vertical position (LSMMG)'. The GEO treatment protocol of every sample contains the same protocol sentence as NASA's investigation file. The abstract (PMID 20236169) compares the 'low shear modelled microgravity (LSMMG) environment of the RWV' with 'the normal gravity control (NG)'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's own files contradict each other.

## How we know

What is shown is that NASA's own files contradict each other: the factor column of s_OSD-14.txt, the protocol text in NASA's OSD-14 investigation file and the sample table s_OSD-15.txt cannot all be right, and the depositors' GEO sample records agree with the protocol text and with OSD-15. Which label matches the hardware is not shown: the depositors' words 'vertical' and 'horizontal' could in principle describe the hardware the other way round, and we have no source that says so. For that reason we do not name the side that is in error.

## What is built on it

A NASA processed result is built on it: the SampleTable file GLDS-14_array_SampleTable_GLmicroarray.csv gives RWV-H the group '(uG by RWV)' and RWV-V the group '(1G by RWV)'. All six contrasts in GLDS-14_array_contrasts_GLmicroarray.csv, for example '(1G by RWV)v(uG by RWV)' and '(uG by RWV)v(uG by random positioning machine)', and the matching Log2fc, T.stat, P.value and Adj.p.value columns of the differential expression table, use that assignment. If the depositors' assignment is right, the sign of the vessel effect in the vessel-against-vessel contrasts is reversed and the comparisons with the random positioning machine group use the wrong vessel group; we have not shown which assignment is right.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The five OSD-14 rows carry the labels listed above, and the GEO records of GSM424829 to GSM424833 say horizontal (NG) and vertical (LSMMG). |
| Second, independent check | Confirmed. A separate run of the tool found the same five labels in OSD-14 and the opposite label for GSM424832 and GSM424833 in OSD-15, and read the same GEO text. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, objected that the words 'horizontal' and 'vertical' are ambiguous, found that NASA's own protocol text says vertical is LSMMG, and kept the finding. The point that would change it is a depositor statement that 'vertical' meant the reverse of the depositors' own '(LSMMG)' tag. |
| Reprocessing with corrected labels | Could not decide. A prediction written beforehand said that, with the depositors' labels, the random positioning machine arrays (which the paper calls highly similar to normal gravity) should lie closer to the horizontal arrays, and the alginate genes plus algU should be higher in the vertical arrays. The genome-wide readout favoured the depositors' labels: 14 probe sets differ by more than 1 log2 between the horizontal arrays and the random positioning machine arrays, against 78 for the vertical arrays. The alginate readout did not: the mean difference vertical minus horizontal over 13 genes was -0.05 log2, within the range of random 13-gene sets (P = 0.22), with algU (PA0762) higher in vertical arrays by 1.53 log2 (Welch P = 0.021) and the 12 alginate operon probe sets lower. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: 5 of 8 OSD-14 labels differ from the depositors' records, and 2 arrays (GSM424832, GSM424833) are labelled differently in OSD-14 and OSD-15. |

## Limits

The words 'vertical' and 'horizontal' can describe either the vessel or its axis of rotation. In the usual arrangement of a rotating-wall vessel the low-shear (simulated-microgravity) condition is rotation about a horizontal axis, with the vessel itself standing upright, and the control is rotation about a vertical axis. The depositors' 'vertical position (LSMMG)' fits that arrangement if it describes the vessel, and is its reverse if it describes the axis; NASA's factor in OSD-14 fits 'horizontal' and 'vertical' naming the axis, while the protocol text and OSD-15 fit them naming the vessel. We have found no statement of the depositors saying which they mean. Whichever is right, NASA's OSD-14 and OSD-15 label the same two arrays differently, which is the finding. The finding does not prove which label matches the hardware; expression data lean towards the depositors' assignment but did not decide it, with three horizontal and two vertical arrays.

## Check it yourself

1. Open s_OSD-14.txt in study OSD-14 and read column 'Factor Value[Microgravity Simulation]' for GSM424832: it is '1G by RWV'.
2. Open s_OSD-15.txt in study OSD-15 and read the same column for the same array, GSM424832: it is 'uG by rotating wall vessel'.
3. Search i_E-GEOD-16970_investigation.txt in OSD-14 for 'vertical position (LSMMG)': the protocol text says vertical is LSMMG and horizontal is NG.
4. Open GEO sample GSM424829: title 'RWV horizontal - biological replicate 1', source name 'normal gravity', and 'horizontal position (NG)'.

## Correction requested

We ask first for this change, because the protocol text in NASA's investigation file, the OSD-15 sample table and the depositors' GEO records agree with each other. In s_OSD-14.txt, column 'Factor Value[Microgravity Simulation]': rows Paer_PA01_cells_RWV-H_Rep1, Paer_PA01_cells_RWV-H_Rep2 and Paer_PA01_cells_RWV-H_Rep3 (GSM424829 to GSM424831), present 'uG by RWV', requested '1G by RWV'; rows Paer_PA01_cells_RWV-V_Rep1 and Paer_PA01_cells_RWV-V_Rep2 (GSM424832, GSM424833), present '1G by RWV', requested 'uG by RWV'. Make the same change in column 'Factor Value[Microgravity Simulation]' of GLDS-14_array_microarray_v0_runsheet.csv, and regenerate GLDS-14_array_SampleTable_GLmicroarray.csv, GLDS-14_array_contrasts_GLmicroarray.csv and GLDS-14_array_differential_expression_GLmicroarray.csv. If the depositors' methods show that their 'vertical' and 'horizontal' are the reverse of what they wrote, ask instead for the change to the protocol text in i_E-GEOD-16970_investigation.txt and to rows Paer_PA01_cells_RWV-V_Rep1 and Paer_PA01_cells_RWV-V_Rep2 of s_OSD-15.txt.

## Open for the depositing laboratory

Whether the vertical-position vessel was the simulated-microgravity vessel, as the depositors' text says. The depositors' methods record can settle it; expression data did not.

## Script and evidence

Script on the live record: [OSD-14_gravity_labels_contradict_OSD-15.py](../../verification-kit/OSD-14_gravity_labels_contradict_OSD-15.py). Evidence sheets: [LA02.md](../evidence/label-reading/verification_A/claims/LA02.md), [F6.md](../evidence/label-second-check-x9/claims/F6.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
