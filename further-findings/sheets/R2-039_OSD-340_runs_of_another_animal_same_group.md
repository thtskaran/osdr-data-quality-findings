# R2-039, 41 of 52 sequencing runs of OSD-340 are attached to another animal of the same group

*Finding R2-039 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-039 |
| Working id (needed only to find the evidence files) | LA01 |
| Studies | [OSD-340](https://osdr.nasa.gov/bio/repo/data/studies/OSD-340) |
| Seriousness | 2 |
| Where the error is | NASA's record, on the depositors' record alone; to be confirmed by the depositor |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-340_runs_of_another_animal_same_group.py](../../verification-kit/OSD-340_runs_of_another_animal_same_group.py) |
| Evidence sheets | [LA01.md](../evidence/label-reading/verification_A/claims/LA01.md), [F7.md](../evidence/label-second-check-x9/claims/F7.md) |

## What is wrong

For 41 of 52 samples, the sequencing run attached by NASA belongs, per ENA, to a different animal; in all 41 the other animal has the same genotype, radiation type and dose, so group membership does not change. For 16 of the 41, NASA's own 'Sex' value for the other animal differs from that of the sample it is attached to, so an analysis that uses sex would use the reads of an animal that NASA records as the opposite sex.

## Where

Study OSD-340, assay table a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt, columns 'Sample Name' and 'Raw Data File' (files GLDS-340_wgs_SRRnnnnnnn_1.fastq.gz and _2.fastq.gz), with NASA's sample table s_OSD-340.txt, column 'Characteristics[Sex]'. NASA's assay table gives 'Whole Exome Sequencing' in 'Parameter Value[library strategy]', although its file name says 'genome-sequencing' and the raw files are named 'wgs'; ENA lists the runs with library strategy 'WXS'. 41 of 52 rows. The 11 rows that carry the right run are animals 7, 15, 17, 152, 1, 5, 62, 182, 184, 169 and 102 (the 'Sample Name' of animal 102 is '102 - 896 - sham +/-;' as written, with a trailing semicolon). All 41 rows are in further-findings/tables/R2-039_OSD-340_runs.csv.

## What NASA's record says

The row '112 - 502 - 0.1 Gy Fe +/-' (animal 112, 'Characteristics[Sex]' 'Male') lists the files of run SRR7749712. The row '114 - 378 - 0.1 Gy Fe +/-' lists SRR7749725, the row '117 - 428 - 0.1 Gy Fe +/-' lists SRR7749737.

## What the independent source says

ENA read-run records of project PRJNA487630, read on 20 December 2026 (UTC): SRR7749712 has sample alias '170 - 409 - 0.1 Gy Fe +/-', library name '170_S15', BioSample SAMN09907115 (sex 'male'). SRR7749725 has sample alias '140 - 430 - 0.1 Gy Fe +/-' and SRR7749737 has '112 - 502 - 0.1 Gy Fe +/-', library name '112_2_S20', BioSample SAMN09907094. ENA gives animal 112 the run SRR7749737.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-039_OSD-340_runs.csv](../tables/R2-039_OSD-340_runs.csv).

