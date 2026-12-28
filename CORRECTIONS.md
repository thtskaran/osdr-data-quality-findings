# Corrections to both reports

The first part, dated 20 December 2026, corrects the first report. The last section, dated 28 December 2026, corrects both.

Five statements in the first report were wrong or too strong as written; six more omitted a definition (scale, gene set, count table or filter setting) that is needed to reproduce the number. This file gives each one: the sentence as sent, the corrected sentence, the reason, and the effect on the finding. The report [OSDR-findings-verification-report.pdf](OSDR-findings-verification-report.pdf) is unchanged; the same corrections are in section 7 of the second report ([OSDR-further-findings-report.pdf](OSDR-further-findings-report.pdf)).

**Added on 28 December 2026:** corrections to both reports, in the last section of this file. They replace the request of first report A9, make the wording of first report A3 and A4 more careful, and amend six requests of the second report.

## How the re-test was done

On 19 December 2026 (UTC) each of the 42 findings was re-derived from scratch from NASA's current files, and NASA's live record was compared with our copy of NASA's files; nothing had changed. Where the re-test's number differed from the report's, a third derivation, with its settings written before it ran, traced the difference to its cause.

**Totals.** 32 findings stand exactly as written; 9 needed a number or phrase corrected; 1 (first report B2: it named five samples; at least eight are affected); none falls. NASA had corrected none of the 42. 11 findings carry a corrected sentence below: those 10 and first report A8, to which the adjudication of the differences added a clarification (the metric and the count set behind its quoted agreement figure are now named). The settings and scripts are in [first-report-retest/](first-report-retest/).

## Five statements that were wrong or too strong

### First report B2: Five liver samples carry skeletal muscle (OSD-379)

**1. Title**

- As sent: “Five liver samples carry skeletal muscle”
- Corrected: “At least eight liver samples carry skeletal-muscle transcripts; the five named in the first report are among them.”
- Why they differ: 'Five' was one cut of one measure. By the share of counted reads in the 12 muscle genes (Acta1, Ckm, Myh1, Myh2, Myh4, Myl1, Mylpf, Tnnt3, Tnni2, Tnnc2, Actn3, Atp2a1), 6 samples are at 1% or more (the five named and VI16) and 8 at 0.5% or more (also BI16 and BL16); by raw Acta1 count 17 exceed 10,000. The table below gives each count with its measure.

**2. Muscle fractions**

- As sent: “(about 40% muscle)”
- Corrected: “This percentage, and the '(about 6 to 18%)' printed for the other four samples, were our estimates of the fraction of each library that is muscle. They depend on the reference muscle profile used, as the first report's confidence line said, and we have not recomputed them; please do not rely on them. What can be recomputed from NASA's count table is the share of counted reads in the 12 muscle genes (Acta1, Ckm, Myh1, Myh2, Myh4, Myl1, Mylpf, Tnnt3, Tnni2, Tnnc2, Actn3, Atp2a1): GL5 5.22%, FI17 2.02%, FI16 1.17%, VI14 1.33%, VL1 1.60%.”
- Why they differ: An estimate was printed beside counts without its method.

**3. Sample list**

- As sent: (nothing; this is an addition)
- Corrected: “Add VI16 (1.04% of counted reads), BI16 (0.93%) and BL16 (0.55%).”
- Why they differ: They fall under the same ranking and the report listed only the top five.

**4. Reference range**

- As sent: “against 0 to 10 in a typical liver sample”
- Corrected: “against a median of 8 in the study.”
- Why they differ: '0 to 10' (raw Acta1 counts) is true of the median (8; 78 of 141 samples are at or below 10) but not of the middle half of the samples (75th percentile 237).

**5. Correction requested**

- As sent: “Quality flag on the five samples”
- Corrected: “Quality flag on the eight.”
- Why they differ: Follows from the larger set.

**Counts of the OSD-379 samples, each with its measure**

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 1% or more | 6 of 141 | GL5, FI17, VL1, VI14, FI16, VI16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 0.5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 0.1% or more | 19 of 141 | the 8 above and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8, VL20 and VI17 (the 11 more are listed under "Where") |
| Raw Acta1 count in the RSEM unnormalized count table | above 10,000 | 17 of 141 | the 8 samples at 0.5% or more and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8 (more than 12 names) |

**Effect on the finding:** The five samples named in the first report stand, and at least three more (VI16, BI16 and BL16) belong with them. The percentages of muscle printed in the first report were estimates and are withdrawn in favour of the shares of counted reads.

