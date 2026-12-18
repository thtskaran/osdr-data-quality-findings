# X4-C. OSD-667 (Rodent Research 10): age at euthanasia

## Claim as given
Age at euthanasia is recorded as 15-16 weeks for flight, ground and vivarium animals, the same as the baseline group, where OSD-462, 563, 564, 612, 899 and 900 give 18-20 weeks.

## What I would see if it were false
The animals of OSD-667 would be younger, or the dates in 667 would allow a 15-16 week age.

## What NASA's record says today
Live ISA zip of OSD-667 (downloaded 2026-12-18) identical to local. `s_OSD-667.txt`: `Characteristics[Age at Launch]` = 14-15 weeks (all 39 rows); `Parameter Value[Age at Euthanasia]` = 15-16 for all 39 rows (Basal 10, Flight 9, Ground 10, Vivarium 10); `Comment[Euthanasia Date]`: Basal 13-Dec-2020; Flight 02/03-Jan-2021; Ground 05/06-Jan-2021; Vivarium 05/06-Jan-2021. Description: launched 6 Dec 2020 on SpX-21, "28-29 days in microgravity (January 2 and 3, 2021)".

## What the original deposit and paper say
Study text and dates of the record itself. Siblings (`checks/c_scan.out`): OSD-462 (no age at euthanasia field), 563/564: 18-19 (flight and ground), 612: 18-19, 900: basal 15-16, flight 18-19, ground and vivarium 19-20, 899: basal 15-16, flight 18-19, ground/vivarium 19-20.

## Method
Arithmetic: age at euthanasia = age at launch + (euthanasia date - launch date). 14-15 wk + 27 d (Dec 6 to Jan 2) = 17.9-18.9, i.e. 18-19; ground (Jan 5-6, +30-31 d) 18.4-19.4 i.e. 18-20; basal (Dec 13, +7 d) 15-16.

## Result
Basal 15-16 is correct (matches). For flight, ground, vivarium rows 15-16 is impossible given the record's own launch age and dates; it is a copy of the basal value. Wrong rows: 29 (flight 9, ground 10, vivarium 10).

## Innocent explanations considered
Age at launch being wrong instead: all siblings agree on 14-15. A different cohort: the description is the same RR-10 cohort.

## Verdict
CONFIRMED (29 of 39 rows; the 10 basal rows are right).

## Who appears to be wrong
NASA's metadata record of OSD-667 (table filled with the basal value).

## Correction to request
`s_OSD-667.txt`, `Parameter Value[Age at Euthanasia]`: Space Flight rows 15-16 -> 18-19; Ground Control and Vivarium Control rows 15-16 -> 19-20 (as in OSD-899/900; 18-19 is the value used by 563/564/612 for ground).

## Five-minute check
In s_OSD-667 compare Age at Launch (14-15), euthanasia dates (2-6 Jan 2021) and launch date 6 Dec 2020 from the description; then open s_OSD-900 and compare the Age at Euthanasia column.

## Confidence
High.

## Scripts and outputs
`checks/c_scan.py`, `c_scan.out`, `c_scan2.py`, `c_scan2.out`.
