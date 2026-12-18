# V1-E  The mislabelling is already in the original deposit that NASA copied, and the paper's own analysis is unaffected

## Claim as given
The mislabelling is already present in the original public deposit that NASA copied, and the published paper's own analysis is unaffected (its dose classifier worked), so the deposit's labels differ from what the authors analysed.

## What I would see if it were false
NASA's labels differ from the GEO / ArrayExpress records (NASA introduced the error), or the paper's classifier fails when run with the deposited labels' structure as well, or the paper's accuracy is reproduced with the deposited labels.

## What NASA's record says today
See V1-A. NASA's ISA = GEO labels, plus a NASA-added `Characteristics[Study Subject]` (1..10 in the same blocks of five).

## What the original deposit and paper say
- GEO GSE8917: submitted 30 Aug 2007, series public 1 Jul 2008, samples and series last updated **8 Feb 2013** (the day GSE44201 was prepared). Sample records carry `Gender`/`Age` and a title of the form `ExVivoBlood_<time>hr_<dose>Gy_rep<n>`. I could not see the pre-2013 version (Wayback Machine unavailable, no snapshot found), so I cannot say whether sex/age were in the 2007/2008 record; the current record, the ArrayExpress E-GEOD-8917 SDRF and NASA's ISA all agree with each other for 50/50 samples.
- Raw files (Feature Extraction text, extracted 16 Aug 2007): barcode and scan date in each header. GSM numbers run in ascending barcode order along GSM225984...GSM226033 (script 21), and the deposited labels are a perfectly regular template over that list: ten blocks of five, doses 0, 0.5, 2, 5, 8 in each block, first 25 labelled 6 h, last 25 labelled 24 h, `rep` = block number.
- Paper 1 (PMC2478639): 5 male + 5 female donors, ages 20-53, 6 h: 2 male 3 female, 24 h: 3 male 2 female; classifier results as in V1-B.

## Method
(1) Compared labels across NASA ISA, GEO sample records (GSE8917, GSE44201), ArrayExpress SDRF. (2) Read barcode/scan date from the 50 raw headers and compared the physical hybridisation sets with the template blocks. (3) Replicated the paper's classifier approximately: leave-one-out nearest centroid on the 59 signature genes of Table 1 (88 probes; BRB-ArrayTools settings: log2, median-centred by gene), with deposited dose labels vs reconstructed dose labels, 200 random label permutations as null (script 15).

## Result
- **In the deposit, not NASA**: GEO, ArrayExpress and NASA carry identical sex/age/dose/time labels for all 50 arrays (labels equal in all three). NASA added only the `Study Subject` number (inherits the same blocks). NASA's SampleTable `group` strings are generated from them.
- **Where the error entered (structure)**: ten physical sets of five arrays (hybridised together, consecutive barcodes, same scan day): P1 = GSM225984-88, P2 = GSM225989-93, P3 = -94..98, P4 = -99..226003, P9 = {226004, 226005, 226026, 226027, 226028}, P5 = 226006-10, P6 = {226011-14, 226025}, P7 = {226015-18, 226024}, P8 = 226019-23, P10 = 226029-33. Six of the ten template blocks coincide with one set (blocks 1, 2, 3, 4, 8, 10); blocks 5, 6, 7, 9 are cut across sets P9/P5/P6/P7 (a sliding displacement). Three sets have members whose barcodes lie outside the run of their set mates: P9 (251239151048-49 vs 151974-76), P7 (151853) and P6 (151892), so when the files were sorted by barcode and cut into fives, they landed in the wrong blocks. So the labels were laid over the barcode-sorted list as if each donor occupied five consecutive positions in the template order; this fits only part of the data. It is not a simple shift of all arrays, not random, and not confined to one time point; for donor grouping it is confined to the 20 arrays of the four displaced blocks (GSM226004-226018 and GSM226024-226028); 7 arrays (GSM226004, 226005, 226009, 226010, 226014, 226024, 226025) sit in a deposited block whose other members belong to a different physical set, and in the other 13 the block is mostly one set but carries the wrong donor attributes, plus two dose-swapped arrays in P2; the dose and sex labels are further wrong where the template's donor/dose order does not match the real hybridisation order.
- **Dose labels inside sets**: rotated by two positions in P5 and P6 (labelled 2,5,8,0,0.5), by one in P7, irregular in P9, two arrays swapped in P2 - consistent with the template being right for the *positions* but the arrays having been hybridised in a different order than the template assumed, with some hybridisation-side swapping on top.
- **Sex**: not explained by the template alone. Of the 10 deposited donors, sex agrees with the gene-sex of the physical set that carries that donor's *position* for 10 of 50 arrays only. Two accounts fit (V1-summary section 3): S (time groups as deposited; sex inverted for all ten donors; the ten donor sexes in deposit order are the exact complement of the ten gene-sexes of the sets in barcode order, permutation chance 0.0096) and T (the two groups of five donors have their 6 h / 24 h labels swapped; then the gene-sexes reproduce the paper's per-time donor counts exactly with no sex inversion). External time references favour T (OSD-155 6 h controls resemble the group labelled 24 h - Spearman 0.55 to 0.82; OSD-157 48 h controls resemble the other group, -0.59 to -0.82, over 235/64/31 time-informative probes at |t| > 6/8/10; neutrophil transcripts, which decay in culture, are lower in the later-resembling group), the position/complement coincidence favours S. Unresolved; the laboratory can settle it in minutes from its barcode sheet.
- **Paper's analysis**: with deposited dose labels the replication gives 38% five-dose and 48% four-range accuracy (random-label null 20%, max 36%); with the reconstructed doses 66% and 92% (paper: 78% and 98% with its exact 74 features; I use all probes of the signature symbols). The authors' reported performance, including the specific error pattern (only 5<->8 Gy confusions), cannot have been produced from the deposited dose labels: the authors analysed correctly labelled doses.
- But the paper's *sex statements* (donor counts by sex and time) coincide with the deposit labels, so the sex problem is not confined to the deposit: under S the paper's counts are inverted; under T the paper's counts are correct and only the per-array assignment in the deposit is wrong. Which of the two holds is the unresolved point above.

