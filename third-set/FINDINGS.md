# Further record findings, third set

This is a third set of findings on records in NASA's Open Science Data Repository (OSDR). It has 63 entries, one question, and five additions to previously reported items. The Studies fields of the entries and question identify 89 studies.

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool.

These observations extend the earlier reports. R3-020 includes one previously reported tag discrepancy. Related findings identify earlier observations on the same samples or fields.

Ids such as A5 or C15 are findings of the first report. Ids such as R2-076 are findings of the second report, and ids such as N07, LA20 or T18 are its lesser items and quality observations. R3-024 is a question and stands near the end. The numbering has one gap.

## Seriousness

| Seriousness | Meaning | Entries |
|---|---|---|
| 1 | A credible apparent assignment error involving an analysis group, experimental condition or sample-to-file mapping. | 7 |
| 2 | A substantive disagreement between recorded values, or between a recorded value and the observed data, including counts. | 32 |
| 3 | A smaller inconsistency, omission or difference in description. | 24 |

"Stands" means that the discrepancy is present in our copies of NASA's files. It does not mean that we know which side is right. "Stands with a caveat" means that a limit applies, and the entry names it.

Where an entry rests on expression or on spike-in counts, it describes a property of the reads. The table may still be right about the animal or the tube. Some suggested checks require records that NASA may need to request from the depositor.

The two reports use the scale given in the [README](../README.md) of this repository. This set words the classes for its own entries.

## How the spike-in comparison works

The two ERCC ExFold spike-in mixes hold the same 92 transcripts in different proportions. For the libraries included in the spike-in comparison, we compared the recorded mix with the relative amounts of the 92 transcripts recovered in the reads. Recovery can differ between transcripts and preparation methods.

Subgroup A is four times as concentrated in Mix 1 as in Mix 2. Subgroup D is half as concentrated in Mix 1 as in Mix 2. For each library we took log2 of the summed counts of subgroup A over the summed counts of subgroup D, from NASA's RSEM count table, with 0.5 added to each sum. The tables below call this number the A/D value. Its nominal value is +1 for Mix 1 and -2 for Mix 2.

A second analysis compared individual transcripts with reference profiles. A third adjusted for differences in transcript recovery using other studies with two distinguishable mix profiles. It used the same kit family where possible and other kit families for OSD-255. The five entries reporting an opposite mix include only libraries for which the three methods agreed.

For each mix we calculated the Pearson correlation between log2 counts and log2 concentrations, using transcripts with positive counts, as in NASA's fit for the recorded mix. The unrecorded mix fitted better in all 59 libraries of entries R3-010, R3-011, R3-014, R3-016 and R3-017. We ran the same fit on 820 other libraries with at least 10,000 spike-in counts, from 18 studies. The recorded mix fitted better in 817 of them. The other three are in question R3-024. One library, 571577 of OSD-418, is left out because its counts are a copy of another sample's (finding A7).

All these analyses use the same NASA count tables, the same assay tables and the same concentration table of the manufacturer. They are not separate measurements. They cannot show whether the discrepancy lies in the assay table, the vial or the library name. We have not tested whether any of this affects published results.

## Copies of NASA's files

The files were read from our copies of NASA's files, made between 16 December 2026, 20:31 and 17 December 2026, 21:13 UTC. NASA's file listings of the studies were saved just before, at 20:28 UTC on 16 December 2026. The column `date_of_our_copy` of the evidence table gives the date on the machine that made the copy, 17 December 2026, or 18 December 2026 for two files of OSD-253. NASA's ERCC analysis reports were downloaded on 23 December 2026. The supporting values, source files and calculation descriptions are listed in [evidence.csv](evidence.csv). The entries are also in [findings.csv](findings.csv) and the additions in [additions.csv](additions.csv). In the evidence table, 'text' identifies a passage. The row key gives its location or context. A row key beginning 'all' describes a selection of rows.

## Index

| Id | Seriousness | Finding |
|---|---|---|
| R3-003 | 1 | RR-7 kidney (OSD-253) and skin (OSD-254): four libraries have the expression profile of the other mouse strain |
| R3-004 | 1 | OSD-616: two names conflict with time or loading fields, and six assay rows point to filenames bearing other rat IDs |
| R3-005 | 1 | RR-10 colon (OSD-667) and cecum (OSD-899): three libraries have the profile of the other p21 line, and a fourth is ambiguous |
| R3-006 | 1 | Eight of 359 OSD-694 samples have a humidity, wetness time or treatment that differs from the sample name |
| R3-047 | 1 | The row of one OSD-212 flight sample also lists read files that carry the number of a vivarium sample |
| R3-048 | 1 | Eight OSD-723 samples have another organism part than the other samples with names of the same kind |
| R3-049 | 1 | OSD-855 records lunar regolith exposure and Earth surface provenance for the same lettuce sample |
| R3-001 | 2 | OSD-203 retina sample M115 is recorded as unloaded, and its two names fit the loaded controls |
| R3-002 | 2 | Two of 32 OSD-207 fly head libraries recorded as female have sex-gene expression that does not fit the record |
| R3-009 | 2 | Seven SpaceX-9 studies give 26 September 2016 for Mission End, and an eighth gives 29 August |
| R3-010 | 2 | OSD-162: six RR-3 eye libraries favour the opposite spike-in mix |
| R3-011 | 2 | OSD-168: all eight spiked RR-3 flight and ground liver libraries favour the opposite spike-in mix |
| R3-012 | 2 | Twenty-six libraries with a recorded spike-in mix have under 1% of the spike-in counts of their study's other libraries |
| R3-013 | 2 | The liver and skin tables of MHU-2 differ on which of mice F6 and F11 is labelled 'with FOS' |
| R3-014 | 2 | Ten single libraries in seven studies favour the other spike-in mix |
| R3-015 | 2 | OSD-249 gives ground mouse ISS-T GC 7 the tag and carcass weight of GC 6 |
| R3-016 | 2 | OSD-253: all 19 white-light rerun libraries favour the opposite spike-in mix |
| R3-017 | 2 | OSD-255: all 16 retina libraries favour spike-in Mix 1, and the record says Mix 2 |
| R3-018 | 2 | OSD-289 omits FOS from Diet in five rows whose identifiers are marked 'with FOS' in the skin studies |
| R3-019 | 2 | OSD-403 records eight animal receipt dates that fall after euthanasia |
| R3-020 | 2 | OSD-417: six animal tags have a different source name in the week 0 fecal rows |
| R3-021 | 2 | OSD-417: two ground swab rows carry the cage number recorded for the flown LAR mice |
| R3-022 | 2 | OSD-516 library 367462 is labelled M1, and its expression is closer to M2-labelled libraries |
| R3-031 | 2 | The mission fields of OSD-7 name STS-129, and its protocol text and sample table name STS-131 |
| R3-032 | 2 | OSD-193, OSD-218 and OSD-281 describe the preparation of shared libraries in different ways |
| R3-033 | 2 | One OSD-251 sample has a harvest date 539 days before the start of its growth |
| R3-034 | 2 | Six OSD-314 flight rows give SpaceX-6 for Mission and SpaceX-4 or SpaceX-11 for Mission Launch |
| R3-035 | 2 | Twelve of 36 OSD-346 rows have launch, growth and harvest entries that do not fit together |
| R3-050 | 2 | The experiment end date in OSD-1 is before the start date |
| R3-051 | 2 | A pool of flight and ground samples in OSD-105 has the factor value Space Flight |
| R3-052 | 2 | The flight rows of OSD-162 give SpaceX-3 as launch mission, and the investigation file gives SpaceX-8 |
| R3-053 | 2 | Two OSD-235 assay rows repeat another row's depth and rRNA values and disagree with the raw sequence totals |
| R3-054 | 2 | One ground mouse of OSD-249 has the launch and euthanasia dates of the baseline mice |
| R3-055 | 2 | The mission dates of OSD-249, OSD-342 and OSD-345 differ from their own texts and from other studies of the same flights |
| R3-056 | 2 | In OSD-479 the age at assay of 243 rows does not fit the time point in the sample name |
| R3-057 | 2 | OSD-667 records a different diet for ten RR-10 vivarium mice from the diet recorded in other studies |
| R3-058 | 2 | In 36 rows of OSD-780 the red light value does not fit the light colour on the same row |
| R3-059 | 2 | The vivarium controls of 13 studies are recorded in flight hardware, and the texts describe standard vivarium housing |
| R3-065 | 2 | RR-7 kidney (OSD-253) and skin (OSD-254): in 20 comparisons between groups of the same recorded strain, most genes on NASA's lists also differ in expression between the two mouse strains |
| R3-007 | 3 | OSD-164 and OSD-47 assign different habitats to similarly labelled RR-1 ground controls |
| R3-008 | 3 | Five control samples held by both OSD-56 and OSD-129 have two different 1G labels |
| R3-023 | 3 | The OSD-207 assay table names one raw file for two samples of different genotype |
| R3-026 | 3 | OSD-701 holds two result files twice under different names |
| R3-027 | 3 | OSD-714 gives the ground mice one substrain in the sample table and another in the protocol text |
| R3-028 | 3 | The launch dates in the OSD-714 protocol text differ from the mission start dates in the same record |
| R3-029 | 3 | OSD-205 names ARG1 KO in the protocol and HSFA2 KO in the description and genotype table |
| R3-030 | 3 | OSD-1003 has ERCC counts but no ERCC, spike-in or ExFold annotation in its three ISA files |
| R3-036 | 3 | The growth protocol of OSD-38 describes a ground simulation, and the study has flown samples |
| R3-037 | 3 | OSD-120 and OSD-678 give different ages at harvest for plants from the same plates |
| R3-038 | 3 | The OSD-121 protocol identifies the ground controls as pre-flight test samples, but the sample and assay tables omit the test name |
| R3-039 | 3 | OSD-251 calls the launch of 21 September 2014 SpaceX CRS-3 in the sample table and CRS-4 in the text |
| R3-040 | 3 | Four phyB samples of OSD-346 are labelled 1G, and their names and actual gravity levels give 0.76 g and 0.8 g |
| R3-041 | 3 | The mission fields of OSD-346 name one of its two flights |
| R3-042 | 3 | The growth start of OSD-427 differs by one day between the sample table and the protocol text |
| R3-043 | 3 | The exposure duration in OSD-480 does not equal the dose divided by the dose rate |
| R3-044 | 3 | OSD-480 gives a red light intensity for samples whose growth light cycle is white light only |
| R3-045 | 3 | The mission end recorded for OSD-480 is before the first run of the experiment |
| R3-046 | 3 | The protocol text of OSD-522 gives two numbers for its libraries, 12 and 20 |
| R3-060 | 3 | Six RR-10 ground mice have a euthanasia date in OSD-466 one day before the date in OSD-667 and OSD-899 |
| R3-061 | 3 | The mission fields of OSD-252 and OSD-406 cover only part of the study periods described in their records |
| R3-062 | 3 | OSD-773 sample S15 is recorded as root and has extract and file names carrying the leaf code LT |
| R3-063 | 3 | The assay table of OSD-948 names one read file for a paired-end library, and the checksum list names two |
| R3-064 | 3 | The file listing of OSD-948 has one read file for a paired-end library, and the assay table and checksum list name two |

## Seriousness 1

### R3-003. RR-7 kidney (OSD-253) and skin (OSD-254): four libraries have the expression profile of the other mouse strain

**Studies.** OSD-253, OSD-254

**Samples.** `Mmus_C57-6J_KDN_FLT_75days_Rep2_F7`, `Mmus_C3H-HeJ_KDN_FLT_75days_Rep2_F8`, `Mmus_C57-6J_SKN_VIV_25days_Rep4_V13`, `Mmus_C3H-HeJ_SKN_VIV_25days_Rep4_V14`

**Finding.** RR-7 kidney F7/F8 and skin V13/V14 show reciprocal expression-based strain discrepancies, with the corresponding other tissues agreeing with the recorded strains.

**What NASA's record says.** `Factor Value[Strain]` is `C57BL/6J` for F7 and V13 and `C3H/HeJ` for F8 and V14, in both studies.

**What the data or the other record show.** For each library we computed a score from the genes that differ most between the two strains. It is 0 for a typical C57BL/6J library and 1 for a typical C3H/HeJ library.

| Study | Sample | Recorded strain | Profile | Score | Same animal, other tissue |
|---|---|---|---|---|---|
| OSD-253 | `Mmus_C57-6J_KDN_FLT_75days_Rep2_F7` | C57BL/6J | C3H/HeJ | 0.99 | Skin 0.00, as recorded |
| OSD-253 | `Mmus_C3H-HeJ_KDN_FLT_75days_Rep2_F8` | C3H/HeJ | C57BL/6J | 0.00 | Skin 1.04, as recorded |
| OSD-254 | `Mmus_C57-6J_SKN_VIV_25days_Rep4_V13` | C57BL/6J | C3H/HeJ | 1.03 | Kidney -0.06, as recorded |
| OSD-254 | `Mmus_C3H-HeJ_SKN_VIV_25days_Rep4_V14` | C3H/HeJ | C57BL/6J | -0.05 | Kidney 1.06, as recorded |

The other 110 of 112 kidney libraries and 78 of 80 skin libraries have the profile of their recorded strain. One gene can be read directly. The raw count of H2-Ea in NASA's RSEM tables is 1,285 in kidney F7, 1 in kidney F8, 3,872 in skin V13 and 0 in skin V14. In the other kidney libraries it is 0 to 5 for C57BL/6J and 452 to 5,053 for C3H/HeJ. In the other skin libraries it is 0 to 45 and 1,440 to 7,684. NASA's group tables place each of the four in a group of five libraries by its recorded strain.

**How it was checked.** Two separate analyses of NASA's count tables gave the same result. Other choices of marker genes changed none of the strain classifications.

**What it does not show.** The discrepancies are reciprocal within each tissue. They do not establish a swap or its timing. All four ERCC profiles agree with their recorded mixes. The strain is inferred from expression and not from a genetic test. The profile is a property of the reads, and the table may be right about the animal.

**What NASA could check.** The strain of the four libraries, for example from strain-specific variants in the raw reads, and the tissue, extraction and library records of these animals. In OSD-253, F7 and F8 have the same BSP dissection date, `04-Feb-2019`.

**Related findings already sent.** R2-052 names V13 of OSD-254 for the year of its dissection date. The lesser item N34 concerns euthanasia dates of other animals of OSD-254. Entry R3-065 concerns the comparison tables of both studies.

**Status.** Stands with a caveat. Expression evidence only. A genetic check on the reads has not been done.

### R3-004. OSD-616: two names conflict with time or loading fields, and six assay rows point to filenames bearing other rat IDs

**Studies.** OSD-616

**Samples.** `629588_Rat_Lower_Left_Hindlimb_M_N_0PWB_T0`, `646277_Rat_Lower_Left_Hindlimb_M_C_40PWB_T28`, `666267_Rat_Lower_Left_Hindlimb_F_C_100PWB_T28`, `676568_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28`, `676571_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28`, `666268_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28`, `666271_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28`, `629584_Rat_Lower_Left_Hindlimb_M_C_40PWB_T0`

**Finding.** Two names conflict with time or loading fields and six assay rows point to filenames bearing other rat IDs.

**What NASA's record says.** In `s_OSD-616.txt`:

| Sample Name | Column | Value |
|---|---|---|
| `629588_Rat_Lower_Left_Hindlimb_M_N_0PWB_T0` | `Factor Value[Altered Gravity]` | `0.4G with partial weight bearing` |
| `629588_Rat_Lower_Left_Hindlimb_M_N_0PWB_T0` | `Factor Value[Time]` | `T28` |
| `646277_Rat_Lower_Left_Hindlimb_M_C_40PWB_T28` | `Factor Value[Time]` | `T0` |

In the force-plate assay table, column `Raw Data File`:

| Sample Name | Animal number in the file names |
|---|---|
| `666267_Rat_Lower_Left_Hindlimb_F_C_100PWB_T28` | 676567 |
| `676568_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28` | 666268 |
| `676571_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28` | 666271 |
| `666268_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28` | 676568 |
| `666271_Rat_Lower_Left_Hindlimb_F_C_40PWB_T28` | 676571 |
| `629584_Rat_Lower_Left_Hindlimb_M_C_40PWB_T0` | 629583 |

**What the data or the other record show.** The other 79 samples with `0PWB` in the name have `0G with hindlimb unloading`, and so does the second row of the same animal, `629588_Rat_Lower_Left_Hindlimb_M_N_0PWB_T28`. By the factor columns animal 629588 would have two T28 rows and no T0 row. In the other 237 rows, time and loading group agree with the name. The T28 rows of 676568 and 666268 name files with each other's number, and so do those of 676571 and 666271. The T0 rows of these four animals name files with their own number. The row of `666276_Rat_Lower_Left_Hindlimb_F_N_100PWB_T28` has an empty `Raw Data File`, where the 12 other rows without a file have `Not Available`.

**How it was checked.** The animal number, time and loading group in every name were compared with the columns and the file names, for all 239 rows of the sample table and all 239 rows of the assay table.

**What it does not show.** It does not show which side is right in any row. The zip files were not opened, so their contents are unknown.

**What NASA could check.** The three factor values, the six file entries and the empty entry, against the depositor's animal list.