### First report B3: Four samples from the tissue-preservation studies carry another organ (OSD-236, also OSD-273 and OSD-274)

**1. Addition to the description of the finding**

- As sent: (nothing; this is an addition)
- Corrected: “Add: In OSD-236, M2 is the extreme of a tail: M27, M15, M8, M21 and M18 read albumin at 129,000 to 273,000, against a median of 2,854 in the other 62 samples (3,083 over all 63).”
- Why they differ: The report presented four samples as the full set. OSD-236 has further liver-rich samples; how many depends on the threshold (albumin raw count above 150,000 adds M27, M15 and M8; above 100,000 also M21 and M18).

**Effect on the finding:** The sample named, M2, stands. The number four is a lower bound, because OSD-236 has further liver-rich samples.

### First report A9: A results table was computed on a different set of samples from the count table it is published with (OSD-246)

**Note of 28 December 2026.** The request below, and the files it names, are replaced: see the last section of this file.

**1. Correction requested**

- As sent: “Regenerate the differential-expression table from the same 43 samples as the counts, or replace the counts, variance-stabilised table and sample table with the 44-sample run; state which sample set each file used.”
- Corrected: “Regenerate the differential-expression table from the same 43 samples as the normalized counts, or replace the normalized counts, variance-stabilised table and sample table with the 44-sample run; state which sample set each file used. The unnormalized RSEM counts of both versions, the STAR counts and the QC table already hold 44.”
- Why they differ: 'Counts' was too wide. The 43-sample files are the normalized counts, the variance-stabilised table (both versions), the main differential-expression table and the sample table. The 44-sample files are the rRNA-removed differential-expression table and both unnormalized RSEM count tables, the STAR table and the QC table.

**2. Description (addition)**

- As sent: (nothing; this is an addition)
- Corrected: “In the main version too, the unnormalized counts (44 samples) hold sample F7 and the differential-expression and normalized tables (43) do not.”
- Why they differ: Stated for the rRNA-removed version only in the report.

**Superseded on 28 December 2026:** the next sentence that names files to regenerate is withdrawn; the present request is in the last section.

**Effect on the finding:** The finding stands. The files to regenerate are the normalized counts, the variance-stabilised table and the sample table; the unnormalized counts of both versions already hold 44 samples.

### First report A1: Six sample labels are crossed, so flight versus ground compares leaves with roots (OSD-217)

**1. Confidence line**