| row_key_sample_name | study | file | column | present_value | requested_value | animal_number | run_nasa_attaches | animal_ENA_gives_that_run | run_ENA_gives_this_animal | ENA_sample_alias_of_requested_run | alias_against_sample_name | sex_NASA_gives_this_sample | sex_NASA_gives_the_other_animal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 112 - 502 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749712_1.fastq.gz, GLDS-340_wgs_SRR7749712_2.fastq.gz | GLDS-340_wgs_SRR7749737_1.fastq.gz, GLDS-340_wgs_SRR7749737_2.fastq.gz | 112 | SRR7749712 | 170 | SRR7749737 | 112 - 502 - 0.1 Gy Fe +/- | equal | Male | Male |
| 114 - 378 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749725_1.fastq.gz, GLDS-340_wgs_SRR7749725_2.fastq.gz | GLDS-340_wgs_SRR7749747_1.fastq.gz, GLDS-340_wgs_SRR7749747_2.fastq.gz | 114 | SRR7749725 | 140 | SRR7749747 | 114 - 378 - 0.1 Gy Fe +/- | equal | Female | Female |
| 117 - 428 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749737_1.fastq.gz, GLDS-340_wgs_SRR7749737_2.fastq.gz | GLDS-340_wgs_SRR7749748_1.fastq.gz, GLDS-340_wgs_SRR7749748_2.fastq.gz | 117 | SRR7749737 | 112 | SRR7749748 | 117 - 428 - 0.1 Gy Fe +/- | equal | Male | Male |
| 131 - 501 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749742_1.fastq.gz, GLDS-340_wgs_SRR7749742_2.fastq.gz | GLDS-340_wgs_SRR7749751_1.fastq.gz, GLDS-340_wgs_SRR7749751_2.fastq.gz | 131 | SRR7749742 | 143 | SRR7749751 | 131 - 501 - 0.1 Gy Fe +/- | equal | Female | Female |
| 140 - 430 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749747_1.fastq.gz, GLDS-340_wgs_SRR7749747_2.fastq.gz | GLDS-340_wgs_SRR7749725_1.fastq.gz, GLDS-340_wgs_SRR7749725_2.fastq.gz | 140 | SRR7749747 | 114 | SRR7749725 | 140 - 430 - 0.1 Gy Fe +/- | equal | Female | Female |
| 143 - 432 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749748_1.fastq.gz, GLDS-340_wgs_SRR7749748_2.fastq.gz | GLDS-340_wgs_SRR7749742_1.fastq.gz, GLDS-340_wgs_SRR7749742_2.fastq.gz | 143 | SRR7749748 | 117 | SRR7749742 | 143 - 432 - 0.1 Gy Fe +/- | equal | Female | Male |
| 170 - 409 - 0.1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749751_1.fastq.gz, GLDS-340_wgs_SRR7749751_2.fastq.gz | GLDS-340_wgs_SRR7749712_1.fastq.gz, GLDS-340_wgs_SRR7749712_2.fastq.gz | 170 | SRR7749751 | 131 | SRR7749712 | 170 - 409 - 0.1 Gy Fe +/- | equal | Male | Female |
| 94 - 455 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749711_1.fastq.gz, GLDS-340_wgs_SRR7749711_2.fastq.gz | GLDS-340_wgs_SRR7749730_1.fastq.gz, GLDS-340_wgs_SRR7749730_2.fastq.gz | 94 | SRR7749711 | 171 | SRR7749730 | 94 - 455 - 1 Gy Fe +/- | equal | Female | Female |
| 107 - 367 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749719_1.fastq.gz, GLDS-340_wgs_SRR7749719_2.fastq.gz | GLDS-340_wgs_SRR7749728_1.fastq.gz, GLDS-340_wgs_SRR7749728_2.fastq.gz | 107 | SRR7749719 | 139 | SRR7749728 | 107 - 367 - 1 Gy Fe +/- | equal | Male | Female |
| 108 - 331 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749728_1.fastq.gz, GLDS-340_wgs_SRR7749728_2.fastq.gz | GLDS-340_wgs_SRR7749729_1.fastq.gz, GLDS-340_wgs_SRR7749729_2.fastq.gz | 108 | SRR7749728 | 107 | SRR7749729 | 108 - 331 - 1 Gy Fe +/- | equal | Male | Male |
| 132 - 447 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749729_1.fastq.gz, GLDS-340_wgs_SRR7749729_2.fastq.gz | GLDS-340_wgs_SRR7749750_1.fastq.gz, GLDS-340_wgs_SRR7749750_2.fastq.gz | 132 | SRR7749729 | 108 | SRR7749750 | 132 - 447 - 1 Gy Fe +/- | equal | Female | Male |
| 133 - 438 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749730_1.fastq.gz, GLDS-340_wgs_SRR7749730_2.fastq.gz | GLDS-340_wgs_SRR7749753_1.fastq.gz, GLDS-340_wgs_SRR7749753_2.fastq.gz | 133 | SRR7749730 | 94 | SRR7749753 | 133 - 438 - 1 Gy Fe +/- | equal | Female | Female |
| 134 - 437 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749740_1.fastq.gz, GLDS-340_wgs_SRR7749740_2.fastq.gz | GLDS-340_wgs_SRR7749752_1.fastq.gz, GLDS-340_wgs_SRR7749752_2.fastq.gz | 134 | SRR7749740 | 165 | SRR7749752 | 134 - 437 - 1 Gy Fe +/- | equal | Female | Female |
| 135 - 351 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749750_1.fastq.gz, GLDS-340_wgs_SRR7749750_2.fastq.gz | GLDS-340_wgs_SRR7749755_1.fastq.gz, GLDS-340_wgs_SRR7749755_2.fastq.gz | 135 | SRR7749750 | 132 | SRR7749755 | 135 - 351 - 1 Gy Fe +/- | equal | Female | Female |
| 136 - 440 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749752_1.fastq.gz, GLDS-340_wgs_SRR7749752_2.fastq.gz | GLDS-340_wgs_SRR7749754_1.fastq.gz, GLDS-340_wgs_SRR7749754_2.fastq.gz | 136 | SRR7749752 | 134 | SRR7749754 | 136 - 440 - 1 Gy Fe +/- | equal | Female | Female |
| 139 - 446 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749753_1.fastq.gz, GLDS-340_wgs_SRR7749753_2.fastq.gz | GLDS-340_wgs_SRR7749719_1.fastq.gz, GLDS-340_wgs_SRR7749719_2.fastq.gz | 139 | SRR7749753 | 133 | SRR7749719 | 139 - 446 - 1 Gy Fe +/- | equal | Female | Female |
| 165 - 518 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749754_1.fastq.gz, GLDS-340_wgs_SRR7749754_2.fastq.gz | GLDS-340_wgs_SRR7749740_1.fastq.gz, GLDS-340_wgs_SRR7749740_2.fastq.gz | 165 | SRR7749754 | 136 | SRR7749740 | 165 - 518 - 1 Gy Fe +/- | equal | Female | Female |
| 171 - 445 - 1 Gy Fe +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749755_1.fastq.gz, GLDS-340_wgs_SRR7749755_2.fastq.gz | GLDS-340_wgs_SRR7749711_1.fastq.gz, GLDS-340_wgs_SRR7749711_2.fastq.gz | 171 | SRR7749755 | 135 | SRR7749711 | 171 - 445 - 1 Gy Fe +/- | equal | Female | Female |
| 175 - 866 - 1 Gy G +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749708_1.fastq.gz, GLDS-340_wgs_SRR7749708_2.fastq.gz | GLDS-340_wgs_SRR7749709_1.fastq.gz, GLDS-340_wgs_SRR7749709_2.fastq.gz | 175 | SRR7749708 | 176 | SRR7749709 | 175 - 866 - 1 Gy G +/+ | equal | Female | Female |
| 176 - 835 - 1 Gy G +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749709_1.fastq.gz, GLDS-340_wgs_SRR7749709_2.fastq.gz | GLDS-340_wgs_SRR7749708_1.fastq.gz, GLDS-340_wgs_SRR7749708_2.fastq.gz | 176 | SRR7749709 | 175 | SRR7749708 | 176 - 835 - 1 Gy G +/+ | equal | Female | Female |
| 51 - 836 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749713_1.fastq.gz, GLDS-340_wgs_SRR7749713_2.fastq.gz | GLDS-340_wgs_SRR7749722_1.fastq.gz, GLDS-340_wgs_SRR7749722_2.fastq.gz | 51 | SRR7749713 | 181 | SRR7749722 | 51 - 836 - 1 Gy G +/- | equal | Female | Male |
| 80 - 611 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749714_1.fastq.gz, GLDS-340_wgs_SRR7749714_2.fastq.gz | GLDS-340_wgs_SRR7749756_1.fastq.gz, GLDS-340_wgs_SRR7749756_2.fastq.gz | 80 | SRR7749714 | 180 | SRR7749756 | 80 - 611 - 1 Gy G +/- | equal | Female | Male |
| 97 - 960 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749722_1.fastq.gz, GLDS-340_wgs_SRR7749722_2.fastq.gz | GLDS-340_wgs_SRR7749731_1.fastq.gz, GLDS-340_wgs_SRR7749731_2.fastq.gz | 97 | SRR7749722 | 51 | SRR7749731 | 97 - 960 - 1 Gy G +/- | equal | Male | Female |
| 103 - 785 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749724_1.fastq.gz, GLDS-340_wgs_SRR7749724_2.fastq.gz | GLDS-340_wgs_SRR7749727_1.fastq.gz, GLDS-340_wgs_SRR7749727_2.fastq.gz | 103 | SRR7749724 | 137 | SRR7749727 | 103 - 785 - 1 Gy G +/- | equal | Male | Female |
| 110 - 777 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749727_1.fastq.gz, GLDS-340_wgs_SRR7749727_2.fastq.gz | GLDS-340_wgs_SRR7749736_1.fastq.gz, GLDS-340_wgs_SRR7749736_2.fastq.gz | 110 | SRR7749727 | 103 | SRR7749736 | 110 - 777 - 1 Gy G +/- | equal | Female | Male |
| 115 - 734 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749731_1.fastq.gz, GLDS-340_wgs_SRR7749731_2.fastq.gz | GLDS-340_wgs_SRR7749746_1.fastq.gz, GLDS-340_wgs_SRR7749746_2.fastq.gz | 115 | SRR7749731 | 97 | SRR7749746 | 115 - 734 - 1 Gy G +/- | equal | Female | Male |
| 116 - 733 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749736_1.fastq.gz, GLDS-340_wgs_SRR7749736_2.fastq.gz | GLDS-340_wgs_SRR7749749_1.fastq.gz, GLDS-340_wgs_SRR7749749_2.fastq.gz | 116 | SRR7749736 | 110 | SRR7749749 | 116 - 733 - 1 Gy G +/- | equal | Female | Female |
| 137 - 612 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749741_1.fastq.gz, GLDS-340_wgs_SRR7749741_2.fastq.gz | GLDS-340_wgs_SRR7749724_1.fastq.gz, GLDS-340_wgs_SRR7749724_2.fastq.gz | 137 | SRR7749741 | 138 | SRR7749724 | 137 - 612 - 1 Gy G +/- | equal | Female | Female |
| 138 - 613 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749746_1.fastq.gz, GLDS-340_wgs_SRR7749746_2.fastq.gz | GLDS-340_wgs_SRR7749741_1.fastq.gz, GLDS-340_wgs_SRR7749741_2.fastq.gz | 138 | SRR7749746 | 115 | SRR7749741 | 138 - 613 - 1 Gy G +/- | equal | Female | Female |
| 180 - 758 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749749_1.fastq.gz, GLDS-340_wgs_SRR7749749_2.fastq.gz | GLDS-340_wgs_SRR7749714_1.fastq.gz, GLDS-340_wgs_SRR7749714_2.fastq.gz | 180 | SRR7749749 | 116 | SRR7749714 | 180 - 758 - 1 Gy G +/- | equal | Male | Female |
| 181 - 800 - 1 Gy G +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749756_1.fastq.gz, GLDS-340_wgs_SRR7749756_2.fastq.gz | GLDS-340_wgs_SRR7749713_1.fastq.gz, GLDS-340_wgs_SRR7749713_2.fastq.gz | 181 | SRR7749756 | 80 | SRR7749713 | 181 - 800 - 1 Gy G +/- | equal | Male | Female |
| 177 - 1340 - 2.5 Gy G +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749706_1.fastq.gz, GLDS-340_wgs_SRR7749706_2.fastq.gz | GLDS-340_wgs_SRR7749707_1.fastq.gz, GLDS-340_wgs_SRR7749707_2.fastq.gz | 177 | SRR7749706 | 178 | SRR7749707 | 177 - 1340 - 2.5 Gy G +/+ | equal | Female | Female |
| 178 - 1391 - 2.5 Gy G +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749707_1.fastq.gz, GLDS-340_wgs_SRR7749707_2.fastq.gz | GLDS-340_wgs_SRR7749706_1.fastq.gz, GLDS-340_wgs_SRR7749706_2.fastq.gz | 178 | SRR7749707 | 177 | SRR7749706 | 178 - 1391 - 2.5 Gy G +/+ | equal | Female | Female |
| 23 - 395 - sham +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749710_1.fastq.gz, GLDS-340_wgs_SRR7749710_2.fastq.gz | GLDS-340_wgs_SRR7749721_1.fastq.gz, GLDS-340_wgs_SRR7749721_2.fastq.gz | 23 | SRR7749710 | 174 | SRR7749721 | 23 - 395 - sham +/+ | equal | Male | Female |
| 167 - 745 - sham +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749721_1.fastq.gz, GLDS-340_wgs_SRR7749721_2.fastq.gz | GLDS-340_wgs_SRR7749734_1.fastq.gz, GLDS-340_wgs_SRR7749734_2.fastq.gz | 167 | SRR7749721 | 23 | SRR7749734 | 167 - 745 - sham +/+ | equal | Male | Male |
| 174 - 674 - sham +/+ | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749734_1.fastq.gz, GLDS-340_wgs_SRR7749734_2.fastq.gz | GLDS-340_wgs_SRR7749710_1.fastq.gz, GLDS-340_wgs_SRR7749710_2.fastq.gz | 174 | SRR7749734 | 167 | SRR7749710 | 174 - 674 - sham +/+ | equal | Female | Male |
| 21 - 394 - sham +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749705_1.fastq.gz, GLDS-340_wgs_SRR7749705_2.fastq.gz | GLDS-340_wgs_SRR7749720_1.fastq.gz, GLDS-340_wgs_SRR7749720_2.fastq.gz | 21 | SRR7749705 | 179 | SRR7749720 | 21 - 394 - sham +/- | equal | Male | Male |
| 100 - 666 - sham +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749720_1.fastq.gz, GLDS-340_wgs_SRR7749720_2.fastq.gz | GLDS-340_wgs_SRR7749732_1.fastq.gz, GLDS-340_wgs_SRR7749732_2.fastq.gz | 100 | SRR7749720 | 21 | SRR7749732 | 100 - 666 - sham +/- | equal | Male | Male |
| 101 - 885 - sham +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749732_1.fastq.gz, GLDS-340_wgs_SRR7749732_2.fastq.gz | GLDS-340_wgs_SRR7749733_1.fastq.gz, GLDS-340_wgs_SRR7749733_2.fastq.gz | 101 | SRR7749732 | 100 | SRR7749733 | 101 - 885 - sham +/- | equal | Male | Male |
| 164 - 360 - sham +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749733_1.fastq.gz, GLDS-340_wgs_SRR7749733_2.fastq.gz | GLDS-340_wgs_SRR7749745_1.fastq.gz, GLDS-340_wgs_SRR7749745_2.fastq.gz | 164 | SRR7749733 | 101 | SRR7749745 | 164 - 360 - sham +/- | equal | Female | Male |
| 179 - 684 - sham +/- | OSD-340 | a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt | Raw Data File | GLDS-340_wgs_SRR7749745_1.fastq.gz, GLDS-340_wgs_SRR7749745_2.fastq.gz | GLDS-340_wgs_SRR7749705_1.fastq.gz, GLDS-340_wgs_SRR7749705_2.fastq.gz | 179 | SRR7749745 | 164 | SRR7749705 | 179 - 684 - sham +/- | equal | Male | Female |

