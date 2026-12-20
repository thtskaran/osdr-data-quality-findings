# Corrections to the first report

Five statements in the first report were wrong or too strong as written; six more omitted a definition (scale, gene set, count table or filter setting) that is needed to reproduce the number. This file gives each one: the sentence as sent, the corrected sentence, the reason, and the effect on the finding. The report [OSDR-findings-verification-report.pdf](OSDR-findings-verification-report.pdf) is unchanged; the same corrections are in section 7 of the second report ([OSDR-further-findings-report.pdf](OSDR-further-findings-report.pdf)).

## How the re-test was done

On 19 December 2026 (UTC) each of the 42 findings was re-derived from scratch from NASA's current files, and NASA's live record was compared with our copy of 17 December; nothing had changed. Where the re-test's number differed from the report's, a third derivation, with its settings written before it ran, traced the difference to its cause.

**Totals.** 32 findings stand exactly as written; 9 needed a number or phrase corrected; 1 (first report B2: it named five samples; at least eight are affected); none falls. NASA had corrected none of the 42. 11 findings carry a corrected sentence below: those 10 and first report A8, to which the adjudication of the differences added a clarification (the metric and the count set behind its quoted agreement figure are now named). The settings and scripts are in [first-report-retest/](first-report-retest/).

## Five statements that were wrong or too strong

### First report B2: Five liver samples carry skeletal muscle (OSD-379)

**1. Title**

- As sent: “Five liver samples carry skeletal muscle”
- Corrected: “At least eight liver samples carry skeletal muscle, five of them at about 10% or more.”
- Why they differ: 'Five' is the number of samples at about 10% by one measure, the estimated fraction of the library that is muscle. The table below gives every count with its measure: by that estimate 8 samples reach 5% or more; by the share of counted reads in 12 muscle genes 8 reach 0.5% (the same eight); by raw Acta1 count 17 exceed 10,000. The report gave one cut and it read as the whole set.

**2. Sample list**

- As sent: (nothing; this is an addition)
- Corrected: “Add VI16 and BI16 (about 8 to 10%) and BL16 (about 5%).”
- Why they differ: They fall under the same ranking and the report listed only the top five.

**3. Reference range**

- As sent: “against 0 to 10 in a typical liver sample”
- Corrected: “against a median of 8 in the study.”
- Why they differ: '0 to 10' (raw Acta1 counts) is true of the median (8; 78 of 141 samples are at or below 10) but not of the middle half of the samples (75th percentile 237).

**4. Correction requested**

- As sent: “Quality flag on the five samples”
- Corrected: “Quality flag on the eight.”
- Why they differ: Follows from the larger set.

**Counts of the OSD-379 samples, each with its measure**

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 1% or more | 6 of 141 | GL5, FI17, VL1, VI14, FI16, VI16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 0.5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 0.1% or more | 19 of 141 | the 8 above and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8, VL20, VI17 (more than 12 names: the 8 with the largest shares are listed under 0.5%) |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | about 10% (9.8% or more) | 5 of 141 | GL5, FI17, VL1, VI14, FI16 |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | 5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | 1% or more | about 20 of 141 | not listed (more than 12) |
| Raw Acta1 count in the RSEM unnormalised count table | above 10,000 | 17 of 141 | the 8 samples at 0.5% or more and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8 (more than 12 names) |

**Effect on the finding:** The five samples named in the first report stand, and at least three more (VI16, BI16 and BL16) belong with them. The set is larger than the report said.

### First report B3: Four samples from the tissue-preservation studies carry another organ (OSD-236, also OSD-273 and OSD-274)

**1. Addition to the description of the finding**

- As sent: (nothing; this is an addition)
- Corrected: “Add: In OSD-236, M2 is the extreme of a tail: M27, M15, M8, M21 and M18 read albumin at 129,000 to 273,000, against a median of 2,854.”
- Why they differ: The report presented four samples as the full set. OSD-236 has further liver-rich samples; how many depends on the threshold (albumin raw count above 150,000 adds M27, M15 and M8; above 100,000 also M21 and M18).