**Related findings already sent.** F2 of the first report concerns the wording of the gravity field in this study. It does not mention these rows.

**Status.** Stands.

### R3-005. RR-10 colon (OSD-667) and cecum (OSD-899): three libraries have the profile of the other p21 line, and a fourth is ambiguous

**Studies.** OSD-667, OSD-899

**Samples.** `RR10_CLN_BSL_WT_B9`, `RR10_CLN_FLT_KO_F15`, `RR10_CEC_FLT_WT_F7`, `RR10_CEC_BSL_KO_B12`

**Finding.** RR-10 colon B9 and F15 (OSD-667) and cecum F7 (OSD-899) show robust expression profiles opposite to their recorded p21 lines, while cecum B12 has unusually low Rab44 expression for its recorded null line but inconsistent wider-marker evidence, warranting checks of genotype and tissue-to-library records for all four.

**What NASA's record says.** `Factor Value[Genotype]` is `Wild Type` for colon B9 and cecum F7, and `p21-null` for colon F15 and cecum B12.

**What the data or the other record show.** The score comes from genes chosen in the other two of three tissues, colon (OSD-667), cecum (OSD-899) and lung (OSD-900). It is 0 for a typical wild type library and 1 for a typical p21-null library. Rab44 is given in counts per million of the column total of NASA's RSEM table.

| Study | Sample | Recorded | Score | Rab44 | Rab44 in the other wild type libraries | Rab44 in the other p21-null libraries |
|---|---|---|---|---|---|---|
| OSD-667 | `RR10_CLN_BSL_WT_B9` | Wild Type | 1.01 | 70.5 | 0.1 to 2.1 | 47.0 to 124.3 |
| OSD-667 | `RR10_CLN_FLT_KO_F15` | p21-null | 0.09 | 0.8 | 0.1 to 2.1 | 47.0 to 124.3 |
| OSD-899 | `RR10_CEC_FLT_WT_F7` | Wild Type | 1.02 | 58.7 | 0.3 to 9.1 | 12.3 to 118.3 |
| OSD-899 | `RR10_CEC_BSL_KO_B12` | p21-null | 0.15 | 0.6 | 0.3 to 9.1 | 12.3 to 118.3 |

The other tissues of the same animals do not contradict the sample tables, but they do not settle the matter. The cecum of F15, the lung of B12 and the colon of F7 have the recorded profile. The cecum and lung of B9 and the lung of F7 are unclear by this score.

**How it was checked.** Two separate analyses of NASA's count tables gave the same result. They cover the 145 libraries of the three tissues. Of these, 130 have the recorded profile, 11 are unclear and 4 have the other one. Colon B9, colon F15 and cecum F7 kept the opposite profile with other numbers of marker genes and without Rab44. Cecum B12 did not. With other choices of markers it became unclear, or returned to its recorded line.

**What it does not show.** Expression does not establish the p21 allele, and the table may be right about the animal. Rab44 lies next to the deleted gene, Cdkn1a, and it was chosen from the same data, so it is supporting evidence only. The 11 unclear libraries are all recorded as wild type, and we do not report them as discrepancies. For cecum B12, ordinary variation in expression or a failed measurement is also possible. Its Rab44 value rests on three raw counts.

**What NASA could check.** The animals' genotyping records and the links from tissue to library. The raw reads could also be examined for informative evidence of the Cdkn1a allele, where coverage permits.

**Related findings already sent.** C3 of the first report concerns the age at euthanasia in OSD-667, a separate matter.

**Status.** Stands with a caveat. Expression evidence only. Cecum B12 is ambiguous and is listed as a precaution.

### R3-006. Eight of 359 OSD-694 samples have a humidity, wetness time or treatment that differs from the sample name

**Studies.** OSD-694

**Samples.** `F_B3-85-12HR-D21`, `F_B2-100-6HR-D5`, `F_B4-100-6HR-D5`, `F_B2-100-18HR-D5`, `F_B4-100-18HR-D5`, `F_B3-100-6HR-D14`, `B_B4-OD-2`, `B_B1-50-24HR-D21`

**Finding.** In OSD-694, 8 of 359 samples have a relative humidity, a time of wetness or a treatment that differs from the one in their own name.

**What NASA's record says.** In `s_OSD-694.txt`:

| Sample Name | Column | Value in the table | Value by the name |
|---|---|---|---|
| `F_B3-85-12HR-D21` | `Parameter Value[Time-of-wetness]` | `6` | 12 |
| `F_B2-100-6HR-D5` | `Factor Value[Relative Humidity]` | `85` | 100 |
| `F_B4-100-6HR-D5` | `Factor Value[Relative Humidity]` | `85` | 100 |
| `F_B2-100-18HR-D5` | `Factor Value[Relative Humidity]` | `85` | 100 |
| `F_B4-100-18HR-D5` | `Factor Value[Relative Humidity]` | `85` | 100 |
| `F_B3-100-6HR-D14` | `Factor Value[Relative Humidity]` | `85` | 100 |
| `B_B4-OD-2` | `Factor Value[Treatment]` | `Constant Relative Humidity` | Original Dust |
| `B_B1-50-24HR-D21` | `Factor Value[Relative Humidity]` | `100` | 50 |

**What the data or the other record show.** In names such as `F_B2-100-6HR-D5` the second number is the humidity and the third is the time of wetness in hours. Of 175 varying-humidity names, 168 agree after allowing for an extra hyphen in row 334. The seven discrepancies would duplicate existing conditions. For example, `F_B2-100-6HR-D5` with humidity `85` would be a second sample of the condition of `F_B2-85-6HR-D5`. The row with the extra hyphen is `B_-B2-100-24HR-D5`. The 144 names giving a constant humidity agree with the humidity column. The other 23 rows with `OD` in the name have the treatment `Original Dust`.

**How it was checked.** The values in every name were compared with the columns, for all 359 rows.

**What it does not show.** It does not show whether the name or the column is right, or that any sample was handled wrongly.

**What NASA could check.** The eight entries, against the depositor's incubation plan.

**Related findings already sent.** None.

**Status.** Stands.

### R3-047. The row of one OSD-212 flight sample also lists read files that carry the number of a vivarium sample

**Studies.** OSD-212

**Samples.** `NASA20.M24.FEC3`

**Finding.** In the assay table of OSD-212 the row of the flight sample `NASA20.M24.FEC3` lists four read files. Two carry its own number, M24. The other two carry the number M20, which is that of the vivarium sample `NASA18.M20.FEC3`.

**What NASA's record says.** In the assay table, `Raw Data File` of `NASA20.M24.FEC3` begins with `GLDS-212_Amplicon_NASA18-M20-Fec3_S136_L001_R1_001.fastq.gz` and its R2 mate, and then gives `GLDS-212_Amplicon_NASA20-M24-Fec3_S138_L001_R1_001.fastq.gz` and its R2 mate. In `s_OSD-212.txt` this sample is `RR1_FLT_M24` with `Factor Value[Spaceflight]` `Space Flight`.

**What the data or the other record show.** The row of `NASA18.M20.FEC3` lists `GLDS-212_Amplicon_NASA18-M20-FEC3_S136_L001_R1_001.fastq.gz` and its R2 mate, written with `FEC3` in capitals. That sample is `RR1_VIV_M20` with `Factor Value[Spaceflight]` `Vivarium Control`. Every other row of the 32 lists one pair of files.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** NASA's file listing contains one M20 pair spelled Fec3. It does not establish whether both spellings resolve to the same files, which sample supplied the reads or whether any result used the four files together.

**What NASA could check.** The file assignments of M20 and M24, including the two spellings of the M20 filenames and the files used in processing.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-048. Eight OSD-723 samples have another organism part than the other samples with names of the same kind

**Studies.** OSD-723

**Samples.** `41_Hyd2_Shoot_1_125_S41`, `42_Hyd2_Shoot_4_125_S42`, `43_Hyd2_Shoot_12_125_S43`, `44_Hyd2_Shoot_13_125_S44`, `5_Hyd1_Shoot_2_3125_S5`, `88_Shoot_H3_003125_16_S88`, `84_Hyd3_Root_12_ctrl_S84`, `83_Hyd3_Ctrl_B_D7_S83`

**Finding.** In OSD-723, 8 of 309 samples have a value of `Factor Value[Organism Part]` that differs from the one given to the other samples named in the same way. Six are named Shoot, one Root and one Ctrl_B.

**What NASA's record says.**

| Sample Name | `Factor Value[Organism Part]` |
|---|---|
| `41_Hyd2_Shoot_1_125_S41` | `Plant Roots` |
| `42_Hyd2_Shoot_4_125_S42` | `Plant Roots` |
| `43_Hyd2_Shoot_12_125_S43` | `Plant Roots` |
| `44_Hyd2_Shoot_13_125_S44` | `Plant Roots` |
| `5_Hyd1_Shoot_2_3125_S5` | `Plant Roots` |
| `88_Shoot_H3_003125_16_S88` | `irrigation water` |
| `84_Hyd3_Root_12_ctrl_S84` | `irrigation water` |
| `83_Hyd3_Ctrl_B_D7_S83` | `Plant Roots` |

**What the data or the other record show.** The other 90 samples with Shoot in the name have `shoot`. The other 92 with Root have `Plant Roots`, and the other 11 with Ctrl_B have irrigation water. The protocol text speaks of "48 arcillite shoots, 48 arcillite root samples, 48 hydroponic shoots, and 48 hydroponic roots". That is 96 shoot samples, and 96 names contain Shoot.

**How it was checked.** The word in the sample name and the organism-part factor were compared for all 309 rows.

**What it does not show.** It does not show whether the name or the factor value is right. The meaning of Ctrl_B is not explained in the record.

**What NASA could check.** The eight organism-part assignments against the sample names, protocol and original sample list, if available.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-049. OSD-855 records lunar regolith exposure and Earth surface provenance for the same lettuce sample

**Studies.** OSD-855

**Samples.** `Lactuca_sativa_LUNAR_seedGermination`

**Finding.** In OSD-855 the row of `Lactuca_sativa_LUNAR_seedGermination` gives the growth medium provenance `Earth surface` and the soil environment exposure `Apollo-17 lunar regolith`.

**What NASA's record says.** Both values are factor values in `s_OSD-855.txt`, `Factor Value[growth medium provenance]` and `Factor Value[soil environment exposure]`.

**What the data or the other record show.** The three other samples with `LUNAR` in the name, cabbage, Brussels sprouts and radish, have the same soil environment exposure and the provenance `lunar surface`. The 12 basalt, Iowa soil and control samples have `Earth surface`. The protocol text defines the treatment as "Apollo-17 LUNAR: Lunar materials as received".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The provenance could refer to another part of the growth medium. The record does not explain the difference from the other three samples.

**What NASA could check.** The growth medium provenance of this sample.

**Related findings already sent.** None on this study.

**Status.** Stands.

## Seriousness 2

### R3-001. OSD-203 retina sample M115 is recorded as unloaded, and its two names fit the loaded controls

**Studies.** OSD-203

**Samples.** `Mmus_C57-6J_RTN_HLLC_IR_1mon_Rep6_M115`

**Finding.** In OSD-203 one of 59 samples, M115, has names that fit the loaded-control pattern, while the factor column records it as hindlimb unloaded.

**What NASA's record says.** In `s_OSD-203.txt` the Sample Name of animal 115 is `Mmus_C57-6J_RTN_HLLC_IR_1mon_Rep6_M115`, and `Factor Value[Hindlimb Unloading]` is `Hindlimb Unloaded`. The other 30 samples with `HLLC` in the name have `Normally Loaded Control`. All 28 samples with `HLU` in the name have `Hindlimb Unloaded`.

**What the data or the other record show.** Both names fit the loaded-control pattern. The factor and group table give five mice per group, the names six loaded and four unloaded. Neither establishes M115's treatment. `Comment[Original Submitted Sample Name]` is `Retina_1month_IR_115`. The five loaded controls of this group have submitted names of the same form (`Retina_1month_IR_110` to `Retina_1month_IR_114`). The four other unloaded samples have `HLU` in theirs (`Retina_1month_HLU_IR_117` to `Retina_1month_HLU_IR_120`). NASA's group table `GLDS-203_rna_seq_SampleTable_GLbulkRNAseq.csv` follows the factor column.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which side is right. The submitted name lacks the unloading tag but does not say loaded.

**What NASA could check.** Whether animal 115 was hindlimb unloaded. If it was a loaded control, correct the factor and group table and reassess comparisons involving this group.

**Related findings already sent.** None.

**Status.** Stands with a caveat. The treatment of M115 is not known.

### R3-002. Two of 32 OSD-207 fly head libraries recorded as female have sex-gene expression that does not fit the record

**Studies.** OSD-207

**Samples.** `KCNQ370 Female Space Flown-18`, `KCNQ370 Female Space Flown-19`

**Finding.** OSD-207 records all 32 fly head samples as female. Flown-18 has a male-like expression profile. Flown-19 has elevated roX1 and roX2 with yolk-gene expression in the female range. These data cannot quantify a male RNA fraction or identify its source.

**What NASA's record says.** `Characteristics[Sex]` is `Female` in all 32 rows of `s_OSD-207.txt`, and the names of both samples contain the word `Female`.

**What the data or the other record show.** Male fruit flies strongly express roX1 and roX2, and females the yolk protein genes Yp1, Yp2 and Yp3. The values are counts per million of the column total of NASA's RSEM table. The STAR table gives the same picture.

| Library | roX1 | roX2 | Yp1, Yp2 and Yp3 summed |
|---|---|---|---|
| `KCNQ370 Female Space Flown-18` | 2,427.6 | 42.7 | 74 |
| `KCNQ370 Female Space Flown-19` | 495.4 | 17.5 | 52,066 |
| Other 30 libraries, lowest to highest | 0.9 to 13.0 | 0.0 to 0.3 | 12,201 to 78,365 |

NASA's group table places both libraries in the group of flown KCNQ370 samples, which has four samples.

**How it was checked.** Two separate analyses of NASA's count tables gave the same result.

**What it does not show.** Sex is inferred from expression. The profile is a property of the reads, and the table may be right about the tube. The two roX genes give different relative levels in Flown-19, so no male share can be stated. Sex is not one of NASA's grouping factors.

**What NASA could check.** The collection records for Flown-18 and Flown-19. The protocol text says that the vials "were each loaded with 8 female and 5 male adult virgin flies". If male heads cannot be excluded, a note on the two samples would help users.

**Related findings already sent.** None. Entry R3-023 concerns another sample of this study.

**Status.** Stands with a caveat. Expression evidence only.

### R3-009. Seven SpaceX-9 studies give 26 September 2016 for Mission End, and an eighth gives 29 August

**Studies.** OSD-138, OSD-145, OSD-288, OSD-289, OSD-437, OSD-500, OSD-532, OSD-714

**Samples.** none, the field describes the whole study

**Finding.** Seven SpaceX-9 records give 26 September 2016 for Mission End. OSD-145 gives 29 August. Check the date and its definition across all eight records.

**What NASA's record says.** `Comment[Mission End]` in the investigation files is `9/26/16` in OSD-138 and OSD-288, and `09/26/2016` in OSD-289, OSD-437, OSD-500, OSD-532 and OSD-714. In OSD-289 and OSD-714 it is the first of several mission dates. In OSD-145 it is `29-Aug-16`. `Comment[Mission Start]` also differs. It is `18-Jun-2016` in OSD-145 and 18 July 2016 in the seven others.

**What the data or the other record show.** Other dates in the same studies are listed here as separate observations of seriousness 3. Completion, experiment end, splashdown, return and mission end may refer to different events.

| Study | Date and its label |
|---|---|
| OSD-288, OSD-532 | Protocol text: the capsule splashed down "on 26 August 2016 (GMT)" |
| OSD-289 | `Comment[Completion Date]` `26-Aug-2016` in the six flight rows of the MHU-1 mission |
| OSD-714 | `Comment[Experiment End Date]` `26-Aug-2016` in the six flight rows of the MHU-1 mission |
| OSD-138, OSD-145, OSD-500 | Protocol text: "Before return on SpaceX-9 (8/29/16)" |
| OSD-145 | Protocol text: "SpaceX-9 which launched 7/18/16" |

**How it was checked.** The two mission fields and the text of all eight studies were read in NASA's files.

**What it does not show.** It does not show what the field is meant to record, or which date is right. No flight log was consulted.

**What NASA could check.** The mission end and its definition in all eight records, and the mission start of OSD-145.

**Related findings already sent.** The lesser item N03 discusses the flight interval of OSD-289. The mission-end discrepancy is new. R2-027 and R2-095 concern other fields of OSD-532 and OSD-714.

**Status.** Stands.

### R3-010. OSD-162: six RR-3 eye libraries favour the opposite spike-in mix

**Studies.** OSD-162

**Samples.** `Mmus_BAL-TAL_EYE_BSL_Rep1_B2`, `Mmus_BAL-TAL_EYE_BSL_Rep2_B3`, `Mmus_BAL-TAL_EYE_BSL_Rep4_B5`, `Mmus_BAL-TAL_EYE_BSL_Rep5_B7`, `Mmus_BAL-TAL_EYE_GC_Rep3_G4`, `Mmus_BAL-TAL_EYE_GC_Rep4_G5`