## Innocent explanations considered
- NASA introduced the error in curation: no (labels identical to GEO/AE; NASA added only Study Subject).
- The 2013 GEO update introduced it: cannot exclude (pre-2013 record unavailable); the ArrayExpress copy was loaded from GEO and also has it.
- The paper used a different, correct sheet and the deposit was built later from another list: this is what the classifier replication implies.
- My replication is only approximate (probes by symbol, not the paper's 74 features): hence the absolute numbers are lower, but the ordering (deposit labels far worse than reconstructed labels, null 20%) is robust.

## Verdict
CONFIRMED IN PART. (a) Present in the original deposit and copied faithfully by NASA: confirmed (cannot see the 2007-08 version). (b) The authors' dose analysis was done on correct dose labels, not the deposited ones: supported (replication 38% vs 66%; paper 78%). (c) "The paper's analysis is unaffected" is too strong for sex: the paper's sex counts match the deposit and may share the error (depends on S vs T).

## Who appears to be wrong
The depositing laboratory (sample-to-array assignment when GSE8917 was built, and the sex records - the paper's text carries the same sex records); GEO and ArrayExpress propagated it; NASA copied it. Not NASA's processing.

## Correction to request
To the depositing laboratory (contact on GSE8917: Columbia University Medical Center, Center for Radiological Research): supply the barcode (251239149561 ... 251239152028) to donor, sex, age, time, dose sheet; update GSE8917 sample records and, via GEO, GSE44201 samples GSM1080589-GSM1080613 and GSM1080624-GSM1080648; consider an erratum for the donor sex/time counts if inverted. To NASA: add a curation note now; once the lab answers, correct Sex, age, Study Subject, dose, time for the arrays in `proposed_relabelling.csv` in OSD-152 and OSD-157 and regenerate normalised/DE tables with correct groups.

## Five-minute check
Open GEO GSE8917 -> GSM225984 and GSM226006; download the supplementary file list; the raw file's first data line after the `FEPARAMS` header row has `FeatureExtractor_Barcode` (251239149561, 251239151739). Barcodes ascend with the GSM number. Then look at the Gender/dose labels of GSM226004-008 (all "rep5, 36 years, female") against expression: GSM226004-05 are male (RPS4Y1 high) and 226006-08 female (XIST high): one labelled donor made of two different people.

## Confidence
High for "in the deposit, copied by NASA", for the set structure and for "dose labels cannot be what the classifier used". Low-medium for where in the lab/deposit chain each part entered and for S vs T. Would be raised by: the lab's barcode sheet, or the 2007/2008 GEO record.

## Scripts and outputs
checks/08_raw152_barcodes_scandates.tsv, 15_paper_classifier_replication.py/.out, 20_build_proposed_relabelling_152.py/.out, 21_structure_facts_and_48h_control.py/.out, 12_time_robustness_152.py/.out, 26_time_orientation_biology.py/.out, 27_time_orientation_external_references.py/.out.