- As sent: “Which leaf libraries are flight and which ground: about 85 to 90%.”
- Corrected: “Flight or ground status of the six relabelled libraries, root and leaf: probable, not established. The GEO title and the GEO source name of each of these six libraries both give the opposite of our proposal; only the authors' own column labels in their deposited tables give our values. Our proposal is the only assignment that keeps three libraries per group, as the paper describes, and leaves unchanged the six libraries whose GEO fields agree with each other. In the expression data the two proposed groups of leaf libraries separate exactly when the libraries are clustered, and they differ in more genes than any other division of the six leaf libraries into two groups of three, although only 1 gene passes a false-discovery-rate q value below 0.05; the two groups of root libraries differ little and do not separate on clustering, so for the roots the proposal rests on the design and the authors' labels alone.”
- Why they differ: The report restricted the open question to the leaf libraries. The root half of the proposal is the weaker one. In a two-sample t-test on log2 counts per million (genes above 1 count per million in at least three of the six libraries), the proposed leaf trios differ in 125 genes at p below 0.001, against at most 41 for any other division of the six leaf libraries into two groups of three, and clustering separates them exactly, but only 1 gene passes a false-discovery-rate q value below 0.05; the proposed root trios differ in 63 genes against at most 34, none at q below 0.05, and clustering does not separate them.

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
- Corrected: “... in the fields Organism Part, Material Type, Spaceflight, growth environment ('ISS' for flight, 'ISSES' for ground, as NASA's table writes them) and Sample name notes; rename the samples and their per-sample files accordingly; and in the RNA-sequencing assay table a_OSD-217_transcription-profiling_rna-sequencing-(rna-seq)_illumina.txt, column 'Derived Data File', change the rows Atha_Ws_root_FLT_Rep1 to Rep3 (GSM2516797 to GSM2516799), which now name 'GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx', to 'GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx', and the rows Atha_Ws_leaf_GC_Rep1 to Rep3 (GSM2516800 to GSM2516802), which now name 'GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx', to 'GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx'.”
- Why they differ: NASA's s_OSD-217.txt carries flight status also in Parameter Value[growth environment] and Comment[Sample name notes], and the RNA-sequencing assay table links each library to the authors' root or leaf workbook by NASA's organ label (column 'Derived Data File'); the request named three fields only.

**5. Request to the depositing laboratory**

- As sent: “The depositing laboratory to correct the six GEO titles (series GSE95586).”
- Corrected: “The depositing laboratory to confirm the six libraries' identity and, if confirmed, to correct their GEO titles and source names (series GSE95586).”
- Why they differ: The GEO source names carry the flight status too; the correction should follow the laboratory's confirmation.

**6. Correlation of libraries of the same organ**

- As sent: “Across all expressed genes (mean normalised count above 20), libraries of the same true organ correlate at 0.96 or more and libraries of different organs at 0.58 or less.”
- Corrected: “Across all expressed genes (mean normalized count above 20; 20,162 genes), every pair of libraries of the same true organ correlates more closely than any pair of libraries of different organs: 0.962 or more against 0.579 or less on the log scale (Pearson correlation of log2 of the normalized count plus 1), and 0.865 or more against 0.419 or less on the linear scale (Pearson correlation of the normalized counts).”
- Why they differ: The scale was not stated. The figures were computed on the scale of log2 of the count plus 1; on the linear scale the bounds are 0.865 and 0.419, and for a rank (Spearman) correlation 0.965 and 0.708. The gap between the two kinds of pair holds on all three scales.

**7. Authors' columns against NASA's columns**

- As sent: “their per-sample columns X02, X04 and X06 ("GC LEAF") match NASA's root_FLT columns at a correlation of 0.985 to 0.986, and X07, X09 and X11 match NASA's leaf_GC columns at 0.984 to 0.986.”
- Corrected: “Over the 651 genes of those tables that NASA's count table also holds, each of their per-sample columns X02, X04 and X06 ('GC LEAF') correlates best with one of NASA's root_FLT columns, and each of X07, X09 and X11 ('FT ROOT') with one of NASA's leaf_GC columns. This holds for every scale and correlation type we tried. The values run from 0.877 to 0.996 depending on the method (Pearson or Spearman correlation; linear or log2 scale; each gene centred on its mean or not; NASA's raw or normalized counts, as published or converted to counts per million). The sent figures, 0.985 to 0.986 for X02, X04 and X06 and 0.984 to 0.986 for X07, X09 and X11, are obtained exactly by this route: NASA's raw count table (GLDS-217_rna_seq_Unnormalized_Counts.csv) converted to counts per million (each library's counts divided by its total over all genes of the table and multiplied by one million); log2 of the value plus 1 taken for these and for the authors' per-sample values; each gene centred on its mean over the twelve libraries, separately in each table; and the Pearson correlation computed over the 651 shared genes. On log2 of the count plus 1 of NASA's tables as published, without the conversion to counts per million, the same gene-centred Pearson correlation gives 0.948 to 0.959 with the raw count table (651 genes) and 0.951 to 0.964 with the normalized count table (649 genes). Against NASA's libraries of the other organ the correlation is 0.24 or less. Against NASA's other group of the same organ the margin is clear for the leaf libraries (0.03 to 0.41) and small for the root libraries (0.01 to 0.10).”
- Why they differ: The sent figures come from a Pearson correlation of gene-centred log2 values of counts per million, which the sentence does not mention. Without centring, the values are 0.877 to 0.928 on the log2 scale (Pearson or Spearman) and 0.937 to 0.983 on the linear scale (Pearson).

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
- Corrected: “gives 5,573 with all 54 samples in NASA's analysis, 258 without the two most affected flight samples (364 to about 1,260 with other filter settings), and 22 to 46 without all four depleted flight samples.”
- Why they differ: Settings were not stated. The report's figures use NASA's own gene set (36,159 genes, no spike-in rows) and a significance cut of 0.1 in the independent filter. With the 92 spike-in rows kept the figures are 5,621 and 364; with a cut of 0.05 they are 5,748 and 1,149 (spike-ins dropped) or 5,786 and 1,201 (kept). 'All samples' means the 54 libraries in NASA's analysis table. With the default settings of the software (all 36,756 genes kept, significance cut 0.05) the figures are 5,769 and 1,261. The upper figure of 51 printed in the first report belongs to a different exclusion (all ten affected samples removed; an evidence sheet of the first report) and was not re-run; under the settings listed in first-report-retest/adjudication-numbers/ the count without the four depleted flight samples is 22, 23, 46 and 46.