**Finding.** Four basal and two ground libraries favour the opposite mix, in equal numbers in each direction within each group. The profiles do not establish an exchange or identify any exchange partners.

**What NASA's record says.** `Parameter Value[Spike-in Mix Number]` in the assay table is `Mix 1` for three of the six libraries and `Mix 2` for the other three, as listed below. The protocol text says "either Mix 1 or Mix 2" and gives no assignment.

**What the data or the other record show.**

| Sample | Recorded | Profile favours | A/D value |
|---|---|---|---|
| `Mmus_BAL-TAL_EYE_BSL_Rep1_B2` | Mix 2 | Mix 1 | 0.83 |
| `Mmus_BAL-TAL_EYE_BSL_Rep2_B3` | Mix 1 | Mix 2 | -2.18 |
| `Mmus_BAL-TAL_EYE_BSL_Rep4_B5` | Mix 2 | Mix 1 | 0.80 |
| `Mmus_BAL-TAL_EYE_BSL_Rep5_B7` | Mix 1 | Mix 2 | -2.22 |
| `Mmus_BAL-TAL_EYE_GC_Rep3_G4` | Mix 1 | Mix 2 | -2.16 |
| `Mmus_BAL-TAL_EYE_GC_Rep4_G5` | Mix 2 | Mix 1 | 0.82 |

The other nine libraries of the study agree with their records. Their A/D value is 0.73 to 0.81 where Mix 1 is recorded and -2.20 to -2.07 where Mix 2 is recorded.

**How it was checked.** Three separate analyses of NASA's count tables gave the same result. A fit of the counts to the concentrations of each mix also favours the unrecorded mix for every library listed.

**What it does not show.** The profile is a property of the reads, and the table may be right about the tube. It does not show whether the discrepancy lies in the mix entries, the vials or the library names.

**What NASA could check.** The mix entries and the tube order of these six libraries.

**Related findings already sent.** C4 of the first report and R2-083 concern other fields of OSD-162.

**Status.** Stands.

### R3-011. OSD-168: all eight spiked RR-3 flight and ground liver libraries favour the opposite spike-in mix

**Studies.** OSD-168

**Samples.** `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep1_G1`, `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep2_G2`, `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep3_G3`, `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep4_G5`, `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep1_F1`, `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep2_F2`, `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep3_F3`, `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep4_F4`

**Finding.** All eight spiked RR-3 flight and ground libraries in OSD-168 favour the mix opposite to the one recorded, while the four RR-3 basal and twenty spiked RR-1 libraries agree.

**What NASA's record says.** The table below gives the values of `Parameter Value[Spike-in Mix Number]` in the assay table. The study text says that Mix 1 or Mix 2 "were added to half of the samples from each group, respectively". It does not say which half.

**What the data or the other record show.**

| Sample | Recorded | Profile favours | A/D value |
|---|---|---|---|
| `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep1_G1` | Mix 1 | Mix 2 | -2.25 |
| `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep2_G2` | Mix 2 | Mix 1 | 0.73 |
| `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep3_G3` | Mix 1 | Mix 2 | -2.24 |
| `Mmus_BAL-TAL_LVR_RR3_GC_wERCC_Rep4_G5` | Mix 2 | Mix 1 | 0.74 |
| `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep1_F1` | Mix 2 | Mix 1 | 0.78 |
| `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep2_F2` | Mix 1 | Mix 2 | -2.22 |
| `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep3_F3` | Mix 2 | Mix 1 | 0.73 |
| `Mmus_BAL-TAL_LVR_RR3_FLT_wERCC_Rep4_F4` | Mix 1 | Mix 2 | -2.22 |

In the 24 libraries that agree, the A/D value is 0.64 to 0.81 where Mix 1 is recorded and -2.33 to -2.13 where Mix 2 is recorded.

**How it was checked.** Three separate analyses of NASA's count tables gave the same result. A fit of the counts to the concentrations of each mix also favours the unrecorded mix for every library listed.

**What it does not show.** The spike-in profile is a property of the reads, and the table may be right about the tube. It does not show whether the mix entries or the library names are wrong. An exchange of names within these groups would give the same picture.

**What NASA could check.** The preparation log for these eight libraries: which mix went into which tube, and the order of the tubes.

**Related findings already sent.** None.

**Status.** Stands.

### R3-012. Twenty-six libraries with a recorded spike-in mix have under 1% of the spike-in counts of their study's other libraries

**Studies.** OSD-194, OSD-254, OSD-272, OSD-464, OSD-511, OSD-758, OSD-759, OSD-235, OSD-273, OSD-577

**Samples.** 26 libraries, listed below

**Finding.** Twenty-six libraries with a recorded spike-in mix have under 1% of the spike-in counts of their study's other libraries. Seventeen listed libraries with recorded ERCC additions have only 1 to 1,423 ERCC counts, far below their study neighbours, and OSD-272 M65 and M52 have two each. Seven further libraries have 2 to 15 counts.

**What NASA's record says.** `Parameter Value[Spike-in Mix Number]` in the assay table names a mix for each of the 26 libraries.

**What the data or the other record show.** Each count is the sum over the 92 ERCC rows of NASA's RSEM count table.

| Study | Samples (ERCC counts) | Lowest count among the study's other libraries |
|---|---|---|
| OSD-194 | `Mmus_BAL-TAL_LRTN_FLT_Rep4_F9` (1,423) | 549,278 |
| OSD-254 | `Mmus_C57-6J_SKN_BSL_0days_Rep7_B13` (6) | 121,285 |
| OSD-272 | `Mmus_C57-6J_SPL_PCar_LN2_CTRLSet_Rep3_M65` (2), `Mmus_C57-6J_SPL_WCar_CryoC_FirstSet_Rep2_M52` (2) | 427,901 |
| OSD-464 | `RR23_LNG_GC_G5` (10) | 62,724 |
| OSD-511 | `RRRM1_MG_FLT_LAR_OLD_FL11` (1), `RRRM1_MG_VIV_LAR_OLD_VL3` (1), `RRRM1_MG_VIV_LAR_YNG_VL1` (15), `RRRM1_MG_VIV_LAR_YNG_VL2` (11), `RRRM1_MG_VIV_LAR_YNG_VL13` (1) | 391,553 |
| OSD-758 | `MHU-8_RTN_FLT_FLT02` (33), `MHU-8_RTN_FLT_FLT17` (131) | 608,114 |
| OSD-759 | `MHU-8_ON_FLT_FLT02` (1,343), `MHU-8_ON_FLT_FLT04` (6), `MHU-8_ON_FLT_FLT11` (6), `MHU-8_ON_FLT_FLT12` (172), `MHU-8_ON_FLT_FLT21` (175), `MHU-8_ON_FLT_FLT23` (42), `MHU-8_ON_HGC_HGC05` (330) | 183,779 |

NASA's plots show weak ERCC signals for these 19 libraries. The OSD-272 report marks M65 "skip: flat ERCC" for the regression. The totals come from the count tables.

Seven further libraries:

| Study | Samples (ERCC counts) | Lowest count among the study's other libraries |
|---|---|---|
| OSD-235 | `Mmus_C57-6J_LVR_CO2_C_DI_ext1_Rep2_M32` (8), `Mmus_C57-6J_LVR_Euth_C_DI_RLT-0d_ext1_Rep2_M8` (14), `Mmus_C57-6J_LVR_Euth_C_LN2_ext1_Rep2_M14` (9), `Mmus_C57-6J_LVR_Euth_C_RNAlat_ext1_Rep2_M20` (9), `Mmus_C57-6J_LVR_Ket-Xyl_C_DI_ext1_Rep2_M26` (2) | 714,049 |
| OSD-273 | `Mmus_C57-6J_LVR_PCar_CryoC_SecondSet_Rep2_M69` (3) | 546,982 |
| OSD-577 | `ABPG_27_HUVECcells` (15) | 935,924 |

We have not compared these seven with NASA's ERCC analysis reports.

**How it was checked.** The ERCC rows were summed for every library of these studies in separate analyses of NASA's count tables, with the same totals.

**What it does not show.** It does not show that the spike-in was left out. A failed or very weak addition would look the same. The mark on M65 concerns that regression only. This is a list of cases and not a complete count for the repository.

**What NASA could check.** Whether these libraries received the spike-in. If they did not, or if it is not known, a note in the assay table would help anyone who normalizes by ERCC counts.

**Related findings already sent.** R2-056 names `RRRM1_MG_FLT_LAR_OLD_FL11` of OSD-511 for a dissection date. That is a separate matter.

**Status.** Stands with a caveat. The list is not complete.

### R3-013. The liver and skin tables of MHU-2 differ on which of mice F6 and F11 is labelled 'with FOS'

**Studies.** OSD-238, OSD-239, OSD-686

**Samples.** MHU2_F6 (GSM7708685 in OSD-686), MHU2_F11 (GSM7708686 in OSD-686)

**Finding.** The liver and skin tables differ on which of F6 and F11 is labelled 'with FOS'.

**What NASA's record says.** FOS stands for fructooligosaccharides, a supplement given to half of the mice of the MHU-2 mission.

| Animal | OSD-686, `Parameter Value[Diet]` | OSD-238 and OSD-239, `Factor Value[Diet]` |
|---|---|---|
| `MHU2_F6` | `Charles River Formula 1 (CRF-1) with FOS` | `JAXA Chow` |
| `MHU2_F11` | `Charles River Formula 1 (CRF-1)` | `JAXA Chow with FOS` |

**What the data or the other record show.** The names of the two samples in OSD-238 and OSD-239 agree with the diet given there (for example `Mmus_C57-6J_DSKN_FLT_1G_JC_Rep2_F6` and `Mmus_C57-6J_DSKN_FLT_1G_JCwFOS_Rep3_F11`). The other seven animals of OSD-686 agree with the skin studies on FOS or no FOS. The two names for the basic chow differ between the studies. We compared only the FOS part.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which table is right, or what the two mice ate.

**What NASA could check.** The diet of F6 and F11, from the depositor's animal list.

**Related findings already sent.** Entry R3-018 concerns the diet column of the thymus study of the same mission.

**Status.** Stands.

### R3-014. Ten single libraries in seven studies favour the other spike-in mix

**Studies.** OSD-240, OSD-241, OSD-272, OSD-379, OSD-576, OSD-580, OSD-771

**Samples.** OSD-240: Mmus_BAL-TAL_DSKN_FLT_Rep8_F8, OSD-241: Mmus_BAL-TAL_FSKN_FLT_Rep1_F1, OSD-272: Mmus_C57-6J_SPL_WCar_CryoC_SecondSet_Rep4_M62, OSD-379: RR8_LVR_BSL_ISS-T_YNG_BI15, OSD-379: RR8_LVR_FLT_ISS-T_OLD_FI15, OSD-379: RR8_LVR_VIV_LAR_OLD_VL12, OSD-576: RR23_R-TA_VIV_V1, OSD-580: RRRM2_HRT_VIV_ISS-T_OLD_VO12, OSD-771: RRRM2_R-KDN_FLT_LAR_YNG_FY14, OSD-771: RRRM2_R-KDN_VIV_LAR_YNG_VY10

**Finding.** OSD-240 F8, OSD-241 F1, OSD-576 V1, OSD-379 BI15, FI15 and VL12, and OSD-580 VO12 favour Mix 2 over recorded Mix 1, while OSD-771 FY14 and VY10 and OSD-272 M62 show the reverse.

**What NASA's record says.** The table gives the value of `Parameter Value[Spike-in Mix Number]` for each library. For OSD-379 the protocol text also states the plan: "Mix1 was used for ISS-T FLT, ISS-T BSL, LAR VIV, and LAR GC." The three OSD-379 libraries differ from that plan as well as from the assay table.

**What the data or the other record show.** The last two columns give the range of the A/D value over the study's other libraries whose calibrated call agrees with the recorded mix.

| Study | Sample | Recorded | Profile favours | A/D value | Others called Mix 1 | Others called Mix 2 |
|---|---|---|---|---|---|---|
| OSD-240 | `Mmus_BAL-TAL_DSKN_FLT_Rep8_F8` | Mix 1 | Mix 2 | -2.33 | 0.65 to 0.70 | -2.36 to -2.29 |
| OSD-241 | `Mmus_BAL-TAL_FSKN_FLT_Rep1_F1` | Mix 1 | Mix 2 | -2.34 | 0.64 to 0.71 | -2.37 to -2.15 |
| OSD-272 | `Mmus_C57-6J_SPL_WCar_CryoC_SecondSet_Rep4_M62` | Mix 2 | Mix 1 | 0.82 | 0.64 to 1.53 | -2.31 to -1.69 |
| OSD-379 | `RR8_LVR_BSL_ISS-T_YNG_BI15` | Mix 1 | Mix 2 | -1.78 | 1.11 to 2.37 | -1.93 to -0.20 |
| OSD-379 | `RR8_LVR_FLT_ISS-T_OLD_FI15` | Mix 1 | Mix 2 | -0.95 | 1.11 to 2.37 | -1.93 to -0.20 |
| OSD-379 | `RR8_LVR_VIV_LAR_OLD_VL12` | Mix 1 | Mix 2 | -1.27 | 1.11 to 2.37 | -1.93 to -0.20 |
| OSD-576 | `RR23_R-TA_VIV_V1` | Mix 1 | Mix 2 | -2.35 | 0.69 to 0.73 | -2.36 to -2.32 |
| OSD-580 | `RRRM2_HRT_VIV_ISS-T_OLD_VO12` | Mix 1 | Mix 2 | -2.26 | 0.68 to 1.28 | -2.39 to -1.82 |
| OSD-771 | `RRRM2_R-KDN_FLT_LAR_YNG_FY14` | Mix 2 | Mix 1 | 0.78 | 0.67 to 0.94 | -2.37 to -2.04 |
| OSD-771 | `RRRM2_R-KDN_VIV_LAR_YNG_VY10` | Mix 2 | Mix 1 | 0.65 | 0.67 to 0.94 | -2.37 to -2.04 |

**How it was checked.** Three separate analyses of NASA's count tables gave the same result. A fit of the counts to the concentrations of each mix also favours the unrecorded mix for every library listed.

**What it does not show.** The profile is a property of the reads, and the table may be right about the tube. It does not show whether the discrepancy lies in the entry, the vial or the library. No reciprocal discrepancy was detected among classifiable libraries.

**What NASA could check.** The mix entry and the preparation record of each of the ten.

**Related findings already sent.** Five earlier findings name some of these samples for other reasons. In the first report these are A5 (`RR23_R-TA_VIV_V1`), A6 (`RRRM2_R-KDN_FLT_LAR_YNG_FY14`, one of the 16 samples with a wrong age) and B6 (`Mmus_BAL-TAL_DSKN_FLT_Rep8_F8`). In the second report these are R2-032 (M62 of OSD-272) and R2-087 (the animal tag of F8-LAR, the mouse of the same OSD-240 sample).

**Status.** Stands.

### R3-015. OSD-249 gives ground mouse ISS-T GC 7 the tag and carcass weight of GC 6

**Studies.** OSD-249

**Samples.** `Mmus_C57-6T_FCS_GC_ISS-T_Rep6_G7`

**Finding.** In OSD-249 the row of ground mouse ISS-T GC 7 carries the tag `3E6E` and the carcass weight `28`, the values of ISS-T GC 6. All five sister tables give GC 7 tag 2A77 and weight 22.3, and GC 6 tag 3E6E and weight 28.

**What NASA's record says.** In `s_OSD-249.txt` the rows of `ISS-T GC 6` and `ISS-T GC 7` have the same `Comment[ALSDA Source Name]`, `3E6E`, and the same `Parameter Value[Carcass Weight]`, `28`. The two rows are equal in every column except the source name, the sample name and `Comment[LSDA Sample Name]`.

**What the data or the other record show.** The five sister tables of the RR-6 mission are those of OSD-243, 244, 245, 247 and 248. The tag is in `Comment[ALSDA Source Name]` in OSD-244, 245 and 248 and in `Comment[LSDA Source Name]` in OSD-243 and 247.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which animal the fecal sample came from. The sample may be from GC 7 with the wrong tag and weight, or from GC 6 with the wrong name.

**What NASA could check.** The tag and weight of ISS-T GC 7 in OSD-249, and the label of the fecal sample.

**Related findings already sent.** R2-051 reports the reverse in OSD-246, where GC 6 has the weight of GC 7.

**Status.** Stands.

### R3-016. OSD-253: all 19 white-light rerun libraries favour the opposite spike-in mix

**Studies.** OSD-253

**Samples.** 19 white-light rerun libraries, listed below

**Finding.** All 19 OSD-253 white-light rerun libraries favour the mix opposite to the one recorded, in both directions, while all 16 blue-light libraries agree with their records.

**What NASA's record says.** The libraries are the kidney samples of the RR-7 Ground Control Rerun. Of the 19 with `White` in the sample name, 12 are recorded as `Mix 1` and 7 as `Mix 2`. The protocol text says that Mix 1 or Mix 2 "were added on the day of library prep". It does not say which group received which. In the assay table the white and blue libraries with the same replicate number have the same mix.

**What the data or the other record show.**