Table file: [R2-039_OSD-340_runs.csv](../tables/R2-039_OSD-340_runs.csv)

## Where the error is, in our judgement

**NASA's record, on the depositors' record alone; to be confirmed by the depositor.**

Basis: NASA's record against the depositors' record alone.

## How we know

ENA's sample alias and the depositors' library names, such as '170_S15', identify the animal of each run; in 41 rows they differ from NASA's sample name. We take the archive as the reference. It could itself be the side in error, and the sex of the animals could not be tested on the reads, so nothing independent of the archive decides which animal a run belongs to.

## What is built on it

No NASA processed table uses this value. NASA lists raw sequencing reads only. A user who works per animal, or matches NASA's sample names to the BioSample records, gets another animal's reads in 41 of 52 samples.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: in 41 of 52 rows the run attached by NASA carries another animal's name in ENA. |
| Second, independent check | Confirmed. A second derivation (a separate run of the tool) from the ENA read-run records of project PRJNA487630 and the BioSample records of all 52 samples found the same 41 of 52 rows whose run ENA assigns to another animal. In all 41 the other animal has the same genotype, radiation type and dose; in 16 the BioSample sex of the run's sample differs from NASA's 'Sex' of the row. Alias, title, library name and BioSample isolate agree with each other for 52 of 52 runs in the archive. |
| Defence review | Stands with a caveat: the other animals are in the same group, and a test of the sex of the animals from the reads could not be run because its controls did not separate. |
| Read-level comparison | 52 of 52 NASA read files are the run NASA attaches, and 41 of them are not the sample's own archive run. Only the first 350 KB of each file was compared, read by read in order, with the archive's runs; read 1 of every run is a 7-base index read, so read 2 was used. The test cannot show which animal a run belongs to. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: 41 of 52 listed runs belong to a different animal number in ENA. |