**2. Effect line**

- As sent: “5,027 significant genes fall to between 22 and 258 without the affected samples”
- Corrected: “5,027 significant genes fall to a few hundred or fewer (258 in our run; up to about 1,260 with other settings).”
- Why they differ: The effect line compared NASA's 5,027 with our reproduction's 258; our reproduction gives 5,573 for the same comparison, so the fall is by about 95%, not from 5,027.

**3. Number of libraries**

- As sent: “OSD-244 (thymus, Rodent Research 6, 57 libraries)”
- Corrected: “OSD-244 (thymus, Rodent Research 6, 57 libraries; 54 in NASA's analysis).”
- Why they differ: The count table and the sample table hold 57; NASA's differential-expression table holds 54. None of the ten affected samples is among the three left out.

**Effect on the finding:** The finding stands. Removing the two most affected flight samples lowers the count of significant genes by 78% to 95% under the five settings listed in first-report-retest/adjudication-numbers/ (the smallest fall is from 5,769 to 1,261, the largest from 5,573 to 258); removing all four depleted flight samples lowers it to between 22 and 46, a fall of about 99%.

### First report A4: Three flight thymus samples carry muscle and heart tissue (OSD-515)

**1. Gene counts**

- As sent: “gives 4,123 with all samples and 368 without F7, F8 and F9”
- Corrected: “gives 4,123 with all 25 analysed samples and 368 without F7, F8 and F9 (365 to 428 with other settings).”
- Why they differ: Settings were not stated. 368 follows NASA's gene set without spike-in rows and a significance cut of 0.1 (365 at 0.05); with spike-in rows kept 422 and 428 result, and the all-sample count is 4,204 instead of 4,123.

**2. Number of libraries**

- As sent: “OSD-515 (thymus, Rodent Research 23, 30 libraries)”
- Corrected: “OSD-515 (thymus, Rodent Research 23, 30 libraries; 25 in NASA's analysis).”
- Why they differ: The count table and the sample table hold 30 libraries from 27 animals; NASA's analysis uses 25 libraries, one for each of 25 animals: the three technical-replicate libraries and the libraries of animals F2 and F6 are not in its table.

**Effect on the finding:** The finding stands: removing F7, F8 and F9 lowers the count of significant genes to between 365 and 428 under each of the settings listed in first-report-retest/adjudication-numbers/.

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

Stood as written in the re-test, with no correction: A2, A6, A7, B1, B4, B5, B6, C2 to C15, D1, D2, E1, E2 and F1 to F6 (31 findings); A8, the thirty-second, also stood in the re-test apart from the clarification above. For A1 the third derivation supported these statements of the report: where the error entered (original deposit, copied by NASA); which libraries of OSD-217 are of which organ; the four comparisons in NASA's table for OSD-217 and what each compares in fact (15,324 / 15,193 / 140 / 3,487 genes); the Rubisco (RBCS1A, AT1G67090) value in NASA's table GLDS-217_rna_seq_differential_expression.csv, column 'Log2fc_(root & Ground Control)v(root & Space Flight)', which is stored as -7.354: the negative sign means that the first-named group, root & Ground Control, is the lower one (group means 3,921 against 641,219), so the libraries labelled root, Space Flight carry about 164 times as much Rubisco as those labelled root, Ground Control.

## What the re-test could not test

Several statements were not re-tested, and are neither confirmed nor withdrawn by the re-test: the dose claims of A2 (the 20 arrays, the reconstruction and the classifier accuracy); the raw-read classification of the 48 read files of A1; the mixture-model validation of A3 and A4 and their rank correlations (0.89, 0.96, 0.57); the m6A workbook figures of A8; the expression-similarity test of C1; the depositor workbook of C6; the mission fields of OSD-26 and OSD-193 (C12); the light schedule of C14; the raw-file checksums for OSD-55/128, 56/129, 147/205 and 14/15 (D3); the figures '19 of 49' and 'truncated responses' of E1; '29,038 of 29,062' of F1; the 421 result tables and the 237-sample controls of the screen of NASA's own processing; and the header figures '17 to 38 of 3,365'.

## Added on 28 December 2026: corrections to both reports

While answering NASA's questions about the two reports, we checked our own requests again in NASA's files. No finding is withdrawn. One request was wrong and is replaced (first report A9). The wording of two findings is made more careful (first report A3 and A4). Six requests of the second report are amended: they were incomplete, and one of them also named a row that does not exist. Both PDF reports are unchanged. The index pages, the tables and the sheets keep each request as it was sent; a dated note on the two index pages and on the six sheets points here. This section is about our requests. What NASA has changed in its records is in the [ledger](LEDGER.md).

### First report A9: a results table was computed on a different set of samples (OSD-246): the request is replaced

- Summary of the earlier requests (first report, and with small changes in section 7 of the second report): regenerate the differential-expression table from the same 43 samples as the counts, or replace the normalized counts, the variance-stabilised table and the sample table with the 44-sample run; state which sample set each file used.
- Corrected: “Regenerate `GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv` from the 43 samples listed in `GLDS-246_rna_seq_SampleTable_GLbulkRNAseq.csv`, without `Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7`, and update its line in `GLDS-246_rna_seq_processed_md5sum_GLbulkRNAseq.tsv`. No other table needs to be regenerated for this finding.”
- Why they differ: we had missed a sentence in NASA's own protocol text for the study (`i_Investigation.txt`). It says that this sample was excluded from count normalization and differential expression analysis because more than 60% of its reads were classified as unalignable to the transcriptome. The normalized counts, the variance-stabilised tables, the main differential-expression table and the processed SampleTable hold 43 samples and follow that text. The rRNA-removed differential-expression table still holds F7. The study's own sample table (`s_OSD-246.txt`), the run sheet, the unnormalized counts and the QC table hold all 44 samples, which agrees with the text too.
- Withdrawn: the second option of the earlier request, and the sentence in the entry above that names the normalized counts, the variance-stabilised table and the sample table as the files to regenerate.

**Effect on the finding:** the finding stands; the request is now smaller.

### First report A3 and A4: thymus samples with transcripts of other organs (OSD-244 and OSD-515): what the counts can and cannot show

- As sent: “Ten thymus samples contain little thymus, and they produce most of the flight effect in NASA's table” (A3) and “Three flight thymus samples carry muscle and heart tissue and produce about 90% of the flight effect” (A4).
- More careful, on the samples: “In these 13 samples the genes of developing T cells are far below the study median. In 12 of them at least one gene that is typical of heart, muscle, lung or liver (Myh6, Acta1, Sftpc, Alb) is more than ten times the study median. The counts measure transcripts. They do not give the share of each tissue in a sample, and they do not show how the other transcripts came into it.”
- More careful, on the effect: “most of the flight effect” and “about 90%” describe how many genes pass the significance threshold with and without these samples in our re-run. They do not measure how much of the biological response to flight these samples carry.
- What is added: two genes of the supporting cells of the thymus cortex, Psmb11 (`ENSMUSG00000072423`) and Prss16 (`ENSMUSG00000006179`), are low as well: both are below 18% of the study median in 12 of the 13 samples. A simple loss of developing T cells, with everything else unchanged, is therefore a less complete explanation. All medians are taken over all 57 libraries of OSD-244 and all 30 of OSD-515, in counts per million from NASA's RSEM count tables without rRNA removal.
- The two least clear samples, both in OSD-244: `FLT_LAR_Rep2_F2` has Prss16 at 23% and Psmb11 at 31% of the median, but its heart gene Myh6 is 94 times the median. `FLT_LAR_Rep7_F8` has none of the four organ genes above ten times the median; it is mainly high in B-cell and fat genes, which can also come from the thymus itself or from the fat around it.
- What stays open: other tissue in the tube, a very shrunken thymus collected together with the tissue around it, changes among the cells of the thymus itself, or a mix-up of samples. Dissection notes and tissue weights could help to tell these apart.
- For A4, a comparison that belongs beside the count of 368: removing F7, F8 and F9 lowers the number of significant genes from 4,123 to 368. Removing any three of the other four flight samples instead gives 8,713 to 9,970 (saved output: [p2_13_random_control_515.out](evidence/x2_tissue_second_check/checks/p2_13_random_control_515.out)). Four flight samples remain in every case, so the smaller number of samples alone does not explain the fall. The result depends strongly on which samples are kept. This does not show how much of the difference between flight and ground is biology. All these counts are genes with adjusted p below 0.05, without the spike-in rows. The “significance cut of 0.1” named in the entries for A3 and A4 above is a setting of the independent filter of DESeq2 (`alpha`), not the threshold of the gene list.

**Effect on the findings:** both stand, and their requests are the same.

### Second report: six requests amended

Read each amendment together with the request in the sheet. Where a file changes, its line in the md5 list changes too.

| Finding | Study | What the request left out or had wrong | Amendment to the request |
|---|---|---|---|
| [R2-010](further-findings/sheets/R2-010_OSD-289_labels_contradict_depositors_titles.md) | OSD-289 | The assay table, and most of the processed files that name samples by the same labels | Only if the laboratory's animal sheet confirms the titles at the DNA Data Bank of Japan. The six names then change places between the two gravity groups, so the names of files that exist now would be used again for other samples. Follow each sample by its SAMD number (two of the 'Original Sample Name' cells begin with 'mus_' where the others begin with 'Mmus_'). Change the names together in the sample table, in the assay table (Sample Name, Raw Data File and the columns that name processed files), in the run sheet (Sample Name, both read paths, Original Sample Name), in the headers of all count tables, in the QC table and in the names of the files. Regenerate both differential-expression tables, also the rRNA-removed one, and regenerate or annotate the 12 trimming reports that hold the old names |
| [R2-012](further-findings/sheets/R2-012_OSD-561_euthanasia_location_wrong_for_8_rows.md) | OSD-561 | A run-sheet change was requested for all five samples of OSD-561. `RRRM2_Cb_FLT_ISS-T_OLD_FO11` is not in that run sheet | In `GLDS-556_rna_seq_bulkRNASeq_v2_runsheet.csv` change four rows: FO12, FO13, FO15 and FO18. All five rows change in `s_OSD-561.txt`. The rest of the request, for OSD-562 and for the files built on this field, stays |
| [R2-033](further-findings/sheets/R2-033_OSD-279_non_station_samples_labelled_space_flight.md) | OSD-279 | The two cells beside the value, 'Term Source REF' (MESH) and 'Term Accession Number' (D013026), which stand for 'Space Flight' | If the factor gives each sample's condition, make the two cells fit the new value in the same 17 rows |
| [R2-034](further-findings/sheets/R2-034_OSD-303_wrong_taxon_and_duplicate_source_name.md) | OSD-303 | The ontology number beside the organism name | In row SRR11948415 also change 'Term Accession Number' from NCBITAXON/1449080 to NCBITAXON/1390, the number in the 8 other rows of Bacillus amyloliquefaciens. The separate change of the 'Source Name' of SRR11948398 stays |
| [R2-035](further-findings/sheets/R2-035_OSD-354_one_subject_in_two_age_groups.md) | OSD-354 | The ontology number beside the developmental stage, and the second possible answer for subject A584 | In row GSM4716215 also change 'Term Accession Number' from C91108 to C91107, the number that stands beside 'Young Adult' in the other rows. For subject A584 the laboratory's answer decides. If 'Middle Adult': GSM4716101 becomes 'Middle Adult', C91108, '40-60'. If 'Young Adult': GSM4716231 becomes 'Young Adult', C91107, '18-39' |
| [R2-053](further-findings/sheets/R2-053_OSD-255_GEO_accessions_100000_too_high.md) | OSD-255 | Seven more files, and more columns of two files that were named | Also correct the accessions in the four rRNA-removed tables (RSEM counts, normalized counts, variance-stabilised counts, differential expression), in the QC table, in both md5 lists, in the run sheet's 'Original Sample Name', and in the assay table's 'Extract Name' and the columns that name files. The 16 trimming reports hold the old accessions in their text: regenerate them or say in a note that the names are historical. The run accessions (SRR) and the expression values do not change |

**Effect on the findings:** none of the six changes its statement, its seriousness or its status.

### Second report: the number of studies that the first report names

The second report says that the text of the first report names 107 study numbers. It names 118. Eleven were missed in that count, because the text writes them without the prefix, as in “OSD-20, 36, 46”. Six of them have a finding (E1): OSD-36, OSD-107, OSD-124, OSD-127, OSD-140 and OSD-159. Five are named for comparison only: OSD-161, OSD-270, OSD-352, OSD-564 and OSD-612. All eleven are now in [studies_named.csv](further-findings/studies_named.csv). The number of studies with a finding in the first report, 87, was right. The count of 126 for the second report covers the entries of its 101 findings; its other sections name further studies.