| Rerun libraries | Recorded | Libraries | A/D value, lowest to highest | Profile favours |
|---|---|---|---|---|
| White light: GR03, GR04, GR07, GR08, GR19, GR20, GR23, GR24, GR35, GR36, GR39, GR40 | Mix 1 | 12 | -2.10 to -1.69 | Mix 2 |
| White light: GR12, GR15, GR16, GR27, GR28, GR31, GR32 | Mix 2 | 7 | 0.99 to 1.36 | Mix 1 |
| Blue light | Mix 1 | 11 | 0.87 to 1.33 | Mix 1 |
| Blue light | Mix 2 | 5 | -2.05 to -1.60 | Mix 2 |

The full sample names have the form `RR7_KDN_GCrerun_25days_White_Rep1_GR03`.

**How it was checked.** Three separate analyses of NASA's count tables gave the same result. A fit of the counts to the concentrations of each mix also favours the unrecorded mix for all 19 white-light libraries. All 19 white-light libraries have the expression profile of their recorded mouse strain.

**What it does not show.** The spike-in profile is a property of the reads, and the table may be right about the tube. An exchange of names among these 19 alone cannot explain the result, because 12 are recorded as Mix 1 and only 7 favour it. The check does not show whether the fault lies in the mix entries, in the vials used or elsewhere.

**What NASA could check.** Whether the two light groups were planned to receive opposite mixes, and whether the assay table was filled in by replicate number.

**Related findings already sent.** Entries R3-003 and R3-024 concern other libraries of this study.

**Status.** Stands.

### R3-017. OSD-255: all 16 retina libraries favour spike-in Mix 1, and the record says Mix 2

**Studies.** OSD-255

**Samples.** GSM3932693 to GSM3932708

**Finding.** All 16 OSD-255 libraries have ERCC profiles strongly favouring Mix 1 despite Mix 2 in the assay table and protocol, with residual uncertainty about protocol-specific recovery.

**What NASA's record says.** The assay table records `Mix 2` for all 16 libraries (`GSM3932693` to `GSM3932708`). The protocol text says "Mix 2 were added immediately after RNA extractions" and "ERCC ExFold RNA Spike-In Mix 2". NASA's ERCC analysis report did not compare the mixes for this study "as the dataset only includes "Mix 2"".

**What the data or the other record show.**

1. The A/D value is 2.53 to 2.94. The nominal value is +1 for Mix 1 and -2 for Mix 2.
2. A fit of the counts to the concentrations gives a correlation of 0.88 to 0.92 with Mix 2 and 0.93 to 0.96 with Mix 1. Mix 1 fits better in each of the 16.
3. OSD-202 and OSD-203 used a kit of the same family and are recorded as `Mix 1`. Their A/D value is 2.68 to 3.50 and 2.66 to 3.17 in the libraries with at least 30,000 spike-in counts (28 of 40 and 43 of 59).

**How it was checked.** Three separate analyses of NASA's count tables gave the same result. A fit of the counts to the concentrations of each mix also favours the unrecorded mix for every library listed.

**What it does not show.** The profile is a property of the reads, and the table may be right about the tube. OSD-255 used the 1 to 16 version and OSD-202 and OSD-203 the 1 to 96 version of the Ovation Mouse RNA-Seq System. We found no within-study two-mix calibration for this kit family. The calibrated calls used other kit families.

**What NASA could check.** The preparation log and the catalogue or lot number of the vial used for OSD-255.

**Related findings already sent.** R2-053 concerns the GEO accessions used as sample names in this study. We use them here as the recorded labels of the columns. The quality observation T18 concerns transcripts of neighbouring tissue in three of these libraries.

**Status.** Stands with a caveat. We found no study using this kit family that provided a two-mix calibration.

### R3-018. OSD-289 omits FOS from Diet in five rows whose identifiers are marked 'with FOS' in the skin studies

**Studies.** OSD-289

**Samples.** `MHU2_F1`, `MHU2_F4`, MHU2_F10 (two rows), `MHU2_G1`, MHU2_G2 and MHU2_G3 (habitat only)

**Finding.** Five rows carry identifiers marked 'with FOS' in the skin studies. OSD-289 omits FOS from Diet and lists it under Habitat for F4.

**What NASA's record says.** `Parameter Value[Diet]` in `s_OSD-289.txt` is `Charles River Formula 1 (CRF-1)` in all 18 rows. In the row of `MHU2_F4`, `Parameter Value[Habitat]` is `Charles River Formula 1 (CRF-1) with FOS`, which is a diet and not a habitat. The other 17 rows have `Habitat Cage Unit (HCU)`.

**What the data or the other record show.** OSD-238 and OSD-239, two skin studies of the same mission, give `JAXA Chow with FOS` to `MHU2_F1`, `MHU2_F4`, `MHU2_F10` and `MHU2_G1`. `MHU2_F10` is on two rows of OSD-289. The two skin studies also give the habitat of `MHU2_G1`, `MHU2_G2` and `MHU2_G3` as `Vivarium Cage`, where OSD-289 has `Habitat Cage Unit (HCU)`.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** A missing note on FOS does not show that the mice went without it, and the files do not show what they ate. The identity of the two F10 rows is open (R2-010).

**What NASA could check.** The diet and habitat entries of the nine MHU-2 rows, against the depositor's animal list.

**Related findings already sent.** R2-010 concerns the tag F10 and the gravity labels of these rows. The lesser item N07 concerns the control type of G1 to G3. The habitat comparison is new. Entry R3-013 concerns the diet of F6 and F11.

**Status.** Stands with a caveat. The two F10 rows cannot be tied to one animal with certainty.

### R3-019. OSD-403 records eight animal receipt dates that fall after euthanasia

**Studies.** OSD-403

**Samples.** `RRRM2_Humerus_BM_FLT_LAR_OLD_FO1`, `RRRM2_Humerus_BM_FLT_LAR_OLD_FO4`, `RRRM2_Humerus_BM_FLT_LAR_OLD_FO16`, `RRRM2_Humerus_BM_FLT_LAR_OLD_FO19`, `RRRM2_Humerus_BM_FLT_LAR_YNG_FY6`, `RRRM2_Humerus_BM_FLT_LAR_YNG_FY9`, `RRRM2_Humerus_BM_FLT_LAR_YNG_FY11`, `RRRM2_Humerus_BM_FLT_LAR_YNG_FY14`

**Finding.** Eight recorded animal receipt dates fall after euthanasia. In OSD-403 the eight flown mice have the receipt date `29-Dec-2019` and the euthanasia date `19-Sep-2019`. OSD-402 gives `29-Aug-2019` for the same eight tags.

**What NASA's record says.** In `s_OSD-403.txt`, `Comment[LAR Animal Receipt Data at Scripps]` is `29-Dec-2019` in the 8 flight rows of 16. `Comment[Euthanasia Date]` is `19-Sep-2019` in the same rows.

**What the data or the other record show.** `s_OSD-402.txt` lists the same eight animals, with the same source names and the same RFID tags, and gives `29-Aug-2019`. OSD-404 and OSD-405 also give `29-Aug-2019` for all their flown animals, six of which are in OSD-403. The mission end recorded in OSD-403 is `08/27/2019`. The time between arrival and death computed from OSD-403 is negative.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show that any sample or measurement is wrong. The eight ground rows (`02-Sep-2019`) agree with the sister studies.

**What NASA could check.** Whether the eight values should read `29-Aug-2019`.

**Related findings already sent.** None on this field.

**Status.** Stands.

### R3-020. OSD-417: six animal tags have a different source name in the week 0 fecal rows

**Studies.** OSD-417

**Samples.** `340E_Pre-flight_Week 0_Fresh Fecal Pellet`, `0B2B_Pre-flight_Week 0_Fresh Fecal Pellet`, `471D_Pre-flight_Week 0_Fresh Fecal Pellet`, `406C_Pre-flight_Week 0_Fresh Fecal Pellet`, `591C_Pre-flight_Week 0_Fresh Fecal Pellet`, `0B59_Pre-flight_Week 0_Fresh Fecal Pellet`

**Finding.** Six tags map to different source names in week 0 fecal rows and the other six rows per tag. Joining by source name would combine different tags.

**What NASA's record says.** The animal tag is the first part of the sample name and is repeated in `Comment[RFID(last 4 digit)]` of `s_OSD-417.txt`.

| Tag | Source Name, week 0 fecal pellet | Source Name, the six other rows |
|---|---|---|
| `340E` | `GC1-LAR` | `GC5-LAR` |
| `0B2B` | `GC3-LAR` | `GC9-LAR` |
| `471D` | `GC4-LAR` | `GC8-LAR` |
| `406C` | `GC5-LAR` | `GC4-LAR` |
| `591C` | `GC8-LAR` | `GC10-LAR` |
| `0B59` | `GC9-LAR` | `GC1-LAR` |

**What the data or the other record show.** The other rows are the week 0 oral swab and all later samples. In the week 0 fecal rows the name GC3-LAR stands with two tags and the name GC10-LAR with none. The four other tags of the live-return ground mice keep one name throughout.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which name is right for a given tag, or that any tube was exchanged.

**What NASA could check.** The list of tags and animal names for the ten week 0 fecal rows.

**Related findings already sent.** R2-049 already reports that OSD-417 gives the tag 591C to both GC8-LAR and GC10-LAR, and it also discusses the tag 0646. New here are the five other tags and the pattern, which is confined to the week 0 fecal rows. R2-087 mentions the tags 6E50, 0302 and 0023 of OSD-417. Entry R3-021 concerns the cage number in the same table.

**Status.** Stands.

### R3-021. OSD-417: two ground swab rows carry the cage number recorded for the flown LAR mice

**Studies.** OSD-417

**Samples.** `0B59_Termination_Week 9_Oral Swab`, `0646_Termination_Week 9_Oral Swab`

**Finding.** Two ground swab rows carry cage ID 216. The other 68 rows of the same ten ground mice, GC1-LAR to GC10-LAR, carry 215.

**What NASA's record says.** `Parameter Value[Mouse Cage ID]` in `s_OSD-417.txt` is `216` for `0B59_Termination_Week 9_Oral Swab` (GC1-LAR) and `0646_Termination_Week 9_Oral Swab` (GC2-LAR). `Factor Value[Spaceflight]` is `Ground Control` in both rows.

**What the data or the other record show.** Cage number `216` is otherwise on the 70 rows of the flown mice F1-LAR to F10-LAR. The two ground mice have `215` in their six other rows each. The second cohort has its own numbers. Its 30 ground rows (names ending in ISST) carry `214` and its 30 flight rows carry `217`.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show where the mice were housed, or that the samples are wrong.

**What NASA could check.** Whether the two rows should read `215`.

**Related findings already sent.** R2-049 discusses the tag 0646 of one of these mice. The cage number is new.

**Status.** Stands.

### R3-022. OSD-516 library 367462 is labelled M1, and its expression is closer to M2-labelled libraries

**Studies.** OSD-516

**Samples.** `367462`

**Finding.** 367462 is labelled M1 and its expression is closer to M2-labelled libraries. Donor identity remains unconfirmed.

**What NASA's record says.** `Characteristics[Study Subject]` in `s_OSD-516.txt` is `M1` for sample `367462`. The table has 27 libraries with this label and 12 with the label `M2`.

**What the data or the other record show.** Two analyses chose marker genes that separate the M1 and M2 libraries. In one, 367462 lies on the M2 side for 32 of 32 genes. In the other, it lies on the M2 side for 40 of 40 genes in NASA's STAR count table and 48 of 48 in the RSEM table. Each of the 26 other M1 libraries lies on the M1 side for at least 91% of its genes. The ten libraries most similar to 367462 all have the label M2.

**How it was checked.** Two separate analyses with different marker genes, on NASA's count tables.

**What it does not show.** The label is compared with expression, which is a property of the reads. The table may be right about the tube. The data do not show whether the entry is wrong or whether samples were exchanged. NASA's group table does not use the donor label.

**What NASA could check.** The label of sample 367462 in the depositor's sample list.

**Related findings already sent.** C15 of the first report concerns two other libraries of this study, 367477 and 367478. An addition to C15 is given below.

**Status.** Stands with a caveat. Expression evidence only. Donor identity remains unconfirmed.

### R3-031. The mission fields of OSD-7 name STS-129, and its protocol text and sample table name STS-131

**Studies.** OSD-7

**Samples.** the 18 flight rows

**Finding.** The mission fields of OSD-7 give STS-129, 16 to 27 November 2009. The protocol text gives a launch on STS-131 in April 2010 and a return on STS-132, and the 18 flight rows of the sample table name STS-131.

**What NASA's record says.** In the investigation file, `Comment[Mission Name]` is `STS-129`, `Comment[Mission Start]` is `11/16/09` and `Comment[Mission End]` is `11/27/09`.

**What the data or the other record show.** The protocol text of the same file says "Shuttle launch STS-131, Orbiter Discovery, April, 2010" and speaks of "the return flight of STS-132". In `s_OSD-7.txt`, `Parameter Value[growth environment]` is `Space Shuttle Discovery STS-131/ISS` in all 18 flight rows.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which mission carried the plants. No flight record was consulted.

**What NASA could check.** The mission name, link and dates of OSD-7, against the flight record or with the depositor.

**Related findings already sent.** None on this point.

**Status.** Stands.

### R3-032. OSD-193, OSD-218 and OSD-281 describe the preparation of shared libraries in different ways

**Studies.** OSD-193, OSD-218, OSD-281

**Samples.** 16 Col-0 libraries in OSD-193 and OSD-218, 16 WS libraries in OSD-218 and OSD-281

**Finding.** For 16 libraries held by OSD-193 and OSD-218, the assay table of one gives ribo-depletion and that of the other gives polyA enrichment. For 16 libraries held by OSD-218 and OSD-281, the protocol texts give different amounts of RNA and cDNA and different numbers of PCR cycles.

**What NASA's record says.** The libraries were matched by `Parameter Value[Read Depth]` in the assay tables. The value is the same to the last read in each pair, and genotype, age, flight group and replicate number agree as well. There are 16 Col-0 matches between OSD-193 and OSD-218 and 16 WS matches between OSD-218 and OSD-281. No read depth occurs in all three tables.

**What the data or the other record show.**

| | OSD-193 | OSD-218 |
|---|---|---|
| Library selection, 16 Col-0 libraries, assay table | `ribo-depletion` | `polyA enrichment` |

| Protocol text | OSD-218 | OSD-281 |
|---|---|---|
| RNA input | "Ten ng of total RNA" | "Five ng of total RNA" |
| cDNA amplification | "for 8 PCR cycles" | "for 9 PCR cycles" |
| cDNA for the sequencing library | "150 pg of cDNA" | "120 pg of cDNA" |
| Sequencing | "2x76 cycles" | "2x75 cycles" |

`Parameter Value[Read Length]` is `76` in both assay tables.

**How it was checked.** The read depths and sample descriptions were compared for each pair. The library selection was checked in both assay tables.

**What it does not show.** It does not show how the libraries were made. The match rests on NASA's tables. The read files were not compared here.

**What NASA could check.** The library selection of the shared libraries and the preparation text of OSD-218 and OSD-281, with the depositor.

**Related findings already sent.** D3 of the first report says that these studies hold identical samples with no cross-reference. The difference in the preparation fields is new. D2 concerns OSD-218 and OSD-219. R2-062 concerns the growth environment of OSD-193, and the lesser item TP06 the publications of OSD-281 and OSD-218.

**Status.** Stands.

### R3-033. One OSD-251 sample has a harvest date 539 days before the start of its growth

**Studies.** OSD-251

**Samples.** `Atha_Ler-0_sl_FLT_0.36G_Rep3`

**Finding.** In OSD-251 the row of `Atha_Ler-0_sl_FLT_0.36G_Rep3` gives the growth start 11/08/14 and the sample harvest 05/18/13.

**What NASA's record says.** In `s_OSD-251.txt` this row has `Parameter Value[Growth Time Start Date (MM/DD/YY)]` `11/08/14`, `Parameter Value[Sample Harvest Date (MM/DD/YY)]` `05/18/13`, `Parameter Value[Launch Date]` `21-Sep-2014` and `Parameter Value[Growth Time]` `6` days.

**What the data or the other record show.** In the other 19 rows the harvest is after the growth start. `Atha_Ler-0_sl_FLT_0.57G_Rep3`, the other row with this growth start, has the harvest date `11/14/14`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which of the two dates is right.

**What NASA could check.** The growth start and harvest dates of this sample, with the depositor.

**Related findings already sent.** None. Entry R3-039 concerns the launch mission in the same table.

**Status.** Stands.

### R3-034. Six OSD-314 flight rows give SpaceX-6 for Mission and SpaceX-4 or SpaceX-11 for Mission Launch

**Studies.** OSD-314

**Samples.** `05G4_WT_RED_Col0_03g_Rep1`, `06H4_WT_RED_Col0_03g_Rep2`, `07A5_WT_RED_Col0_03g_Rep3`, `13I4_WT_DARK_Col0_03g_Rep1`, `14J4_WT_DARK_Col0_03g_Rep2`, `15A7_WT_DARK_Col0_03g_Rep3`

**Finding.** The mission fields of OSD-314 name SpaceX-4 and SpaceX-6. Six flight rows give SpaceX-6, although the launch characteristics list SpaceX-4 or SpaceX-11 and the protocol places SG3 on CRS-11.

