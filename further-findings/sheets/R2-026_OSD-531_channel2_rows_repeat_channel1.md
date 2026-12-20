# R2-026, Four of eight rows, the Cy3 channel of every two-colour array, carry the wrong stem flank

*Finding R2-026 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-026 |
| Working id (needed only to find the evidence files) | LP02 |
| Studies | [OSD-531](https://osdr.nasa.gov/bio/repo/data/studies/OSD-531) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-531_channel2_rows_repeat_channel1.py](../../verification-kit/OSD-531_channel2_rows_repeat_channel1.py) |
| Evidence sheets | [LP02.md](../evidence/label-reading/verification_P/claims/LP02.md), [G2.md](../evidence/label-second-check-x10/claims/G2.md) |

## What is wrong

Each of the four two-colour arrays of OSD-531 compares the lower flank with the upper flank of gravistimulated inflorescence stems, at 10 or 30 minutes, with the dyes swapped in the second replicate. NASA's sample table gives the Cy3 sample of each array the same flank, in Factor Value[Tissue segment] and in Source Name, as the Cy5 sample of that array, so by NASA's record each array compares a flank with itself. GEO's channel records give the Cy3 channel the opposite flank, and NASA's own raw array files agree with GEO.

## Where

Study OSD-531, sample table s_OSD-531.txt, columns 'Factor Value[Tissue segment]' and 'Source Name'; 4 of 8 rows: GSM1410577 2, GSM1410578 2, GSM1410579 2 and GSM1410580 2, the rows whose Label in the assay table a_OSD-531_transcription-profiling_dna-microarray_Agilent.txt is 'Cy3'.

## What NASA's record says

Factor Value[Tissue segment] is 'Lower flanks' for both GSM1410577 1 (Cy5) and GSM1410577 2 (Cy3) and for both GSM1410579 1 and GSM1410579 2, and 'Upper flanks' for both GSM1410578 1 and GSM1410578 2 and for both GSM1410580 1 and GSM1410580 2. The Cy3 row of each array repeats the Source Name of the Cy5 row, for example 'Gravi-stimulated at 10 min replicate 1 lower flanks' for both rows of GSM1410577. Both rows of each array point to one raw file named 'up_vs_low', for example GLDS-531_microarray_GSM1410577_up_vs_low-10_rep1.txt.gz.

## What the independent source says

GEO series GSE58417, sample records GSM1410577 to GSM1410580, read on 19 December 2026 (UTC): GSM1410577 ('Gravi-stimulated at 10 min replicate 1') has channel 1, Cy5, 'Lower flanks at 10 min' and channel 2, Cy3, 'Upper flanks at 10 min'; GSM1410578 ('Gravi-stimulated at 10 min replicate 2 (dye swapped)') has channel 1, Cy5, 'Upper flanks at 10 min' and channel 2, Cy3, 'Lower flanks at 10 min'; GSM1410579 and GSM1410580 follow the same pattern at 30 min. The paper (Taniguchi et al. 2014, Plant Signal Behav 9:e29570, PMID 25763694, PMC4203507) compares the two flanks and states: 'Two hybridization including dye swap was performed for each experiments.'

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** The further line is the expression data in NASA's own raw array files, read against the labels: the paper's marker genes differ several-fold between the two channels of each 30-minute array, and the difference reverses with the dye swap, as GEO's channel records require.

## How we know

NASA's Cy5 rows agree with GEO on all 4 arrays; only the Cy3 rows differ, each repeating the Cy5 row of its own array. NASA's raw files decide between the two records: in GLDS-531_microarray_GSM1410579_up_vs_low-30_rep1.txt.gz the paper's lower-flank marker IAA5 (At1g15580) reads 6,610 in Cy5 against 984 in Cy3, and in the dye-swapped GLDS-531_microarray_GSM1410580_up_vs_low-30_rep2.txt.gz 813 in Cy5 against 5,275 in Cy3, while the two channels' values of the housekeeping gene ACT2 (At3g18780) differ by less than 6% of the lower value on both arrays. Two channels holding the same flank could not differ 6.5- to 6.7-fold and reverse with the dye swap.

## What is built on it

No NASA processed table uses this value. NASA holds the four raw array files and the metadata only. Anyone who groups the eight channel samples by Factor Value[Tissue segment] gets a 'Lower flanks' group and an 'Upper flanks' group that each hold two lower-flank and two upper-flank channels, so the flank comparison for which the study was made cannot be made from NASA's labels.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 4 of 8 rows. In NASA's raw files, early auxin-responsive marker genes, expected higher on the lower flank, are higher in the channel GEO calls the lower flank at 30 minutes (IAA5 log2 Cy5/Cy3 +2.75 on GSM1410579 and -2.70 on the dye-swapped GSM1410580), with reference genes near zero. |
| Second, independent check | Confirmed: with GEO's channel assignment, NASA's raw files reproduce the paper's Table 1 at 30 minutes, led by ACS4 (At2g22810, 8.5-fold against the paper's 8.63) and IAA5 (At1g15580, 6.6-fold against 6.60), with the sign reversing at the dye swap. |
| Defence review | Stands. A genome-wide test fixed in advance (correlation of per-gene log ratios between the two arrays of a time point) did not decide (+0.05 at 30 minutes). The raw values of the genes the paper reports decide: at 30 minutes the two channels of one array differ 3.7- to 9.9-fold for ACS4, IAA5, At5g66580, BGL2 and SAUR19, and the difference reverses with the dye swap, while housekeeping genes stay level. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: the 4 Cy3 rows disagree with GEO's channel records and the 4 Cy5 rows agree. Finding reproduced. |