**Effect on the finding:** The sample named, M2, stands. The number four is a lower bound, because OSD-236 has further liver-rich samples.

### First report A9: A results table was computed on a different set of samples from the count table it is published with (OSD-246)

**1. Correction requested**

- As sent: “Regenerate the differential-expression table from the same 43 samples as the counts, or replace the counts, variance-stabilised table and sample table with the 44-sample run; state which sample set each file used.”
- Corrected: “Regenerate the differential-expression table from the same 43 samples as the normalised counts, or replace the normalised counts, variance-stabilised table and sample table with the 44-sample run; state which sample set each file used. The unnormalised RSEM counts of both versions, the STAR counts and the QC table already hold 44.”
- Why they differ: 'Counts' was too wide. The 43-sample files are the normalised counts, the variance-stabilised table (both versions), the main differential-expression table and the sample table. The 44-sample files are the rRNA-removed differential-expression table and both unnormalised RSEM count tables, the STAR table and the QC table.

**2. Description (addition)**

- As sent: (nothing; this is an addition)
- Corrected: “In the main version too, the unnormalised counts (44 samples) hold sample F7 and the differential-expression and normalised tables (43) do not.”
- Why they differ: Stated for the rRNA-removed version only in the report.

**Effect on the finding:** The finding stands. The files to regenerate are the normalised counts, the variance-stabilised table and the sample table; the unnormalised counts of both versions already hold 44 samples.

### First report A1: Six sample labels are crossed, so flight versus ground compares leaves with roots (OSD-217)

**1. Confidence line**

- As sent: “Which leaf libraries are flight and which ground: about 85 to 90%.”
- Corrected: “Flight or ground status of the six relabelled libraries, root and leaf: probable, not established. The GEO title and the GEO source name of each of these six libraries both give the opposite of our proposal; only the authors' own column labels in their deposited tables give our values. Our proposal is the only assignment that keeps three libraries per group, as the paper describes, and leaves unchanged the six libraries whose GEO fields agree with each other. In the expression data the two groups of leaf libraries differ clearly; the two groups of root libraries differ little, so for the roots the proposal rests on the design and the authors' labels alone.”
- Why they differ: The report restricted the open question to the leaf libraries. The root half of the proposal is the weaker one: the leaf trios split clearly in expression (125 against 41 genes; clustering exact), the root trios weakly (63 against 34 genes, none at q below 0.05; clustering does not separate them).

**2. Still to be confirmed by others**

- As sent: “Which of the six leaf libraries are flight and which are ground”
- Corrected: “Which of the six leaf libraries and which of the six root libraries are flight and which ground (the organ of every library is established).”
- Why they differ: As above.

**3. Number of independent lines for the organ call**