## Limits

The assignment rests on ENA's sample aliases and library names, which come from the depositor; the archive could itself be in error and nothing independent of it decides which animal a run belongs to. The 41 other animals are in the same genotype, radiation and dose group, so no group changes. The sex of the animals could not be tested on the reads. Only the first 350 KB of each read file was compared.

## Check it yourself

1. In study OSD-340 open a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt and find the row '112 - 502 - 0.1 Gy Fe +/-': 'Raw Data File' is GLDS-340_wgs_SRR7749712_1.fastq.gz, GLDS-340_wgs_SRR7749712_2.fastq.gz.
2. On ENA open run SRR7749712: sample alias '170 - 409 - 0.1 Gy Fe +/-', library name '170_S15'.
3. On ENA open run SRR7749737: sample alias '112 - 502 - 0.1 Gy Fe +/-', library name '112_2_S20'.

## Correction requested

In a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt, column 'Raw Data File', rows keyed by 'Sample Name': give each of the 41 samples the two files of the run whose ENA sample alias equals its name. For example, row '112 - 502 - 0.1 Gy Fe +/-': present 'GLDS-340_wgs_SRR7749712_1.fastq.gz, GLDS-340_wgs_SRR7749712_2.fastq.gz', requested 'GLDS-340_wgs_SRR7749737_1.fastq.gz, GLDS-340_wgs_SRR7749737_2.fastq.gz'. Row '170 - 409 - 0.1 Gy Fe +/-': present the files of SRR7749751, requested the files of SRR7749712. The 41 pairs (sample, present run, requested run) are in further-findings/tables/R2-039_OSD-340_runs.csv. We ask first for the depositors' confirmation (see the open question), then for this change. No processed table needs regenerating.

## Open for the depositing laboratory

Confirmation by the depositors (BioProject PRJNA487630) that ENA's sample aliases and library names give the animal of each run, for example that run SRR7749712 is animal 170 and run SRR7749737 is animal 112.

## Script and evidence

Script on the live record: [OSD-340_runs_of_another_animal_same_group.py](../../verification-kit/OSD-340_runs_of_another_animal_same_group.py). Evidence sheets: [LA01.md](../evidence/label-reading/verification_A/claims/LA01.md), [F7.md](../evidence/label-second-check-x9/claims/F7.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