## Limits

The genome-wide test fixed in advance by the defence review did not decide; the conclusion rests on the raw values of the genes the paper reports. These differ several-fold between the two channels of each 30-minute array. On the two 10-minute arrays (GSM1410577, GSM1410578) the differences are small (log2 Cy5/Cy3 ratios of 0.14 to 0.54 in absolute value), and 9 of the 10 values of the five genes in the defence review have the sign that GEO's channel records predict (ACS4 on GSM1410577, at a low signal of Cy5 99.8 against Cy3 132.2, does not); for the two 10-minute Cy3 rows the correction rests mainly on GEO's channel records. NASA's records follow no single practice for the second row of a two-colour array (in OSD-11 the genomic-DNA reference row repeats the first row's factor value; in OSD-396 the reference row has 'Not Applicable'), so this finding is a disagreement between NASA's record and GEO's channel records for the four rows named, not a departure from a rule.

## Check it yourself

1. Open s_OSD-531.txt from the OSD-531 metadata archive: rows GSM1410577 1 and GSM1410577 2 both have Factor Value[Tissue segment] (column 20) 'Lower flanks' and the same Source Name.
2. Open a_OSD-531_transcription-profiling_dna-microarray_Agilent.txt: GSM1410577 1 has Label 'Cy5', GSM1410577 2 has Label 'Cy3', and both point to GLDS-531_microarray_GSM1410577_up_vs_low-10_rep1.txt.gz.
3. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM1410577: channel 1 'Lower flanks at 10 min', Cy5; channel 2 'Upper flanks at 10 min', Cy3.

## Correction requested

In s_OSD-531.txt, column 'Factor Value[Tissue segment]': GSM1410577 2 and GSM1410579 2 from 'Lower flanks' to 'Upper flanks'; GSM1410578 2 and GSM1410580 2 from 'Upper flanks' to 'Lower flanks'. Column 'Source Name' of the same four rows: GSM1410577 2 from 'Gravi-stimulated at 10 min replicate 1 lower flanks' to 'Gravi-stimulated at 10 min replicate 1 upper flanks'; GSM1410578 2 from 'Gravi-stimulated at 10 min replicate 2 (dye swapped) upper flanks' to 'Gravi-stimulated at 10 min replicate 2 (dye swapped) lower flanks'; GSM1410579 2 from 'Gravi-stimulated at 30 min replicate 1 lower flanks' to 'Gravi-stimulated at 30 min replicate 1 upper flanks'; GSM1410580 2 from 'Gravi-stimulated at 30 min replicate 2 (dye swapped) upper flanks' to 'Gravi-stimulated at 30 min replicate 2 (dye swapped) lower flanks'. No processed table exists to regenerate.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-531_channel2_rows_repeat_channel1.py](../../verification-kit/OSD-531_channel2_rows_repeat_channel1.py). Evidence sheets: [LP02.md](../evidence/label-reading/verification_P/claims/LP02.md), [G2.md](../evidence/label-second-check-x10/claims/G2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