- As sent: “Organ of each library: certain (four independent lines of evidence: the reads, NASA's counts, the authors' own tables and GEO's material-type field).”
- Corrected: “Organ of each library: certain (three independent lines of evidence: the reads, NASA's counts and the authors' own tables). GEO's material-type field agrees, but it is not independent evidence: the sister bisulfite series of the same study (GSE95594) carries the same titles and the same material types in the same positions, and there the reads follow the titles.”
- Why they differ: The material-type field was counted as independent. It is a template: in the sister series the field is wrong while the reads follow the titles.

**4. Fields to change**

- As sent: “set organ to root and Spaceflight to Space Flight, in the fields Organism Part, Material Type and Spaceflight; rename the samples and their per-sample files accordingly.”
- Corrected: “... in the fields Organism Part, Material Type, Spaceflight, growth environment (ISS for flight, ISSES for ground) and Sample name notes; rename the samples and their per-sample files accordingly.”
- Why they differ: NASA's s_OSD-217.txt carries flight status also in Parameter Value[growth environment] and Comment[Sample name notes]; the request named three fields only.

**5. Request to the depositing laboratory**

- As sent: “The depositing laboratory to correct the six GEO titles (series GSE95586).”
- Corrected: “The depositing laboratory to confirm the six libraries' identity and, if confirmed, to correct their GEO titles and source names (series GSE95586).”
- Why they differ: The GEO source names carry the flight status too; the correction should follow the laboratory's confirmation.

**6. Correlation of libraries of the same organ**

- As sent: “Across all expressed genes (mean normalised count above 20), libraries of the same true organ correlate at 0.96 or more and libraries of different organs at 0.58 or less.”
- Corrected: “Across all expressed genes (mean normalised count above 20; 20,162 genes), every pair of libraries of the same true organ correlates more closely than any pair of libraries of different organs: 0.96 or more against 0.58 or less on the log scale (Pearson correlation of log2 of the normalised count plus 1), and 0.87 or more against 0.42 or less on the linear scale.”
- Why they differ: The scale was not stated. The figures were computed on the log2(x+1) scale; on the linear scale they are 0.87 and 0.42, and for a rank correlation 0.97 and 0.71. The gap between the two kinds of pair holds on all three scales.

**7. Authors' columns against NASA's columns**

- As sent: “match NASA's root_FLT columns at a correlation of 0.985 to 0.986”
- Corrected: “Over the 651 genes of those tables that NASA's count table also holds, each of their per-sample columns X02, X04 and X06 ("GC LEAF") correlates best with one of NASA's root_FLT columns, and each of X07, X09 and X11 ("FT ROOT") with one of NASA's leaf_GC columns. This holds for every scale and correlation type we tried. The values run from 0.87 to 0.99 depending on the method (0.984 to 0.986 when each gene is first centred on its mean over the twelve libraries). Against NASA's libraries of the other organ the correlation is 0.24 or less. Against NASA's other group of the same organ the margin is clear for the leaf libraries (0.03 to 0.41) and small for the root libraries (0.01 to 0.10).”
- Why they differ: The sent figures come from a correlation of gene-centred log2 values, which the sentence does not mention. Without centring the values are 0.87 to 0.93 on the log scale and 0.94 to 0.98 on the linear scale.

**Effect on the finding:** What NASA's table compares does not change: both flight-versus-ground comparisons are root against leaf whatever the flight status. The flight-status change we propose is a proposal for both organs, and for the root libraries it rests only on the design of the study and the authors' own labels. The organ of each library stands on three independent lines.

### First report A5: One muscle sample contains no muscle, and its presence changes every comparison in the study (OSD-576)

**1. Effect on gene counts**

- As sent: “Excluding V1 adds a net 1,500 to 2,150 significant genes, including 2,154 in flight versus ground, which does not involve V1's group; 376 to 443 genes are lost in the two comparisons with the vivarium group.”
- Corrected: “Excluding V1 adds a net 2,154 significant genes in flight versus ground, which does not involve V1's group, and 2,061 and 1,535 in the two comparisons with the vivarium group; 443 and 376 genes are lost in those two.”
- Why they differ: The range was rounded and its own top member (2,154) was not: 2,150 is below 2,154. The exact net gains are 1,535, 2,061 and 2,154. Other settings (spike-in rows kept, significance filter, count-sum threshold) span 1,535 to 2,172.

**2. Y-gene level**

- As sent: “present, at roughly half the male level”
- Corrected: “present; the sum of four Y genes (Ddx3y, Kdm5d, Eif2s3y, Uty) is 0.45 of the other samples' median.”
- Why they differ: The gene set was not stated. With three genes the ratio is 0.42; per gene it runs from 0.23 to 1.41.

**Effect on the finding:** The finding stands. The net gains are 2,154, 2,061 and 1,535 genes; other settings move them by up to about 100.

## Six statements that omitted a definition

The figures reproduce under the settings that were used; the sentence did not say which scale, gene set, count table or filter setting that was.

### First report A3: Ten thymus samples contain little thymus (OSD-244)

**1. Gene counts**

- As sent: “gives 5,573 with all samples, 258 without the two most affected flight samples, and 22 to 51 without all four depleted flight samples.”
- Corrected: “gives 5,573 with all 54 samples in NASA's analysis, 258 without the two most affected flight samples (364 to about 1,260 with other filter settings), and 22 to 51 without all four depleted flight samples.”
- Why they differ: Settings were not stated. The report's figures use NASA's own gene set (36,159 genes, no spike-in rows) and a significance cut of 0.1 in the independent filter. With the 92 spike-in rows kept the figures are 5,621 and 364; with a cut of 0.05 they are 5,748 and 1,149 (spike-ins dropped) or 5,786 and 1,201 (kept). 'All samples' means the 54 libraries in NASA's analysis table.

**2. Effect line**

- As sent: “5,027 significant genes fall to between 22 and 258 without the affected samples”
- Corrected: “5,027 significant genes fall to a few hundred or fewer (258 in our run; up to about 1,260 with other settings).”
- Why they differ: The effect line compared NASA's 5,027 with our reproduction's 258; our reproduction gives 5,573 for the same comparison, so the fall is by about 95%, not from 5,027.

**3. Number of libraries**

- As sent: “OSD-244 (thymus, Rodent Research 6, 57 libraries)”
- Corrected: “OSD-244 (thymus, Rodent Research 6, 57 libraries; 54 in NASA's analysis).”
- Why they differ: The count table and the sample table hold 57; NASA's differential-expression table holds 54. None of the ten affected samples is among the three left out.

**Effect on the finding:** The finding stands. Removing the two most affected flight samples lowers the count of significant genes by 78% to 95% under the five settings listed in first-report-retest/adjudication-numbers/ (the smallest fall is from 5,769 to 1,261, the largest from 5,573 to 258); removing all four depleted flight samples lowers it to between 22 and 51, a fall of about 99%.

### First report A4: Three flight thymus samples carry muscle and heart tissue (OSD-515)

**1. Gene counts**

- As sent: “gives 4,123 with all samples and 368 without F7, F8 and F9”
- Corrected: “gives 4,123 with all 25 analysed samples and 368 without F7, F8 and F9 (365 to 430 with other settings).”
- Why they differ: Settings were not stated. 368 follows NASA's gene set without spike-in rows and a significance cut of 0.1 (365 at 0.05); with spike-in rows kept 422 and 428 result, and the all-sample count is 4,204 instead of 4,123.

**2. Number of libraries**

- As sent: “OSD-515 (thymus, Rodent Research 23, 30 libraries)”
- Corrected: “OSD-515 (thymus, Rodent Research 23, 30 libraries; 25 in NASA's analysis).”
- Why they differ: The count table and the sample table hold 30 libraries from 27 animals; NASA's analysis uses 25 (technical replicates and F2 are not in its table).

**Effect on the finding:** The finding stands: removing F7, F8 and F9 lowers the count of significant genes to between 365 and 430 under each of the settings listed in first-report-retest/adjudication-numbers/.

### First report A8: Recovery-period results of the crew blood study have their direction reversed (OSD-569)

**1. Agreement figures**

- As sent: “the agreement with the stated direction is about −0.9 in the five recovery sheets and +0.83 to +0.97 in the others.”
- Corrected: “the Spearman correlation between the pipeline fold-change column and the direction recomputed from the salmon count columns is −0.89 to −0.96 in the five recovery sheets and +0.83 to +0.97 in the others (from the featureCounts columns: −0.78 to −0.91 and +0.73 to +0.90).”
- Why they differ: The metric and the count set were not stated. The report's figures are Spearman correlations of the sheet's pipeline log2 fold change against the log2 ratio of the salmon count columns (+0.834 to +0.965 for the others, reproduced). Another count set (featureCounts) gives +0.73 to +0.90 for the others.

**Effect on the finding:** The finding stands: the direction of the five recovery sheets is reversed under each count set and each metric listed in first-report-retest/adjudication-numbers/.

### First report A10: The run sheet assigns raw files to the wrong samples (OSD-719)

**1. Y-gene expression**

- As sent: “express Y genes at 120 and 95”
- Corrected: “express four Y genes (Ddx3y, Kdm5d, Eif2s3y, Uty) at a summed 120 and 95 per million.”
- Why they differ: The gene set was not stated.

**2. Variation of read length**

- As sent: “(38.9 to 45.8; spread 4%)”
- Corrected: “(38.9 to 45.8; coefficient of variation 4%)”
- Why they differ: 'Spread' was not defined. The figures are coefficients of variation with the population standard deviation (4.2% and 25.2%); range over mean would give 16% and 87%.

**Effect on the finding:** The finding stands; the corrections state which genes and which measure of variation the figures use.

### First report C1: Tag numbers and body weights are attached to the wrong animals (OSD-665)

**1. Agreement with the reference study**

- As sent: “Agreement with the reference study OSD-463: 2 of 27 animals in OSD-665”
- Corrected: “Agreement with the reference study OSD-463: 2 of 27 animals in OSD-665 (F1, and GC1 on its second row; 1 if only the first row of a repeated animal is counted).”
- Why they differ: OSD-665 has repeated rows for F1, GC1 and V1. The original count kept the last row per animal (F1 and GC1 agree: 2); keeping the first row gives 1 (F1 only). GC1's second row is the one that matches.

**Effect on the finding:** The finding stands; the corrected sentence says which row of a repeated animal is counted.

### First report D3: Identical samples in two studies with no cross-reference (OSD-218 and OSD-281)

**1. How identity was shown (table row)**

- As sent: “14 identical; 2 differ in about 2,200 genes”
- Corrected: “14 identical to the whole count; 2 differ in 1,700 to 2,400 genes, 75 to 83% of them by one count or less (NASA's STAR and RSEM count tables). The archive holds the same number of reads, run by run, for these two libraries in both studies.”
- Why they differ: The table was not named. The sent figures (14 identical; 2,193 and 2,336 genes) come from NASA's STAR count table. In the RSEM table 12 columns are identical as stored and two differ by 0.01 in 8 and 16 genes (identical after rounding to whole counts); the other two differ in 1,713 and 2,352 genes.

**Effect on the finding:** The finding stands: the 16 libraries are the same reads in both studies.

## Not changed

Stood as written in the re-test, with no correction: A2, A6, A7, B1, B4, B5, B6, C2 to C15, D1, D2, E1, E2 and F1 to F6 (31 findings); A8, the thirty-second, also stood in the re-test apart from the clarification above. For A1 the third derivation supported these statements of the report: where the error entered (original deposit, copied by NASA); which libraries of OSD-217 are of which organ; the four comparisons in NASA's table for OSD-217 and what each compares in fact (15,324 / 15,193 / 140 / 3,487 genes); the Rubisco log2 fold change of +7.354 in NASA's root flight comparison.

## What the re-test could not test

Several statements were not re-tested, and are neither confirmed nor withdrawn by the re-test: the dose claims of A2 (the 20 arrays, the reconstruction and the classifier accuracy); the raw-read classification of the 48 read files of A1; the mixture-model validation of A3 and A4 and their rank correlations (0.89, 0.96, 0.57); the m6A workbook figures of A8; the expression-similarity test of C1; the depositor workbook of C6; the mission fields of OSD-26 and OSD-193 (C12); the light schedule of C14; the raw-file checksums for OSD-55/128, 56/129, 147/205 and 14/15 (D3); the figures '19 of 49' and 'truncated responses' of E1; '29,038 of 29,062' of F1; the 421 result tables and the 237-sample controls of the screen of NASA's own processing; and the header figures '17 to 38 of 3,365'.