**What NASA's record says.** `Comment[Mission Name]` is `SpaceX-4, SpaceX-6`, with `Comment[Mission Start]` `20-Sep-2014, 14-Apr-2015`. In `s_OSD-314.txt`, `Parameter Value[Mission]` is `SpaceX-6` in the six flight rows listed above and `SpaceX-4` in the other five.

**What the data or the other record show.** In all 11 flight rows `Characteristics[Mission Launch]` is `SpaceX-4 or SpaceX-11` and `Characteristics[Mission Return]` is `SpaceX-5 or SpaceX-11`. The protocol text says "SG3 was sent to the ISS during the SpaceX CRS-11 campaign (June 2017)".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show on which flight these samples were launched. No flight record was consulted.

**What NASA could check.** The launch and return missions and dates for each flight sample, with the depositor.

**Related findings already sent.** D3 of the first report says that OSD-313 and OSD-314 hold identical samples. The mission fields are new.

**Status.** Stands.

### R3-035. Twelve of 36 OSD-346 rows have launch, growth and harvest entries that do not fit together

**Studies.** OSD-346

**Samples.** `Athaliana_PhyA_Sample_119_0G`, `Athaliana_PhyA_Sample_137_0-08G`, `Athaliana_PhyA_Sample_140_0-13G`, `Athaliana_PhyB_Sample_173_0-76G`, `Athaliana_PhyA_Sample_152_0-25G`, `Athaliana_PhyA_Sample_155_0-39G`, `Athaliana_PhyA_Sample_157_0-25G`, `Athaliana_PhyA_Sample_159_0-34G`, `Athaliana_PhyB_Sample_153_0-3G`, `Athaliana_PhyB_Sample_158_0-3G`, `Athaliana_PhyA_Sample_180_1G`, `Athaliana_PhyB_Sample_178_0-76G`

**Finding.** In OSD-346, 12 of 36 rows have entries for launch, growth start, harvest or elapsed days that contradict each other.

**What NASA's record says.** All values are from `s_OSD-346.txt`. The columns are `Characteristics[Launch Mission]`, `Parameter Value[Launch Date]`, `Parameter Value[Growth Time Start Date]`, `Parameter Value[Sample Harvest Date]`, `Characteristics[Time between launch and sample harvest]`. `Parameter Value[Growth Time]` is `6` days in every row.

Three rows have a growth start and a harvest before the launch date they give:

| Sample | Launch mission | Launch date | Growth start | Harvest | Days from launch to harvest |
|---|---|---|---|---|---|
| `Athaliana_PhyA_Sample_119_0G` | SpaceX-4 | 21-Sep-2014 | 23-Mar-2013 | 29-Mar-2013 | 28 |
| `Athaliana_PhyA_Sample_137_0-08G` | SpaceX-4 | 21-Sep-2014 | 03-May-2013 | 09-May-2013 | 69 |
| `Athaliana_PhyA_Sample_140_0-13G` | SpaceX-4 | 21-Sep-2014 | 03-May-2013 | 09-May-2013 | 69 |

One row gives a launch mission and a launch date that do not belong together in any other row, and its harvest is also before the launch date:

| Sample | Launch mission | Launch date | Growth start | Harvest | Days from launch to harvest |
|---|---|---|---|---|---|
| `Athaliana_PhyB_Sample_173_0-76G` | SpaceX-2 | 21-Sep-2014 | 08-May-2013 | 24-May-2013 | 84 |

Six rows give 72 days from launch to harvest where the two dates are 78 days apart:

