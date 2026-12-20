# Ranking by consequence and suggested work packages

Ordered by what a person using the per-animal table (or NASA's processed tables) would get wrong if the candidate is true. Nothing here says a candidate is true. `register.csv` holds the full entries; the `tier` and `package` columns repeat this page.

Tier 1: could change a scientific result (a flight/ground or cohort group label, an animal identity, or a comparison NASA computed on mixed groups). Tier 2: a wrong or misleading value with narrower reach (dates used for timing, weights, identifiers, minor tissue admixture, sister-study conflicts). Tier 3: protocol text against table, format, cosmetic or missing fields.


## Tier 1

| rank | id | studies | kind | why it matters | first look | package |
|---|---|---|---|---|---|---|
| 1 | N53 | OSD-561; OSD-562 | group label | seven samples in two brain studies sit in the wrong euthanasia-location group, and that factor defines NASA's comparison groups | YES | 3 |
| 2 | N57 | OSD-561; OSD-580; OSD-771 | file content | NASA's RRRM-2 contrasts appear to pool ISS-T and live-return controls into one 'Ground Control & On Earth' group | YES for the structure | 3 |
| 3 | N12 | OSD-702 | group label | flight and ground labels contradict the animal tag for 8 of 20 tendon rows (M24 wholly) | YES | 1 |
| 4 | N01 | OSD-532 | group label | a flown animal recorded as '1G on Earth' in the plasma study | YES | 1 |
| 5 | N04 | OSD-289 (thymus; sister OSD-238, 239, 686) | animal identity | one tag appears twice with different gravity groups; one thymus sample has no animal | YES | 1 |
| 6 | N33 | OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248 | date | RR-6 ISS-T ground arm dated three days before flight in all six studies; underlies the largest flight-ground gap of the clock project, cause unknown | YES | 2 |

## Tier 2

| rank | id | studies | kind | why it matters | first look | package |
|---|---|---|---|---|---|---|
| 1 | N28 | OSD-244 (siblings OSD-243, 245, 246, 247, 248) | date | Basal thymus samples dated five weeks after euthanasia; a time-of-death analysis would misplace them | YES | 2 |
| 2 | N34 | OSD-254 (sister OSD-253) | date | Five skin samples dated two days late; day-level timing and order wrong for a flight group | YES | 2 |
| 3 | N35 | OSD-254 (sister OSD-253) | date | Skin dissection dates impossible (dissection after the 2019 return or 2021); the dissection date is RR-7's only per-animal order information | YES | 2 |
| 4 | N38 | OSD-379; OSD-511 | date | Three animals' mammary samples may be two days later than their livers; per-animal timing for RR-8 flight LAR hinges on it | YES | 2 |
| 5 | N31 | OSD-244; OSD-245; OSD-246; OSD-247 | date | Dissection date is the only per-animal ordering information for the carcass groups; wrong dates distort order-based timing analysis | YES | 2 |
| 6 | N17 | OSD-270 | date | Dissection date is the only order information for RR-3; wrong date for 3 animals' heart samples shifts them by 2-3 days | YES | 1 |
| 7 | N25 | OSD-240; OSD-241 | identifier | RFID is the identity key between the two skin studies; one animal's key is ambiguous | YES | 2 |
| 8 | N36 | OSD-253 | identifier | RFID-based identity matching across studies ambiguous for two rerun animals | YES | 2 |
| 9 | N65 | OSD-759 | sex | One control optic-nerve sample may not be one animal's RNA | YES for the record side | 1 |
| 10 | N52 | OSD-515; OSD-512 (other RR-23 studies) | tissue | Thymus and adrenal samples with some foreign tissue enter flight-versus-ground comparisons; effect small per sample | YES for existence | 3 |
| 11 | N07 | OSD-289 | group label | Someone grouping by sample name would pool vivarium animals with habitat ground controls | YES | 1 |
| 12 | N14 | OSD-397; OSD-419; OSD-164 | protocol text | Runs of the text assume matched kill times; the dated field says four days apart (relevant to any time-of-day comparison) | PARTLY | 1 |
| 13 | N11 | OSD-758; OSD-759 | protocol text | Hours between return and kill for MHU-8 flight animals not derivable from the record | YES | 1 |
| 14 | N16 | OSD-270; OSD-352 (siblings OSD-137, 161, 162) | numeric value | Three ground animals carry a baseline animal's weight in two studies; weight-normalised analyses of heart/brain would be off | YES | 1 |
| 15 | N30 | OSD-246 (siblings OSD-243, 244, 245, 247, 248) | numeric value | Two spleen samples carry another weight; weight-normalised analyses of spleen are affected for two animals | YES | 2 |
| 16 | N21 | OSD-270 | file content | Software reading the run sheet gets wrong animal names (processing pipelines key on this sheet) | YES | 1 |
| 17 | N61 | OSD-74; OSD-117 (and two further dose columns) | numeric value | A reader or program taking the numbers without units mis-scales doses by 100x within one study | YES | 3 |
| 18 | N58 | OSD-235; OSD-236 (and OSD-272, 273, 274) | file content | Anyone using the deposited tables to check the published preservation effect gets numbers an order of magnitude different | NOT CHECKABLE in a few minutes | 3 |
| 19 | N66 | OSD-480 | other | Gravity level is aliased with run and seedling age (5 vs 6 days); a mislabelled or unreported run changes whether the 0.29-0.526 g expression 'jump' is real | YES for the record side | 3 |
| 20 | N70 | OSD-48 | tissue | Image-based phenotype of the two on-orbit-dissected flight animals may include another tissue | FILE NOT FOUND LOCALLY | 1 |

## Tier 3

| rank | id | studies | kind | why it matters | first look | package |
|---|---|---|---|---|---|---|
| 1 | N02 | OSD-714 | date | Cosmetic for expression work; misleads anyone computing duration or timing of the ground controls | YES | 1 |
| 2 | N03 | OSD-289; OSD-714 | date | Control timing unknowable from the record; no expression consequence | YES | 1 |
| 3 | N05 | OSD-238; OSD-239 | numeric value | Trivial; one of two weights is wrong for one animal | YES | 1 |
| 4 | N06 | OSD-238; OSD-239; OSD-289; OSD-686 | date | Ground timing of MHU-2 cannot be reconstructed from the record; matters for any time-of-day or delay analysis | PARTLY | 1 |
| 5 | N08 | OSD-238; OSD-239; OSD-686 | protocol text | Age of MHU-2 mice ambiguous for anyone using age as a covariate | YES | 1 |
| 6 | N09 | OSD-758; OSD-759 | date | One ground-control animal has a date three days off (matters for day-level delay analysis only) | YES | 1 |
| 7 | N10 | OSD-758; OSD-759; OSD-1003 | group label | A gravity-axis analysis would treat 0.66 and 0.67 as different levels across sister studies | YES | 1 |
| 8 | N13 | OSD-48 | sample identity | Pool rows are not in count tables; misleads only runs of the sample table about which cohort a pool is | PARTLY | 1 |
| 9 | N15 | OSD-47 | date | A user taking Completion Date as euthanasia date gets wrong dates for every group | YES | 1 |
| 10 | N18 | OSD-162 | numeric value | Duration of ground controls overstated by 2-3 days in one study | YES | 1 |
| 11 | N19 | OSD-137; OSD-163; OSD-161 | date | One-day error for one animal | YES | 1 |
| 12 | N20 | OSD-163 (RR-3); OSD-245 vs five sister studies (RR-6) | numeric value | Cosmetic; basal animals appear to have different exposure durations across sister studies | PARTLY | 1 |
| 13 | N22 | OSD-270 | other | Cosmetic; habitat field cannot discriminate flight from ground | YES | 1 |
| 14 | N23 | OSD-137 | protocol text | Runs of the text think basal tissue is fresh; it was carcass tissue | PARTLY | 1 |
| 15 | N24 | OSD-240 | date | Return timeline for RR-5 live-return animals misstated by one month in one study | YES | 2 |
| 16 | N26 | OSD-240; OSD-241 | identifier | Identifier matching by RFID breaks for three animals | YES | 2 |
| 17 | N27 | OSD-240; OSD-241; OSD-401 | protocol text | Age covariate uncertain by 2 weeks | YES | 2 |
| 18 | N29 | OSD-243 | date | Reader would take the first day as every animal's kill date | YES | 2 |
| 19 | N32 | OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248 | protocol text | Age covariate uncertain by 4 weeks | YES | 2 |
| 20 | N37 | OSD-253; OSD-254 | protocol text | Runs of the text think tissue was fresh-dissected at kill time | YES | 2 |
| 21 | N39 | OSD-379; OSD-511 | numeric value | Trivial | YES | 2 |
| 22 | N40 | OSD-379 | date | Day-level control timing for RR-8 ISS-T ground is a group start rather than per-animal | YES | 2 |
| 23 | N41 | OSD-793; OSD-904 to OSD-933 (28 RRRM-1 studies; OSD-905 read) | group label | Misleading field for anyone computing recovery time: ground controls appear to have a landing | YES | 2 |
| 24 | N42 | OSD-242 (siblings OSD-420, OSD-421) | numeric value | Trivial | YES | 2 |
| 25 | N43 | OSD-242; OSD-420; OSD-421 | protocol text | Misdates the flight dissection by one year | YES | 2 |
| 26 | N44 | OSD-242 | date | One liver sample's kill date three to four days wrong | YES | 2 |
| 27 | N45 | OSD-242; OSD-420; OSD-421 | date | Per-animal dates absent; a group date is shown as an animal date | YES | 2 |
| 28 | N46 | OSD-242; OSD-478; OSD-583 | identifier | RFID matching misses these animals | YES | 2 |
| 29 | N47 | OSD-612 | other | The only kill-clock-time field in the repository can be misread by 5 h; not an error in the strict sense | YES | 3 |
| 30 | N48 | OSD-612 (sister OSD-563, 564, 462) | file content | A row that appears to be data is not; counts of animals per group differ between text, table and counts | YES | 3 |
| 31 | N49 | OSD-462 | file content | Library batch and assay metadata missing for six animals' UPX libraries | YES | 3 |
| 32 | N50 | OSD-563; OSD-564; OSD-612 vs OSD-899; OSD-900 | numeric value | Age covariate wrong by one week for 15 ground samples in three studies | YES | 3 |
| 33 | N51 | OSD-900; OSD-612; OSD-462; others of RR-10 | other | Breaks automatic matching; no value is wrong | YES | 3 |
| 34 | N54 | OSD-613 (sister OSD-580, OSD-771) | numeric value | Flight duration understated by up to 3 days for some animals; matters for dose-response by duration | YES | 3 |
| 35 | N55 | OSD-771 (siblings OSD-561, 562, 580) | protocol text | Duration of the live-return exposure misread (3 vs 32 days) from text; field differs by one day | YES | 3 |
| 36 | N56 | OSD-771 (and OSD-580, 561, 562, 613) | protocol text | Flight length misstated by two days | YES | 3 |
| 37 | N59 | OSD-273 (siblings OSD-272, 274) | protocol text | The per-animal timing needed to test time-of-day confounding is missing though the text says it exists | YES | 3 |
| 38 | N60 | OSD-273 | identifier | Case-sensitive grouping drops one sample from its group | YES | 3 |
| 39 | N62 | OSD-95; OSD-225 | numeric value | Unit-blind pooling of dose columns mixes drug and radiation doses | YES | 3 |
| 40 | N63 | OSD-97; OSD-131; OSD-158; OSD-232; OSD-161; and OSD-98, 102, 103, 105 | other | Organism filters on the web service drop these samples | PARTLY | 3 |
| 41 | N64 | OSD-374 | file content | n is half of what the sample table suggests; pooled samples cannot be treated as independent replicates | YES | 3 |
| 42 | N67 | OSD-480 | protocol text | Seedling age and library count misread; eight sample rows have no raw reads | YES | 3 |
| 43 | N68 | OSD-223 | group label | Gravity-dose analyses see one level where the experiment had three | YES | 3 |
| 44 | N69 | OSD-65 | date | Samples cannot be assigned to the two sampling sessions from the record | YES | 3 |
| 45 | N71 | NASA Environmental Data Application (EDA) API, mission RR-7 telemetry | other | Anyone averaging telemetry from the API double-counts half of the rows; some missions return nothing | NOT CHECKABLE locally | 3 |

## Three work packages

Grouped so that the studies in a package are mostly its own. Sizes are 25, 23 and 23 candidates. Package 3 is the loosest (it collects RR-10, RR-23, RRRM-2, the ground preservation studies and cross-study items), so it can be split in two if one check is faster: 3a = N47-N57 (RR-10, RR-23, RRRM-2), 3b = N58-N64, N66-N69, N71 (preservation, cross-study, plant, others).


### Package 1: JAXA missions (MHU-1, 2, 8), RR-1 and RR-3

- Candidates (25): N01, N02, N03, N04, N05, N06, N07, N08, N09, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, N21, N22, N23, N65, N70
- Tier 1/2/3 counts: 3 / 8 / 14
- Studies touched: OSD-47, OSD-48, OSD-137, OSD-161, OSD-162, OSD-163, OSD-164, OSD-238, OSD-239, OSD-245, OSD-270, OSD-289, OSD-352, OSD-397, OSD-419, OSD-532, OSD-686, OSD-702, OSD-714, OSD-758, OSD-759, OSD-1003
- Checkable from local files alone: 23 of 25; the rest need a paper, raw reads, an image or the live NASA service (first-look column of the register says which).

### Package 2: RR-5, RR-6, RR-7, RR-8, RR-9 (skin, thymus, liver, spleen, colon, lung, kidney, mammary, retina)

- Candidates (23): N24, N25, N26, N27, N28, N29, N30, N31, N32, N33, N34, N35, N36, N37, N38, N39, N40, N41, N42, N43, N44, N45, N46
- Tier 1/2/3 counts: 1 / 8 / 14
- Studies touched: OSD-240, OSD-241, OSD-242, OSD-243, OSD-244, OSD-245, OSD-246, OSD-247, OSD-248, OSD-253, OSD-254, OSD-379, OSD-401, OSD-420, OSD-421, OSD-478, OSD-511, OSD-583, OSD-793, OSD-904, OSD-905, OSD-933
- Checkable from local files alone: 23 of 23; the rest need a paper, raw reads, an image or the live NASA service (first-look column of the register says which).

### Package 3: RR-10, RR-23, RRRM-2, ground preservation studies, cross-study tables, plant records, other

- Candidates (23): N47, N48, N49, N50, N51, N52, N53, N54, N55, N56, N57, N58, N59, N60, N61, N62, N63, N64, N66, N67, N68, N69, N71
- Tier 1/2/3 counts: 2 / 4 / 17
- Studies touched: OSD-65, OSD-74, OSD-95, OSD-97, OSD-98, OSD-117, OSD-131, OSD-158, OSD-161, OSD-223, OSD-225, OSD-232, OSD-235, OSD-236, OSD-272, OSD-273, OSD-374, OSD-462, OSD-480, OSD-512, OSD-515, OSD-561, OSD-562, OSD-563, OSD-564, OSD-580, OSD-612, OSD-613, OSD-771, OSD-899, OSD-900
- Checkable from local files alone: 19 of 23; the rest need a paper, raw reads, an image or the live NASA service (first-look column of the register says which).
