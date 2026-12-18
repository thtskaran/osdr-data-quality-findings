# V2-F  Overall rate: "about 9 clearly wrong-tissue or contaminated samples among roughly 2,900 mouse RNA-sequencing samples (0.3%)"

## Claim as given
About 9 clearly wrong-tissue or contaminated samples among roughly 2,900 mouse RNA-sequencing samples, that is 0.3%.

## What I would see if it were false
If the figure were right, my method run over every mouse study on disk would find about nine samples over the bar and few others; if it were wrong, more (or fewer).

## What NASA's record says today
Not applicable to a single record. The population: 109 mouse studies with processed count tables on disk (`catalogue/studies.csv`, `has_rnaseq_counts` true, organism Mus musculus), giving 3,487 table columns; 3,428 excluding cell-line and tumour studies; 3,365 unique biological samples after removing technical-replicate and library-preparation duplicates (OSD-462 has three preparations of each sample; `checks/18_context_tables.out`). So the population on disk is larger than "roughly 2,900".

## What the original deposit and paper say
Not applicable.

## Method (including controls and error rate)
The flag rule of `summary.md` applied to every column: a foreign tissue family present at 10% or more of the RNA (20% for lymphoid families in lymphocyte-bearing tissues; 15% for adipose) and at least five robust standard deviations above the sample's own study; or the labelled tissue below 20%. Validation: no false call in 2,200 pure simulations at the 10% bar; 0 of 43 atlas samples flagged (a 44th, labelled heart in the atlas, is a thymus). Tier 1 = home tissue is one of the modelled tissues (liver, kidney, heart, skeletal muscle, lung, thymus, spleen, brain parts, colon/caecum) and the call is not lymphoid-only; tier 2 = everything else (indicative).

## Result (numbers)
- 126 samples exceed the bar (`all_flags.csv`): tier 1 = 38, tier 2 = 88.
- Tier 1 by grade: A (labelled tissue under 20% of the RNA) 17; B (labelled tissue 30 or more points below the study's typical value) 9; C (10 to 30 points) 12. As rates of 3,365 unique samples: A 0.5%, A+B 0.8%, all tier 1 1.1%.
- Tier 1 by study: OSD-244 16 (A 9, B 4, C 3), OSD-515 5 (A 3, B 2), OSD-248 4 (A 2, B 1, C 1), OSD-379 4 (B 1, C 3), OSD-274 3 (C), OSD-273 1 (B), OSD-576 1 (A), OSD-580 1 (A), OSD-949 1 (A), OSD-236 1 (C), OSD-245 1 (C).
- The nine samples named in the claim set (V1; the five RR-6 thymus samples; RR-6 lung G4; liver M83; liver GL5) all pass my bar (grades A or B): the claim's nine are real. But the list is not complete: tier 1 grade A and B contains 26 samples (17 grade A), i.e. 17 more than nine, and the "weaker" cases F7-F9 (OSD-515) and GSM7711936 (OSD-949) are grade A as well; only OSD-563 F1 is not a case.

## Innocent explanations considered
- Different definitions: if "clearly wrong tissue" means grade A only, 17 (0.5%); if the nine are "clearly" and the rest "weaker", the nine remain right but the total of confident cases is about three times larger. The percentages move by a factor of about 1.5 to 4 depending on the definition, never down to 0.3% for a complete list.
- Overcounting: the 38 tier-1 samples are unique biological samples (no technical replicates), and every one is at least 10 percentage points beyond the study's own typical foreign level.
- Undercounting: admixtures under about 5% are not detectable; skin, bone, eye, adrenal, optic nerve, mammary and other tissues without marker sets (tier 2) are only indicatively screened; so the true number is higher than my number as well.

## Verdict
NOT CONFIRMED as a complete rate: 9 is a correct set of real cases but a lower bound. My count of confident wrong-tissue or contaminated samples is 17 (grade A) to 38 (tier 1) of 3,365 unique samples (0.5% to 1.1%), plus 88 indicative ones.

## Who appears to be wrong
The previous reader's count (incomplete), not NASA.

## Correction to request
None for NASA from this claim alone; for a report to NASA use the per-study lists in `all_flags.csv`.

## Five-minute check
Open `all_flags.csv`, filter `tier` starting with "1" and `grade` starting with "A".

## Confidence
High that 9 is an undercount; medium on the exact total, which depends on the bar. Would be raised by an independent tissue classifier (a second marker source) or pathology notes.

## Scripts and outputs
`checks/12_flags.py`, `19_build_all_flags.py`, `20_summary_counts.py` (+ `.out`); `all_flags.csv`, `all_flags_numeric.csv`.