| Sample | Launch mission | Launch date | Growth start | Harvest | Days from launch to harvest |
|---|---|---|---|---|---|
| `Athaliana_PhyA_Sample_152_0-25G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |
| `Athaliana_PhyA_Sample_155_0-39G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |
| `Athaliana_PhyA_Sample_157_0-25G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |
| `Athaliana_PhyA_Sample_159_0-34G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |
| `Athaliana_PhyB_Sample_153_0-3G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |
| `Athaliana_PhyB_Sample_158_0-3G` | SpaceX-2 | 01-Mar-2013 | 12-May-2013 | 18-May-2013 | 72 |

Two rows, and also `Athaliana_PhyB_Sample_173_0-76G`, have a growth start 16 days before the harvest, with a growth time of 6 days:

| Sample | Launch mission | Launch date | Growth start | Harvest | Days from launch to harvest |
|---|---|---|---|---|---|
| `Athaliana_PhyA_Sample_180_1G` | SpaceX-2 | 01-Mar-2013 | 08-May-2013 | 24-May-2013 | 84 |
| `Athaliana_PhyB_Sample_178_0-76G` | SpaceX-2 | 01-Mar-2013 | 08-May-2013 | 24-May-2013 | 84 |

**What the data or the other record show.** In every other row SpaceX-2 goes with `01-Mar-2013` and SpaceX-4 with `21-Sep-2014`. In the 24 rows not listed, the days from launch to harvest equal the difference of the two dates, and the harvest is 6 days after the growth start. In the first four rows listed, the number of days given equals the time from 1 March 2013 to the harvest.

**How it was checked.** Separate readings of NASA's sample table gave the same result, three for the first four rows and two for the others. The differences between dates were computed for all 36 rows.

**What it does not show.** It does not show which entry of a row is right, or on which flight a sample was launched.

**What NASA could check.** The launch mission, launch date, growth start, harvest date, growth time and elapsed days of the 12 rows.

**Related findings already sent.** None. R3-040 concerns gravity and R3-041 concerns the mission list of this study.

**Status.** Stands.

### R3-050. The experiment end date in OSD-1 is before the start date

**Studies.** OSD-1

**Samples.** all 18 samples

**Finding.** The sample table of OSD-1 gives an experiment start of 4 July 2006 and an experiment end of 17 April 2006 for all 18 samples.

**What NASA's record says.** In `s_OSD-1.txt`, `Characteristics[Experiment Start Date (DD/MM/YYYY)]` is `04/07/2006` and `Characteristics[Experiment End Date (DD/MM/YYYY)]` is `17/04/2006` in all rows. The column names give the order day, month, year.

**What the data or the other record show.** The mission fields give `Comment[Mission Start]` `07/04/2006` and `Comment[Mission End]` `07/17/2006`, with the month first. The start dates agree. The end dates are three months apart.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show what the end date should be.

**What NASA could check.** The experiment end date of the 18 samples.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-051. A pool of flight and ground samples in OSD-105 has the factor value Space Flight

**Studies.** OSD-105

**Samples.** Pool of all FLT and GC samples

**Finding.** In OSD-105 the row named `Pool of all FLT and GC samples` has `Factor Value[Spaceflight]` `Space Flight`.

**What NASA's record says.** The row is in `s_OSD-105.txt` and in the protein assay table. The protocol text calls it a "pool of all flight and ground control samples". The pool of flight samples has `Space Flight`, the pool of ground samples `Ground Control` and the empty pool `Not Applicable`.

**What the data or the other record show.** OSD-101, OSD-98, OSD-102 and OSD-103 have a pool with the same name, and there the factor value is `Not Applicable`. In OSD-101 the pools of flight and of ground samples have the same values as in OSD-105, so only the mixed pool differs.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show that a result is affected. The pool is in the protein assay only. It is not in the run sheet of the RNA sequencing data, and we have not opened the processed protein files.

**What NASA could check.** The factor value of this pool.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-052. The flight rows of OSD-162 give SpaceX-3 as launch mission, and the investigation file gives SpaceX-8

**Studies.** OSD-162

**Samples.** `Mmus_BAL-TAL_EYE_FLT_Rep1_F1`, `Mmus_BAL-TAL_EYE_FLT_Rep2_F2`, `Mmus_BAL-TAL_EYE_FLT_Rep3_F3`, `Mmus_BAL-TAL_EYE_FLT_Rep4_F4`, `Mmus_BAL-TAL_EYE_FLT_Rep5_F5`, `Mmus_BAL-TAL_EYE_FLT_Rep6_F6`

**Finding.** The six flight rows of OSD-162 have the launch mission SpaceX-3. The mission fields of the same study and the six rows of OSD-161 with matching source names give SpaceX-8.

**What NASA's record says.** `Characteristics[Launch Mission]` in `s_OSD-162.txt` is `SpaceX-3` for the animals RR3_FLT_F1 to RR3_FLT_F6.

**What the data or the other record show.** `Comment[Mission Name]` of OSD-162 is `SpaceX-8` and `Comment[Mission Start]` is `04/08/2016`. The six rows have `Comment[Initiation Date]` `08-Apr-2016`. In `s_OSD-161.txt` the animals with the same source names have the launch mission `SpaceX-8`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show how the value arose. No flight record was consulted.

**What NASA could check.** The launch mission of the six rows.

**Related findings already sent.** C4 of the first report, R2-083 and entry R3-010 concern other fields of OSD-162.

**Status.** Stands.

### R3-053. Two OSD-235 assay rows repeat another row's depth and rRNA values and disagree with the raw sequence totals

**Studies.** OSD-235

**Samples.** `Mmus_C57-6J_LVR_Euth_C_DI_RLT-0d_ext1_Rep5_M11`, `Mmus_C57-6J_LVR_Euth_I_RNAlat_Rep1_M1`

**Finding.** In the assay table of OSD-235 two rows have the same read depth and the same rRNA value as another row. For these two the read depth differs from the number of raw reads in NASA's quality table.

**What NASA's record says.**

| Library | `Parameter Value[Read Depth]` | `Parameter Value[rRNA Contamination]` | Raw reads in the quality table |
|---|---|---|---|
| `Mmus_C57-6J_LVR_Euth_C_DI_RLT-0d_ext1_Rep5_M11` | `83674124` | `2.09` | 53,133,442 |
| `Mmus_C57-6J_LVR_Euth_C_DI_RLT-70d_Rep4_M10` | `83674124` | `2.09` | 83,674,124 |
| `Mmus_C57-6J_LVR_Euth_I_RNAlat_Rep1_M1` | `110941033` | `3.3` | 60,260,217 |
| `Mmus_C57-6J_LVR_Euth_I_DI_Rep1_M1` | `110941033` | `3.3` | 110,941,033 |

The last column is `raw_total_sequences_f` in `GLDS-235_rna_seq_qc_metrics_GLbulkRNAseq.csv`. The first two libraries share their values, and so do the last two.

**What the data or the other record show.** For the first and the third library the read depth is not the number of raw reads. For the other 73 of the 75 libraries the two numbers are equal.

**How it was checked.** Three separate readings of NASA's files gave the same result. The two numbers were compared for all 75 libraries.

**What it does not show.** The quality table repeats the assay's recorded depth and rRNA values in its corresponding metadata columns. The raw sequence totals provide a separate comparison for depth only. The correct rRNA values and any effect on count tables remain unknown.

**What NASA could check.** The read depths against the raw sequence totals and the rRNA percentages against the original quality reports.

**Related findings already sent.** Entry R3-012 concerns the spike-in counts of other libraries of this study.

**Status.** Stands.

### R3-054. One ground mouse of OSD-249 has the launch and euthanasia dates of the baseline mice

**Studies.** OSD-249

**Samples.** `Mmus_C57-6T_FCS_GC_ISS-T_Rep1_G2`

**Finding.** In OSD-249 the ground mouse ISS-T GC 2 has the launch date and the euthanasia date `09-Dec-2017`. OSD-244 gives the same animal `12-Dec-2017` and `03-Feb-2018 to 06-Feb-2018`.

**What NASA's record says.** In `s_OSD-249.txt` the row has `Comment[Launch Date (dd-mmm-yyyy)]` and `Comment[Euthanasia Date (dd-mmm-yyyy)]` `09-Dec-2017`, the values of the ISS-T baseline mice. `Factor Value[Spaceflight]` is `Ground Control`. The eight other ISS-T ground mice of the table have `12-Dec-2017` and `03-Feb-2018 to 06-Feb-2018`.

**What the data or the other record show.** In `s_OSD-244.txt` the animal with the same source name and the same tag, `7616`, has the dates of the other ground mice.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show that the sample itself is a baseline sample.

**What NASA could check.** The launch and euthanasia dates of this row.

**Related findings already sent.** R3-015 concerns the tag and weight of ISS-T GC 7 in this study. The lesser item N32 concerns the age given in the text.

**Status.** Stands.

### R3-055. The mission dates of OSD-249, OSD-342 and OSD-345 differ from their own texts and from other studies of the same flights

**Studies.** OSD-249, OSD-342, OSD-345

**Samples.** none, the fields describe the whole study

**Finding.** In three studies a mission date differs by 3 to 10 days from the one that the text of the same study implies and that other studies of the same flight record.

**What NASA's record says.**

| Study | Field | Value | Text of the same study | Other studies of the flight |
|---|---|---|---|---|
| OSD-249 | `Comment[Mission Start]` | `12-Dec-17` | launched "on SpaceX-13 on December 15, 2017" | `12/15/17` in OSD-243 to OSD-248 |
| OSD-342 | `Comment[Mission Start]` | `15-Dec-2019` | "maintained in microgravity for 33 days" | `12/05/2019` in OSD-824, `12/5/19` in OSD-863 and OSD-871 |
| OSD-345 | `Comment[Mission End]` | `13-May-2013` | "during a 30-day spaceflight" | `19-May-2013` in OSD-209 and OSD-471 |

**What the data or the other record show.** In OSD-342 the mission end is `07-Jan-2020`. That is 23 days after the start recorded there and 33 days after 5 December 2019. In OSD-345 the mission start is `19-Apr-2013`. The recorded end is 24 days later, and 19 May 2013 is 30 days later. In OSD-249 the flight rows of the sample table have the launch date `15-Dec-2017`.

**How it was checked.** Three separate readings of NASA's files gave the same result. The days were counted from the recorded dates.

**What it does not show.** No flight record was consulted. The duration statements alone cannot establish which mission endpoint is right. In OSD-249 the recorded mission start equals the launch date of 15 of the 16 ground-control rows. The exception is ISS-T GC 2 (R3-054).

**What NASA could check.** The three mission dates.

**Related findings already sent.** None on these fields. R3-015 and R3-054 concern sample rows of OSD-249.

**Status.** Stands.

### R3-056. In OSD-479 the age at assay of 243 rows does not fit the time point in the sample name

**Studies.** OSD-479

**Samples.** the 120 samples with names ending in _NOR_12months, the 123 samples with names ending in _RAWM_12months

**Finding.** In OSD-479 the samples named `_NOR_12months` have the age at assay 9 months, and those named `_RAWM_12months` have 11 months. The samples of two other tests named with 12 months have 12.

**What NASA's record says.** In `s_OSD-479.txt`, `Characteristics[Age at Assay]` is `9` in all 120 rows ending in `_NOR_12months` and `11` in all 123 rows ending in `_RAWM_12months`. These are also the values of the rows ending in `_NOR_9months` and `_RAWM_11months`.

**What the data or the other record show.** The rows ending in `_EPM_12months` and `_OF_12months` have `12`. The age at irradiation is `6` months. The protocol text says "The NOR assay was used at both ~3 to 4 months and 6 months after exposure" and "The RAWM was used ~5 to 5.5 and 6 to 6.5 months after GCRsim". Six months after irradiation the mice were about 12 months old.

**How it was checked.** Three separate readings of NASA's files gave the same result. The name and the age were compared for all rows of the table.

**What it does not show.** It does not show at what age each mouse was tested.

**What NASA could check.** The age at assay of the 243 rows.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-057. OSD-667 records a different diet for ten RR-10 vivarium mice from the diet recorded in other studies

**Studies.** OSD-667

**Samples.** `RR10_CLN_VIV_WT_V1`, `RR10_CLN_VIV_WT_V2`, `RR10_CLN_VIV_WT_V3`, `RR10_CLN_VIV_WT_V4`, `RR10_CLN_VIV_WT_V5`, `RR10_CLN_VIV_KO_V13`, `RR10_CLN_VIV_KO_V14`, `RR10_CLN_VIV_KO_V15`, `RR10_CLN_VIV_KO_V16`, `RR10_CLN_VIV_KO_V17`

**Finding.** OSD-667 records the diet `Standard chow` for its ten vivarium mice. OSD-466, OSD-899 and OSD-900 record `Nutrient Upgraded Rodent Food Bar (NuRFB)` for the same ten animal numbers, and OSD-462 for the five of them that it lists.

**What NASA's record says.** `Parameter Value[diet]` in `s_OSD-667.txt` is `Standard chow` in the ten rows of RR-10_VIV-01 to RR-10_VIV-05 and RR-10_VIV-13 to RR-10_VIV-17. The other 29 rows of the table have `Nutrient Upgraded Rodent Food Bar (NuRFB)`.

**What the data or the other record show.** In OSD-462, OSD-466, OSD-899 and OSD-900, `Parameter Value[Diet]` is `Nutrient Upgraded Rodent Food Bar (NuRFB)` for the animals with these source names. Read from OSD-667, the vivarium group differs from the other groups in diet. Read from the other four studies, it does not.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show what the mice ate.

**What NASA could check.** The diet recorded for each matching vivarium animal across the five studies.

**Related findings already sent.** C3 of the first report concerns the age at euthanasia in OSD-667, and entry R3-005 the genotype of two of its libraries.

**Status.** Stands.

### R3-058. In 36 rows of OSD-780 the red light value does not fit the light colour on the same row

**Studies.** OSD-780

**Samples.** 36 samples, listed in the evidence table

**Finding.** In OSD-780, 18 rows with the light colour `50%Red:50%Blue` have the red light value `90`, and 18 rows with `90%Red:10%Blue` have `50`.

**What NASA's record says.** The columns are `Parameter Value[Light Color]` and `Parameter Value[Red Light]` in `s_OSD-780.txt`. Most of the 36 names contain pillow6 with red or pillow12 with blue, for example `VEG04A_GC_leaf_pillow6_red_clean` and `VEG04A_GC_leaf_pillow12_blue_clean`.

**What the data or the other record show.** In 85 other rows `90%Red:10%Blue` goes with `90`, and in 81 other rows `50%Red:50%Blue` goes with `50`.

**How it was checked.** The two columns were compared for all rows of the sample table.

**What it does not show.** It does not show which light the plants received. Where a sample name contains the word red or blue, it agrees with the light colour.

**What NASA could check.** The red light value of the 36 rows.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-059. The vivarium controls of 13 studies are recorded in flight hardware, and the texts describe standard vivarium housing

**Studies.** OSD-253, OSD-904, OSD-905, OSD-906, OSD-907, OSD-908, OSD-909, OSD-910, OSD-911, OSD-912, OSD-913, OSD-914, OSD-915

**Samples.** the 20 vivarium control rows of OSD-253, the 222 vivarium control rows of OSD-904 to OSD-915

**Finding.** In OSD-253 and in OSD-904 to OSD-915 the vivarium control rows have the habitat `Rodent Flight Hardware (Transporter and Habitat)`, as the flight rows do. The texts of these studies say that the vivarium mice were in standard vivarium housing.

**What NASA's record says.** `Parameter Value[habitat]` is `Rodent Flight Hardware (Transporter and Habitat)` in all rows of all 13 sample tables. The vivarium control rows are 20 in OSD-253 and, for OSD-904 to OSD-915 in order, 20, 19, 20, 19, 20, 12, 17, 20, 19, 18, 19, 19.

**What the data or the other record show.** The protocol text of each of OSD-904 to OSD-915 says "VGC mice were housed at NASA Kennedy Space Center in standard vivarium conditions at 4 mice per cage". The description of OSD-253 names the group "Vivarium (standard vivarium housing for the same duration of time as flight)". OSD-511 and OSD-742, which are on the same mission as OSD-904 to OSD-915, have `Standard Vivarium Cage` and `Standard mouse vivarium cage` for their vivarium controls.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** Habitat is a parameter rather than a factor in these tables. The records do not establish which hardware the vivarium mice occupied or whether any analysis used the habitat field.

**What NASA could check.** The habitat of the vivarium control rows in the 13 studies.

**Related findings already sent.** None on this field in these studies. R3-003, R3-016 and the question R3-024 concern other data of OSD-253. R3-007 concerns the habitat of ground controls in OSD-164.

**Status.** Stands with a caveat. Standard vivarium conditions do not by themselves identify the hardware.

### R3-065. RR-7 kidney (OSD-253) and skin (OSD-254): in 20 comparisons between groups of the same recorded strain, most genes on NASA's lists also differ in expression between the two mouse strains

**Studies.** OSD-253, OSD-254

**Samples.** `Mmus_C57-6J_KDN_FLT_75days_Rep2_F7`, `Mmus_C3H-HeJ_KDN_FLT_75days_Rep2_F8`, `Mmus_C57-6J_SKN_VIV_25days_Rep4_V13`, `Mmus_C3H-HeJ_SKN_VIV_25days_Rep4_V14`

**Finding.** NASA's differential-expression tables for RR-7 kidney and skin have 32 comparisons between groups of the same recorded strain in which one group holds a library of R3-003. In 20 of them, more than half of the listed genes are strain genes. We identified strain genes by comparing the two strains at the same condition, duration and light, excluding groups containing any of the four libraries.

**What NASA's record says.** The group tables place each of the four libraries in a group of five by its recorded strain. F7 and F8 are in the flight groups of about 75 days in the kidney study. V13 and V14 are in the vivarium groups of about 25 days in the skin study. The kidney comparison `(C57BL/6J & Ground Control & ~75 day & Blue light)v(C57BL/6J & Space Flight & ~75 day & White light)` is between two groups recorded as C57BL/6J. NASA lists 151 genes for it with an adjusted p below 0.05.

**What the data or the other record show.** Of these 151 genes, 115 are strain genes as defined below. For 114 of the 115, the sign of the log2 fold change for ground control versus flight matches the majority sign for C57BL/6J versus C3H/HeJ. The matching comparison at the other duration holds none of the four libraries. It lists 9 genes, of which 5 are strain genes and 2 have that sign.

In these 20 comparisons more than half of NASA's genes are strain genes. Durations are approximate, as in NASA's group names.

| Study | Library | Other group | Listed | Strain genes | Expected sign | Matching comparison: listed, strain genes, expected sign |
|---|---|---|---|---|---|---|
| OSD-253 | F8 | Basal | 266 | 147 | 144 | 86, 9 and 5 |
| OSD-253 | F8 | Ground control, 25 days, blue light | 81 | 62 | 62 | 18, 8 and 5 |
| OSD-253 | F8 | Ground control, 75 days, blue light | 86 | 64 | 64 | 17, 7 and 4 |
| OSD-253 | F8 | Flight, 25 days | 73 | 60 | 59 | none |
| OSD-253 | F8 | Vivarium, 25 days | 105 | 84 | 84 | 16, 6 and 4 |
| OSD-253 | F8 | Vivarium, 75 days | 82 | 63 | 63 | 11, 7 and 5 |
| OSD-253 | F7 | Ground control, 25 days, blue light | 242 | 153 | 153 | 18, 5 and 3 |
| OSD-253 | F7 | Ground control, 75 days, blue light | 151 | 115 | 114 | 9, 5 and 2 |
| OSD-253 | F7 | Flight, 25 days | 222 | 153 | 153 | none |
| OSD-253 | F7 | Vivarium, 25 days | 177 | 144 | 144 | 63, 10 and 2 |
| OSD-253 | F7 | Vivarium, 75 days | 155 | 134 | 133 | 24, 7 and 2 |
| OSD-254 | V14 | Basal | 172 | 93 | 92 | 19, 8 and 6 |
| OSD-254 | V14 | Ground control, 25 days | 63 | 42 | 42 | 133, 9 and 8 |
| OSD-254 | V14 | Ground control, 75 days | 57 | 50 | 50 | 160, 5 and 5 |
| OSD-254 | V14 | Flight, 25 days | 56 | 44 | 44 | 16, 8 and 8 |
| OSD-254 | V14 | Flight, 75 days | 62 | 52 | 52 | 141, 12 and 11 |
| OSD-254 | V14 | Vivarium, 75 days | 34 | 22 | 22 | none |
| OSD-254 | V13 | Ground control, 25 days | 120 | 92 | 92 | 5, 3 and 1 |
| OSD-254 | V13 | Ground control, 75 days | 102 | 87 | 87 | 3, 1 and 0 |
| OSD-254 | V13 | Vivarium, 75 days | 86 | 76 | 76 | none |

This is not so in the other 12 comparisons. Nine are in the kidney study, against the rerun ground controls and one basal group. Three are in the skin study. They list more genes, and strain genes are 9% to 24% of them.

| Study | Library | Other group | Listed | Strain genes | Expected sign | Matching comparison: listed, strain genes, expected sign |
|---|---|---|---|---|---|---|
| OSD-253 | F8 | Ground control rerun, 25 days, blue light | 2,244 | 242 | 195 | 2,972, 137 and 50 |
| OSD-253 | F8 | Ground control rerun, 25 days, white light | 2,897 | 289 | 239 | 2,321, 113 and 41 |
| OSD-253 | F8 | Ground control rerun, 75 days, blue light | 2,986 | 257 | 209 | 2,314, 121 and 41 |
| OSD-253 | F8 | Ground control rerun, 75 days, white light | 2,318 | 236 | 192 | 2,792, 133 and 51 |
| OSD-253 | F7 | Basal | 1,382 | 304 | 300 | 90, 9 and 2 |
| OSD-253 | F7 | Ground control rerun, 25 days, blue light | 4,343 | 413 | 392 | 1,419, 54 and 42 |
| OSD-253 | F7 | Ground control rerun, 25 days, white light | 3,939 | 393 | 367 | 2,882, 113 and 74 |
| OSD-253 | F7 | Ground control rerun, 75 days, blue light | 2,781 | 303 | 293 | 2,907, 124 and 84 |
| OSD-253 | F7 | Ground control rerun, 75 days, white light | 3,987 | 404 | 383 | 2,622, 107 and 70 |
| OSD-254 | V13 | Basal | 1,113 | 197 | 194 | 73, 1 and 0 |
| OSD-254 | V13 | Flight, 25 days | 686 | 134 | 134 | 6, 1 and 0 |
| OSD-254 | V13 | Flight, 75 days | 554 | 131 | 131 | 52, 1 and 0 |

The matching comparison has about 25 days and about 75 days exchanged. The comparisons between the two durations of one condition have none. In three matching comparisons strain genes are also more than half, but these list only 5 to 11 genes.

We also recomputed the comparisons from NASA's count tables. This is our calculation and not NASA's result. With all libraries it found 97% to 100% of NASA's genes in each of the 32 comparisons, and at most 6 other genes. For the kidney comparison above it found the same 151 genes. Without F7 and F8 it found 10 genes, all in NASA's list. With the strain labels of F7 and F8 exchanged it found 8, all in NASA's list. Without F7 alone it found 10. Without any one of the other four libraries of that group it found 156 to 228 genes, including 129 to 146 of NASA's.

This table gives the share of NASA's genes that remain in the recomputation, lowest to highest.

| Left out or changed | The 20 comparisons | The other 12 |
|---|---|---|
| Both libraries of the study named in R3-003 left out | 3% to 26% | 67% to 88% |
| Strain labels of these two libraries exchanged | 4% to 33% | 55% to 87% |
| Only the library of R3-003 in the group left out | 3% to 24% | 64% to 87% |
| Any one other library of the same group left out | 70% to 100% | 25% to 100% |

In each of the 20 comparisons, fewer of NASA's genes remain without the library of R3-003 than without any other library of its group. In each of the other 12, its removal is within the range of the other removals. The number of genes does not always fall. Without V13 and V14, two skin comparisons of V14 have more genes than NASA lists. Against the ground control of 75 days it is 171 instead of 57, with 6 of NASA's genes. Against the flight group of 25 days it is 66 instead of 56, with 11 of NASA's genes.

**How it was checked.** The counts in the first two tables can be repeated from the two files `GLDS-253_rna_seq_differential_expression_GLbulkRNAseq.csv` and `GLDS-254_rna_seq_differential_expression_GLbulkRNAseq.csv` alone. The files give every pair of groups in both orders, and we counted each pair once. A listed gene has a value below 0.05 in the adjusted p column of the comparison. For the strain genes we took the comparisons of C57BL/6J with C3H/HeJ at the same condition, duration and light in which neither group holds a library of R3-003. There are 10 in the kidney table and 6 in the skin table. A strain gene has, in more than half of them, an adjusted p below 0.05 and an absolute log2 fold change above 1 with the same sign. No other condition was applied. This gives 1,097 strain genes in kidney and 846 in skin. Expected sign counts the strain genes that change, in the group with the library of R3-003 against the other group, towards the other strain: for F7 and V13 in the direction of C3H/HeJ over C57BL/6J, for F8 and V14 the reverse. In the matching comparison the group of the same condition at the other duration takes the place of the group with the library. Two separately written programs gave the same counts for both tables.

The recomputation used the RSEM count tables, rounded, without the ERCC rows and without genes that have 10 counts or fewer in total. When libraries were left out, the genes with 10 counts or fewer were removed again from the libraries that remained. One model was fitted to all groups of a study, with a Wald test for each comparison. We used pydeseq2 0.7.0, written in Python. NASA's software lists name DESeq2 1.46.0, written in R. Independent filtering used the level 0.1, the default of DESeq2 in R. For skin, we adapted the software to use a normalization factor for each gene in each library. We recovered the factors from NASA's counts and normalized counts where the rounded count was positive, estimated them where it was zero from the gene's factors in other libraries and a library effect estimated from genes with positive counts in every library, and recalculated them after leaving libraries out. The kidney count table has whole numbers, and NASA's normalized counts there correspond to one factor for each library, so one factor was used. A second, separately written recomputation applied the 10-count filter only before leaving libraries out. It reproduced 134 of the 170 recomputed evidence rows exactly. In the other 36, individual counts differed by at most 22 genes. All results reported above held in that recomputation.

**What it does not show.** The profile is a property of the reads, and the record may be right about the animal. The comparisons do not show which record needs a change. A count of genes depends on the thresholds, and the removal of a library also makes its group smaller. The recomputation is ours, and NASA's program was not run. For OSD-253 the table that NASA serves as made without rRNA genes is the same file, byte for byte, as the one counted here. For OSD-254 the two differ, and we did not examine the second. We did not examine pathway results or any publication. This entry does not report comparisons between strains involving any of the four libraries. The tables of the two studies of R3-005 list too few genes that differ between the p21 lines for a count of this kind, so we make no statement about them.

**What NASA could check.** The strain of the four libraries, as in R3-003. Once that is settled, whether the comparison tables of OSD-253 and OSD-254 should be made again or carry a note.

**Related findings already sent.** None on these tables. Entry R3-003 concerns the strain profile of the same four libraries.

**Status.** Stands with a caveat. Expression evidence only. The recomputation is ours and not NASA's.

## Seriousness 3

### R3-007. OSD-164 and OSD-47 assign different habitats to similarly labelled RR-1 ground controls

**Studies.** OSD-47, OSD-164

**Samples.** OSD-164: GC 1, GC 2, GC 3 (liver and spleen, 6 rows), OSD-47: RR-1_GC_M1, RR-1_GC_M2, RR-1_GC_M3 (3 rows)

**Finding.** The two studies assign different habitats to similarly labelled RR-1 controls. Animal correspondence is unconfirmed.

**What NASA's record says.** In `s_OSD-164.txt`, `Parameter Value[habitat]` is `Vivarium Cage` in all six ground rows, and `Comment[LSDA Subject ID]` is `CASIS GC 1` to `CASIS GC 3`. The six flight rows have `Rodent Habitat`.

**What the data or the other record show.** In `s_OSD-47.txt`, the ground controls with the submitted names `GC 1-liver` to `GC 3-liver` have `Rodent Habitat`. The protocol text of OSD-47 says that the ground controls were "housed in identical hardware and matching ISS environmental conditions". Read from OSD-164, flight and ground differ in housing. Read from OSD-47, they do not.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** No shared animal number shows that the two tables describe the same three mice. The animal numbers in the names, the strain (`C57BL/6NTac`), the supplier, the age and the duration agree. The records do not establish whether the housing descriptions refer to the same animals.

**What NASA could check.** Whether the ground animals of OSD-164 are those of OSD-47, and where they were housed.

**Related findings already sent.** None.

**Status.** Stands with a caveat. Animal correspondence is unconfirmed.

### R3-008. Five control samples held by both OSD-56 and OSD-129 have two different 1G labels

**Studies.** OSD-56, OSD-129

**Samples.** `GSM506089`, `GSM506093`, `GSM506097`, `GSM506115`, `GSM506116`

**Finding.** The five shared controls have different 1G labels. '1G on Earth' leaves vessel use unspecified.

**What NASA's record says.** In `s_OSD-56.txt`, `Factor Value[Microgravity Simulation]` is `1G by RWV` for GSM506089, GSM506093, GSM506097, GSM506115 and GSM506116. RWV stands for rotating wall vessel.

**What the data or the other record show.** In `s_OSD-129.txt` the same column gives `1G on Earth` for the same five accessions. The label in OSD-56 names a vessel, and the label in OSD-129 does not. The protocol text of OSD-56 speaks of "parallel ground conditions (control-1g)" and does not say whether a vessel was used. The other five shared samples have `uG by RWV` in both studies.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** Both descriptions could be true. The files do not show whether the controls were in a vessel.

**What NASA could check.** Whether the 1G control cells were kept in a rotating vessel, and then one label for both studies.

**Related findings already sent.** D3 of the first report says that the two studies hold the same samples. It does not mention the labels.

**Status.** Stands.

### R3-023. The OSD-207 assay table names one raw file for two samples of different genotype

**Studies.** OSD-207

**Samples.** `KCNQ97 Female Ground Control-05`

**Finding.** The RNA-seq assay rows of `KCNQ97 Female Ground Control-05` and `KCNQ370 Female Ground Control-04` name the same raw archive.

**What NASA's record says.** The rows of both samples have `Raw Data File` `GLDS-207_rna-seq_04Mix_2-KCNQ_370-Female.tar.gz`. Sample 04 is recorded with genotype `KCNQ370` and `Mix 2`, sample 05 with genotype `Wild Type` and `Mix 1`.

**What the data or the other record show.** The other file names in this column carry the number and the mix of their own sample. The run sheet names a separate pair of files for sample 05 (`GLDS-207_rna_seq_KCNQ97_Female_GC_05_R1_raw.fastq.gz` and its R2 mate), and the read depths differ (31673327 and 30983863). These observations support a possible error in the archive reference for sample 05.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show any fault in the processed counts of sample 05, or in either mix entry.

**What NASA could check.** The raw file name in the row of sample 05. By the pattern of the other rows it would contain `05Mix_1`.

**Related findings already sent.** R2-076 reports the same kind of fault in OSD-457. Entry R3-002 concerns two other samples of this study.

**Status.** Stands.

### R3-026. OSD-701 holds two result files twice under different names

**Studies.** OSD-701

**Samples.** `50RH_Bag2_3`, `50RH_Bag3_3`

**Finding.** In OSD-701 two pairs of RSEM result files are identical byte for byte, and one name of each pair belongs to no sample in NASA's tables.

**What NASA's record says.** The sample table lists 20 samples, and there are 22 RSEM result files. The sample table has `50RH_Bag2_3` and `50RH_Bag3_3`. It has no `50RH_Bag2_1` and no `50RH_Bag3_1`. No row of the assay table names a file ending in `50RH_Bag2_1.txt` or `50RH_bag3_1.txt`.

**What the data or the other record show.**

| File | Identical to | MD5 of both |
|---|---|---|
| `GLDS-631_metatranscriptomics_RSEM.genes.results_50RH_Bag2_1.txt` | `GLDS-631_metatranscriptomics_RSEM.genes.results_50RH_Bag2_3.txt` | 76e48124010def78b35adedbb99c45a3 |
| `GLDS-631_metatranscriptomics_RSEM.genes.results_50RH_bag3_1.txt` | `GLDS-631_metatranscriptomics_RSEM.genes.results_50RH_bag3_3.txt` | 242db2479fbad7d50ad998c12e45a971 |

Someone who reads all result files would count two samples twice.

**How it was checked.** The files were compared byte for byte. Two separate readings of NASA's tables gave the same result.

**What it does not show.** It does not show that any analysis served by NASA uses the two extra files.

**What NASA could check.** Whether the two files ending in `50RH_Bag2_1.txt` and `50RH_bag3_1.txt` should be removed.

**Related findings already sent.** None. OSD-701 is in neither report.

**Status.** Stands.

### R3-027. OSD-714 gives the ground mice one substrain in the sample table and another in the protocol text

**Studies.** OSD-714

**Samples.** `MHU1_GC1`, `MHU1_GC2`, `MHU1_GC3`, `MHU4_GC1`, `MHU4_GC2`, `MHU4_GC3`, `MHU5_GC1`, `MHU5_GC2`, `MHU5_GC3`

**Finding.** In OSD-714 the sample table records the nine ground control mice as `C57BL/6NCrl`, while the protocol text calls the ground control mice C57BL/6J.

**What NASA's record says.** In `s_OSD-714.txt`, `Characteristics[Strain]` is `C57BL/6NCrl` and `Characteristics[Animal Source]` is `Charles River Laboratories` in the nine ground rows. The twelve flight rows have `C57BL/6J` and `Jackson Laboratory`.

**What the data or the other record show.** The protocol text says: "The GC group comprised six age-matched (8 or 9 weeks old) male C57BL/6 J mice per mission" (NASA's text has a thin space before the J). It also says that C57BL/6 J mice were bought from Jackson Laboratories and from Charles River Laboratories, without saying which group came from which. OSD-288 and OSD-289 also record the MHU-1 ground mice as `C57BL/6NCrl`. If the table is right, the comparison of flight and ground is also a comparison of two substrains, and the text does not say so.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** This is a contradiction between a table and free text. It does not show which is right. The recorded supplier is consistent with the table. The two sister studies also support its MHU-1 entries.

**What NASA could check.** The substrain of the ground mice of each of the three missions, and the sentence in the protocol text.

**Related findings already sent.** The lesser items LA20 (OSD-532) and LA23 (OSD-288) and finding C11 of the first report (OSD-457 and OSD-690) report the same kind of conflict in other studies.

**Status.** Stands with a caveat. Table against free text.

### R3-028. The launch dates in the OSD-714 protocol text differ from the mission start dates in the same record

**Studies.** OSD-714

**Samples.** MHU1_AG1 to MHU1_AG3, MHU1_MG1 to MHU1_MG3, MHU4_PG1 to MHU4_PG3, MHU5_PG1 to MHU5_PG3

**Finding.** The text differs from Mission Start for all three missions and matches Habitation Start for MHU-4 and MHU-5.

**What NASA's record says.**

| Mission | Launch date in the text | `Comment[Mission Start]` | `Comment[Experiment Start Date]`, flight rows | `Comment[Habitation Start Date]`, flight rows |
|---|---|---|---|---|
| MHU-1 (SpaceX-9) | June 18, 2016 | 07/18/2016 | 18-Jul-2016 | 21-Jul-2016 |
| MHU-4 (SpaceX-17) | May 7, 2019 | 05/04/2019 | 04-May-2019 | 07-May-2019 |
| MHU-5 (SpaceX-20) | March 10, 2020 | 03/07/2020 | 07-Mar-2020 | 10-Mar-2020 |

**What the data or the other record show.** The difference is one month for MHU-1, where the text has June and the tables have July, and three days for MHU-4 and MHU-5.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** The launch dates in the text differ from the dates in the tables. The records do not establish whether Mission Start was intended to mean launch. No flight log was consulted.

**What NASA could check.** The three launch dates in the protocol text.

**Related findings already sent.** R2-095 and the lesser item N03 concern the ground control dates of this study. Entry R3-009 concerns the mission fields of SpaceX-9.

**Status.** Stands with a caveat. Tables against free text.

### R3-029. OSD-205 names ARG1 KO in the protocol and HSFA2 KO in the description and genotype table

**Studies.** OSD-205

**Samples.** Recorded Source Name values, disputed in R2-048: `GSM2152582`, `GSM2152583`, `GSM2152584`, `GSM2152585`, `GSM2152586`, `GSM2152587`

**Finding.** The protocol text names ARG1 KO SALK_024542C. The title names HSFA2, and the description and genotype entries identify HSFA2 KO.

**What NASA's record says.** In `s_OSD-205.txt`, `Factor Value[Genotype]` is `HSFA2 KO` in 6 of 16 rows and `Wild Type` in the other ten. The study title begins "HSFA2 functions in the physiological adaptation". The study description says "a knock-out line deficient in the gene encoding HSFA2 (HSFA2 KO)".

**What the data or the other record show.** The protocol text of the same study names the "ARG1 KO SALK_024542C line" as the second cell line. It does not name an HSFA2 line.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** This is a contradiction between free text and the other parts of the record. It does not show which line was grown. The title, the description and the table agree with each other.

**What NASA could check.** The line name in the protocol text.

**Related findings already sent.** R2-048 concerns GEO accessions of ARG1 knock-out arrays that are cited in this study.

**Status.** Stands with a caveat. Free text against the table.

### R3-030. OSD-1003 has ERCC counts but no ERCC, spike-in or ExFold annotation in its three ISA files

**Studies.** OSD-1003

**Samples.** all 29 libraries

**Finding.** The unnormalised count table contains 92 ERCC rows. ERCC-00002 is positive in all 29 libraries. We found no ERCC, spike-in or ExFold annotation in the three ISA files.

**What NASA's record says.** The sample table, the assay table and the investigation file of OSD-1003 contain none of the words ERCC, spike or ExFold.

**What the data or the other record show.** The 92 rows are lines 56750 to 56841 of `GLDS-811_rna-seq_RSEM_Unnormalized_Counts.csv`. The three ISA files do not say whether a spike-in was added or which mix was used.

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which mix was used, how much was added, or that any count is wrong.

**What NASA could check.** Whether a spike-in was added and which mix, and a note of it in the assay table.

**Related findings already sent.** None on this point. R2-097 mentions the gravity level of this study.

**Status.** Stands.

### R3-036. The growth protocol of OSD-38 describes a ground simulation, and the study has flown samples

**Studies.** OSD-38

**Samples.** the 9 flight rows

**Finding.** The growth protocol of OSD-38 describes two sets of plates kept on the ground to simulate a flight. The study description and nine rows of the sample table concern flown samples. The two texts also give different light treatments, 2 hours and 1 hour.

**What NASA's record says.** The study description says "The BRICs were maintained at 4C until spaceflight" and "followed by 2 hours of white light treatment". `Factor Value[Spaceflight]` is `Space Flight` in 9 of 36 rows of `s_OSD-38.txt`.

**What the data or the other record show.** The growth protocol says that the plates grew for 76 hours "to simulate duration of growth of the comparable spaceflight experiment". It says "Another 22 plates were prepared identically at Ohio University" and "followed by 1 h of white light treatment". It does not describe the growth of the flown plates.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The description gives two hours for the flight experiment. The growth protocol describes a ground simulation and gives one hour. These may be different treatments. The files do not independently establish what each set received.

**What NASA could check.** A growth protocol for the flown samples, and the length of the light treatment of each set, with the depositor.

**Related findings already sent.** R2-014 concerns three preservation-test samples. Its supporting evidence mentions the ground hardware comparison. The difference in light-treatment duration is new.

**Status.** Stands with a caveat. Both texts can be true.

### R3-037. OSD-120 and OSD-678 give different ages at harvest for plants from the same plates

**Studies.** OSD-120, OSD-678

**Samples.** the 36 samples of the RNA-seq assay in each study

**Finding.** OSD-678 says that its plants came from the same plates as those of OSD-120. It gives a harvest at 11 days, and OSD-120 gives 13 days.

**What NASA's record says.** The protocol text of OSD-678 says "The plants used in this study were from the same plates as those used for the collection of root tips in OSD-120" and "The 11-day old plants were harvested". `Parameter Value[Growth Time]` and `Parameter Value[Age at Sample Harvest]` are `11` in all 36 rows.

**What the data or the other record show.** The protocol text of OSD-120 says "At 13 days, most seedlings were photographed, and then harvested". `Parameter Value[Growth Time]` is `13` for the 36 samples of its RNA-seq assay.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** Both ages can be true if the plates were harvested on two days or the days were counted from different events. The record does not say so.

**What NASA could check.** The day of harvest and the event from which the days are counted, for both studies.

**Related findings already sent.** R2-038 concerns a photograph linked to an OSD-120 sample and R2-081 concerns photograph dates.

**Status.** Stands with a caveat. Both ages can be true.

### R3-038. The OSD-121 protocol identifies the ground controls as pre-flight test samples, but the sample and assay tables omit the test name

**Studies.** OSD-121

**Samples.** `Atha_Ler-0_sShoots_GC_Rep1`, `Atha_Ler-0_sShoots_GC_Rep2`, `Atha_Ler-0_sShoots_GC_Rep3`

**Finding.** The protocol text of OSD-121 says that the samples labelled ground control came from the Pre-flight Verification Test. The sample table labels them Ground Control. Neither it nor the three assay tables names the test.

**What NASA's record says.** In `s_OSD-121.txt`, `Factor Value[Spaceflight]` is `Ground Control` for the three samples.

**What the data or the other record show.** The protocol text says: "The samples labeled ground control were taken from the Pre-flight Verification Test (PVT) because the quality of the RNA from the official Ground Control was lacking".

**How it was checked.** Three separate readings of NASA's files gave the same result. The sample table and the three assay tables were searched for the name of the test.

**What it does not show.** The protocol discloses the substitution. The supplementary Bioanalyzer workbook also identifies PVT material. The omission concerns the sample and assay tables and does not establish that the ground label is wrong.

**What NASA could check.** A note in the sample table that these three samples come from the Pre-flight Verification Test.

**Related findings already sent.** None.

**Status.** Stands with a caveat. An omission in the sample and assay tables. Both statements can be true.

### R3-039. OSD-251 calls the launch of 21 September 2014 SpaceX CRS-3 in the sample table and CRS-4 in the text

**Studies.** OSD-251

**Samples.** `Atha_Ler-0_sl_FLT_0.36G_Rep3`, `Atha_Ler-0_sl_FLT_0.57G_Rep3`, `Atha_Ler-0_sl_FLT_0.57G_Rep4`, `Atha_Ler-0_sl_FLT_1G_Rep3`

**Finding.** In OSD-251 four rows of the sample table call the launch of 21 September 2014 SpaceX CRS-3. The protocol text calls it SpaceX CRS-4, and the mission fields name SpaceX-4.

**What NASA's record says.** In `s_OSD-251.txt` the four rows have `Parameter Value[Mission Launch]` `SpaceX CRS-3`, `Parameter Value[Launch Date]` `21-Sep-2014` and `Parameter Value[Mission Return]` `SpaceX CRS-5`.

**What the data or the other record show.** The protocol text says "the second set of seedlings were carried to the ISS on SpaceX CRS-4 (September 2014) and returned on CRS-5 (February 2015)". `Comment[Mission Name]` is `SpaceX-2, SpaceX-4` and `Comment[Mission Start]` is `03/01/2013, 09/21/2014`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which name is right. The launch date itself agrees between the table and the mission fields.

**What NASA could check.** The launch mission of the four rows.

**Related findings already sent.** None. Entry R3-033 concerns the harvest date of one of these rows.

**Status.** Stands.

### R3-040. Four phyB samples of OSD-346 are labelled 1G, and their names and actual gravity levels give 0.76 g and 0.8 g

**Studies.** OSD-346

**Samples.** `Athaliana_PhyB_Sample_173_0-76G`, `Athaliana_PhyB_Sample_233_0-8G`, `Athaliana_PhyB_Sample_178_0-76G`, `Athaliana_PhyB_Sample_238_0-8G`

**Finding.** In OSD-346 the four phyB samples with the factor value `1G by centrifugation` have names and actual gravity levels of 0.76 g and 0.8 g.

**What NASA's record says.** `Factor Value[Altered Gravity]` in `s_OSD-346.txt` is `1G by centrifugation` for the four samples.

**What the data or the other record show.** `Parameter Value[Actual Gravity Level]` is `0.76G` in two of the rows and `0.8G` in the other two, as in the sample names. The four phyA samples with the same factor value have `0.88G`, `0.92G`, `1G` and `1.05G`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The protocol describes six nominal gravity conditions, including 0.8 g and 1.0 g. It does not explain how these four samples were assigned to the 1G factor. The recorded actual levels do not establish a grouping error.

**What NASA could check.** The rule used to assign the gravity factor to these four samples.

**Related findings already sent.** None. Entry R3-035 concerns dates in the same table.

**Status.** Stands with a caveat. Both values can be true.

### R3-041. The mission fields of OSD-346 name one of its two flights

**Studies.** OSD-346

**Samples.** the 15 rows with launch mission SpaceX-4

**Finding.** The mission fields of OSD-346 name only SpaceX-2, while 15 of 36 rows of the sample table give the launch mission SpaceX-4.

**What NASA's record says.** `Comment[Mission Name]` is `SpaceX-2`, `Comment[Mission Start]` is `03/01/2013` and `Comment[Mission End]` is `03/26/2013`.

**What the data or the other record show.** `Characteristics[Launch Mission]` in `s_OSD-346.txt` is `SpaceX-4` in 15 rows. The protocol text says "the second set of seedlings were carried to the ISS on SpaceX CRS-4 (September 2014)".

**How it was checked.** Two separate readings of NASA's files gave the same result.

**What it does not show.** The entries that are present can be true. The second flight is missing from the mission fields. The launch mission of some rows is itself in question (R3-035).

**What NASA could check.** Adding the second mission to the mission fields.

**Related findings already sent.** None.

**Status.** Stands.

### R3-042. The growth start of OSD-427 differs by one day between the sample table and the protocol text

**Studies.** OSD-427

**Samples.** all 48 samples

**Finding.** The sample table of OSD-427 gives the growth start 02/26/2017 for all 48 samples, and the protocol text gives 02/25/2017.

**What NASA's record says.** `Parameter Value[Growth Time Start Date (MM/DD/YYYY)]` in `s_OSD-427.txt` is `02/26/2017` in all 48 rows.

**What the data or the other record show.** The protocol text says "growth time began on 02/25/2017".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** Both dates can be true if they are given in different time zones. The record does not name a time zone.

**What NASA could check.** One date for both places, or a note on the time zone.

**Related findings already sent.** R2-074 concerns another field of this study.

**Status.** Stands with a caveat. Both dates can be true.

### R3-043. The exposure duration in OSD-480 does not equal the dose divided by the dose rate

**Studies.** OSD-480

**Samples.** all 408 samples, by run

**Finding.** In OSD-480 the exposure duration is 5, 5, 6 and 6 days for runs 1 to 4. The absorbed dose divided by the dose rate of the same rows gives 6.00, 6.04, 5.84 and 6.08 days.

**What NASA's record says.** The columns of `s_OSD-480.txt` are `Parameter Value[exposure duration]` (days), `Parameter Value[absorbed radiation dose]` (milligray) and `Parameter Value[absorbed radiation dose rate]`, which is `0.292253` milligray per day in all rows. The dates are in the protocol text.

**What the data or the other record show.**

| Run | Rows | Exposure duration | Absorbed dose | Dose divided by dose rate | Dates in the text |
|---|---|---|---|---|---|
| 1 | 64 | 5 | 1.75352 | 6.00 | 2018-02-03 to 2018-02-8 |
| 2 | 176 | 5 | 1.76521 | 6.04 | 2018-02-15 to 2018-02-20 |
| 3 | 128 | 6 | 1.7067 | 5.84 | 2018-02-24 to 2018-03-01 |
| 4 | 40 | 6 | 1.77558 | 6.08 | 2018-04-07 to 2018-04-12 |

For each run the first and last date are five days apart. The duration column gives 5 days for two runs and 6 days for the other two.

**How it was checked.** Three separate readings of NASA's files gave the same result. The division was done for each run.

**What it does not show.** The protocol describes detector-based doses and defines experiment duration by the time the specimen was living in space. The quotient estimates exposure duration only if the stated rate represents the average over the same interval as the dose. The averaging interval and rounding convention are unclear.

**What NASA could check.** The exposure interval, dose-rate averaging interval and rounding convention for each run.

**Related findings already sent.** The lesser item N67 reports the growth time of 6 days for runs 3 and 4 against the 5-day experiment in the text. The exposure duration and the dose are new.

**Status.** Stands with a caveat. The intervals used for the three quantities may differ.

### R3-044. OSD-480 gives a red light intensity for samples whose growth light cycle is white light only

**Studies.** OSD-480

**Samples.** the 312 samples of Light Treatment 1

**Finding.** In OSD-480 the 312 rows of Light Treatment 1 have the growth light cycle `24 white light` and a red light intensity of `10-20`.

**What NASA's record says.** In `s_OSD-480.txt`, `Parameter Value[Growth Light Cycle]` is `24 white light` for the 312 rows with `Factor Value[Treatment]` `Light Treatment 1` and `12:12:48 white:red:white` for the 96 rows with `Light Treatment 2`. `Parameter Value[Red Light Intensity]` is `10-20` in all 408 rows.

**What the data or the other record show.** The growth protocol describes three days under white light. The treatment protocol describes subsequent blue light and darkness for both treatments. Neither specifies a red-light exposure.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The growth cycle and the treatment intensity belong to different protocol sections. The intensity may describe an equipment setting. These fields do not establish whether red light was applied.

**What NASA could check.** The light cycle of Light Treatment 1, and whether the red light intensity applies to it.

**Related findings already sent.** The undetermined item N66 concerns run numbering. The lesser item N67 concerns growth time and missing libraries.

**Status.** Stands with a caveat. Both values can be true.

### R3-045. The mission end recorded for OSD-480 is before the first run of the experiment

**Studies.** OSD-480

**Samples.** none, the field describes the whole study

**Finding.** The mission fields of OSD-480 end on 13 January 2018. The protocol text dates the four runs from 3 February to 12 April 2018 and the return to 5 May 2018.

**What NASA's record says.** `Comment[Mission Name]` is `SpaceX-13`, `Comment[Mission Start]` is `12/15/2017` and `Comment[Mission End]` is `01/13/2018`.

**What the data or the other record show.** The protocol text gives "Run 1: 2018-02-03 to 2018-02-8" and "Run 4: 2018-04-07 to 2018-04-12". It says that the samples returned "aboard the SpaceX CRS-14 Dragon capsule on 5 May 2018".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The mission fields may describe the launch vehicle alone. Its mission end and the end of the experiment can be different events. These dates do not establish an error in either record.

**What NASA could check.** Whether the mission fields should also name the return mission.

**Related findings already sent.** The undetermined item N66 concerns run numbering. The lesser item N67 concerns growth time and missing libraries.

**Status.** Stands with a caveat. Both statements can be true.

### R3-046. The protocol text of OSD-522 gives two numbers for its libraries, 12 and 20

**Studies.** OSD-522

**Samples.** the 12 samples listed in the RNA-seq assay table

**Finding.** The protocol text of OSD-522 speaks of 12 barcoded libraries and, in the next sentence, of "these 20 individual libraries". The RNA-seq assay table has 12 rows with distinct sample names.

**What NASA's record says.** The RNA-seq assay table has 12 rows with distinct sample names.

**What the data or the other record show.** The protocol text says "The 12 barcoded libraries were sized" and then "these 20 individual libraries were pooled".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The assay table does not establish the total number of libraries pooled for sequencing. The pooling sentence does not explain the difference.

**What NASA could check.** The number of libraries in the pooling sentence.

**Related findings already sent.** None.

**Status.** Stands with a caveat. Both numbers can be true.

### R3-060. Six RR-10 ground mice have a euthanasia date in OSD-466 one day before the date in OSD-667 and OSD-899

**Studies.** OSD-466

**Samples.** `RR10_FCS_GC_KO_G11`, `RR10_FCS_GC_WT_G12`, `RR10_FCS_GC_KO_G15`, `RR10_FCS_GC_WT_G16`, `RR10_FCS_GC_KO_G19`, `RR10_FCS_GC_WT_G20`

**Finding.** OSD-466 gives the euthanasia date 5 January 2021 for the ground mice GC-11, GC-12, GC-15, GC-16, GC-19 and GC-20. OSD-667 and OSD-899 give 6 January 2021 for the same animals.

**What NASA's record says.** `Comment[Euthanasia Date]` in `s_OSD-466.txt` is `05-Jan-2021` for all ten ground mice. `Parameter Value[duration]` is `29` days for these six and `28` for the other four.

**What the data or the other record show.** `s_OSD-667.txt` and `s_OSD-899.txt` have `06-Jan-2021` for the six animals. For the other four all three studies have `05-Jan-2021`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** It does not show which date is right. The durations in OSD-466 differ by one day between the six and the four, and its dates do not. Other reasons for a difference in duration are possible.

**What NASA could check.** The euthanasia date of the six mice.

**Related findings already sent.** The lesser item N51 concerns how the RR-10 studies write their dates.

**Status.** Stands.

### R3-061. The mission fields of OSD-252 and OSD-406 cover only part of the study periods described in their records

**Studies.** OSD-252, OSD-406

**Samples.** OSD-252, the 48 samples collected in 2018. OSD-406, the 12 rows assigned to Blue Origin New Shepard.

**Finding.** The mission fields of OSD-252 cover June and July 2017, while 48 of its 64 samples were collected between January and September 2018. OSD-406 names a December 2018 flight in its mission fields, while twelve rows refer to New Shepard, whose flight the protocol dates to December 2019.

**What NASA's record says.** In OSD-252, `Comment[Mission Name]` is `SpaceX-11`, `Comment[Mission Start]` is `06/03/2017` and `Comment[Mission End]` is `07/03/2017`. In OSD-406 the name is `VSS Unity`, and both dates are `12/13/2018`.

**What the data or the other record show.** In `s_OSD-252.txt`, `Comment[Collection Date]` is `23-Jun-2017` for 16 samples and `05-Jan-2018`, `06-Feb-2018`, `20-Aug-2018` or `01-Sep-2018` for the other 48. `Factor Value[Time]` names Flights 4 to 7. In `s_OSD-406.txt`, `Factor Value[Spacecraft]` is `Blue Origin New Shepard` for 12 of 24 samples, and the protocol text says "The NS-12 mission launched at 12:53 PM EST on December 11th, 2019".

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** Six of the twelve New Shepard rows are ground controls. The collection dates of OSD-252 alone do not identify the corresponding launch missions.

**What NASA could check.** Whether the mission fields cover all relevant flights and collection periods in both studies.

**Related findings already sent.** None on these studies. R3-041 is a case of the same kind.

**Status.** Stands.

### R3-062. OSD-773 sample S15 is recorded as root and has extract and file names carrying the leaf code LT

**Studies.** OSD-773

**Samples.** `H2-15-OL-RT-1B-E_S15`, `H2-15-OL-RT-1B-E_S15_ITS`

**Finding.** In the 16S and ITS assay tables of OSD-773, the sample names H2-15-OL-RT-1B-E_S15 and H2-15-OL-RT-1B-E_S15_ITS have extract and file names with LT in place of RT.

**What NASA's record says.** In the 16S table the `Extract Name` is `H2-15-OL-LT-1B-E_S15`, and the first file is `GLDS-676_Amplicon_H2-15-OL-LT-1B-E_S15_L001_R1_raw.fastq.gz`. The ITS table has the same difference for `H2-15-OL-RT-1B-E_S15_ITS`.

**What the data or the other record show.** In `s_OSD-773.txt`, `Characteristics[Organism Part]` is `root` for this sample. The sample before it, `H2-14-OL-LT-1B-E_S14`, has LT in its name and the organism part `Plant Leaves`.

**How it was checked.** Three separate readings of NASA's files gave the same result.

**What it does not show.** The number S15 is the same in all names, and no other sample claims these files. The difference may be in the names only.

**What NASA could check.** The organism part of sample S15, and its extract and file names.

**Related findings already sent.** None on this study.

**Status.** Stands with a caveat. The difference may be in the names only.

### R3-063. The assay table of OSD-948 names one read file for a paired-end library, and the checksum list names two

**Studies.** OSD-948

**Samples.** `GSM9349328`

**Finding.** In the RNA-seq assay table of OSD-948 the row of `GSM9349328` names one raw file, with an incomplete ending. The library is recorded as paired. NASA's checksum list and file listing name a forward and a reverse file for it.

**What NASA's record says.** `Raw Data File` of `GSM9349328` is `GLDS-780_rna_seq_GSM9349328_R1_raw.fastq.g`, and `Parameter Value[Library Layout]` is `PAIRED`. The other 94 rows of the table name two files each.

**What the data or the other record show.** The checksum list `GLDS-780_rna-seq_raw_md5sum_GLbulkRNAseq.txt` has `GSM9349328_R1_raw.fastq.gz` and `GSM9349328_R2_raw.fastq.gz`. The file listing of the study has `GLDS-780_rna_seq_GSM9349328_R1_raw.fastq.gz` and `GLDS-780_rna_seq_GSM9349328_R2_raw.fastq.gz`.

**How it was checked.** The number of files was counted in all 95 rows of the assay table and compared with the checksum list and the file listing for this library.

**What it does not show.** It does not show any effect on processed data. The files themselves were not opened.

**What NASA could check.** The `Raw Data File` entry of this row.

**Related findings already sent.** None on this study.

**Status.** Stands.

### R3-064. The file listing of OSD-948 has one read file for a paired-end library, and the assay table and checksum list name two

**Studies.** OSD-948

**Samples.** `GSM9349344`

**Finding.** The RNA-seq assay table and the checksum list of OSD-948 name a forward and a reverse read file for `GSM9349344`. NASA's file listing of the study has the forward file only.

**What NASA's record says.** `Raw Data File` of `GSM9349344` is `GLDS-780_rna-seq_GSM9349344_R1_raw.fastq.gz, GLDS-780_rna-seq_GSM9349344_R2_raw.fastq.gz`, and `Parameter Value[Library Layout]` is `PAIRED`. The checksum list `GLDS-780_rna-seq_raw_md5sum_GLbulkRNAseq.txt` has `GSM9349344_R1_raw.fastq.gz` and `GSM9349344_R2_raw.fastq.gz`.

**What the data or the other record show.** The file listing has `GLDS-780_rna_seq_GSM9349344_R1_raw.fastq.gz` and no reverse file for this sample. It has both files for each of the other 94 samples. This was so in the listing saved on 16 December 2026 (UTC) and in the listing as served on 24 December 2026.

**How it was checked.** The read files of all 95 samples were counted in both listings and compared with the assay table and the checksum list. The names in the listing have rna_seq where this assay row has rna-seq, so the files were matched by sample number and read direction.

**What it does not show.** The records can all be true at once if the reverse file exists and is missing only from the listing. We do not know whether NASA holds the file. No read file or processed data were opened, so any effect on processed data is unknown.

**What NASA could check.** Whether the reverse read file of this sample is held, and whether it should be in the file listing.

**Related findings already sent.** None on this study. Entry R3-063 concerns another sample of this study, whose assay row gives an incomplete forward filename and omits the reverse filename.

**Status.** Stands.

## Questions

This is a question and not a finding.

### R3-024. Intermediate ERCC profiles in four libraries of OSD-245 and OSD-253

**Studies.** OSD-245, OSD-253

**Samples.** OSD-245: Mmus_C57-6T_LVR_FLT_ISS-T_Rep3_F9, OSD-253: Mmus_C3H-HeJ_KDN_FLT_75days_Rep5_F20, OSD-253: Mmus_C3H-HeJ_KDN_VIV_75days_Rep3_V12, OSD-253: Mmus_C57-6J_KDN_GC_25days_Rep5_G17

**Question.** Four libraries have intermediate ERCC profiles and ERCC fractions 1.8 to 2.9 times their study medians. Can preparation records explain them?

**What NASA's record says.** The assay tables record a single mix for each of the four libraries.

**What the data or the other record show.**

| Study | Sample | Recorded | A/D value | ERCC fraction over the study median |
|---|---|---|---|---|
| OSD-245 | `Mmus_C57-6T_LVR_FLT_ISS-T_Rep3_F9` | Mix 1 | -0.57 | 1.8 |
| OSD-253 | `Mmus_C3H-HeJ_KDN_FLT_75days_Rep5_F20` | Mix 2 | -0.27 | 2.2 |
| OSD-253 | `Mmus_C3H-HeJ_KDN_VIV_75days_Rep3_V12` | Mix 2 | -0.31 | 2.2 |
| OSD-253 | `Mmus_C57-6J_KDN_GC_25days_Rep5_G17` | Mix 2 | -0.27 | 2.9 |

**How it was checked.** Separate analyses of NASA's count tables gave the same values.

**What it does not show.** The cause is not known. These four are not reported as discrepancies.

**What NASA could check.** Whether the preparation log shows a second addition, or anything else unusual, for these four libraries.

**Related findings already sent.** None. Entries R3-003 and R3-016 concern other libraries of OSD-253.

**Status.** Question, not counted as a finding.

## Additions to previously reported items

### R2-076 (OSD-457)

**What was sent.** The assay table gives three mandibular bone samples the raw files of three brown adipose tissue samples.

**What is new.** The study has two lists of checksums for the raw files, and they differ for these three mandibular files. One list assigns identical checksums to each pair. The other distinguishes them. The raw files were not checked. Neither list has been shown to be the correct one. The two lists agree on the other 189 files they share.

| Mandibular bone file | In `GLDS-457_rna-seq_raw_md5sum.tsv` | In `GLDS-457_rna-seq_raw_md5sum_GLbulkRNAseq.tsv` | Brown adipose file with the first value |
|---|---|---|---|
| `GSM4613925_raw.fastq.gz` | 36192790614000a2c5f2e211a5d1013c | 9b5b82a1163b5e9dee1d26466db7941f | `GSM4614025_raw.fastq.gz` |
| `GSM4613926_raw.fastq.gz` | fcfa6c7260fc146d6da57cf543b89e58 | 7943a16ed4c1c5574a4832a971788204 | `GSM4614026_raw.fastq.gz` |
| `GSM4613927_raw.fastq.gz` | 2d6919d3edbce3004a8e983ee6be032c | bfd028996bb9604c91346e52197dd6b3 | `GSM4614027_raw.fastq.gz` |

**What NASA could check.** Which list is current.

### C15 (OSD-516)

**What was sent.** Libraries 367477 and 367478 are labelled M2, and their sex genes contradict the record.

**What is new.** C15 already proposed F2. A separate donor analysis excluding XIST and seven Y genes favoured F2 for both libraries. After each other, their four nearest neighbours were F2-labelled. This is evidence from expression, and donor identity remains unconfirmed.

**What NASA could check.** The labels of the two samples in the depositor's list.

### A7 (OSD-418)

**What was sent.** The processed data of sample 571577 are a copy of those of sample 571576.

**What is new.** The run sheet `GLDS-418_rna_seq_bulkRNASeq_v1_runsheet.csv` names the same read file, `GLDS-418_rna-seq_MM_GST_PWB100_571576_R1_raw.fastq.gz`, for `MM_GST_PWB100_571576` and for `MM_GST_PWB40_571577`. This may be the point where the copy arose. That is a hypothesis.

**What NASA could check.** The file name in the row of `MM_GST_PWB40_571577`.

### N20 (OSD-245)

**What was sent.** The basal animals have the duration 0 in OSD-245 and 1 in its sister studies. N20 is a lesser item of the second report.

**What is new.** The two values also meet inside OSD-245. For the 20 basal rows, `Factor Value[Duration]` is `0` in `s_OSD-245.txt` and `1 day` in the run sheet `GLDS-245_rna_seq_bulkRNASeq_v2_runsheet.csv`. The 39 other rows agree.

**What NASA could check.** One value for both files.

### R2-060 (OSD-37)

**What was sent.** The nine ground rows of OSD-147 have the environment `ISS`. The limits of R2-060 mention that the same occurs in OSD-37, where all 28 ground rows have `ISS-US Laboratory`.

**What is new.** In OSD-37 the protocol text gives another environment. `Parameter Value[growth environment]` is `ISS-US Laboratory` in all 28 ground rows of `s_OSD-37.txt`, as in the 28 flight rows. The text says that the ground samples "were transferred to the ISS Environmental Simulator (ISSES) for the period that the flight samples were grown on board the ISS". R2-060 already says that both can be true if the field describes the mission and not the sample.

**What NASA could check.** The growth environment of the 28 ground rows.
