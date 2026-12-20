# R2-040, 46 of 63 OSD-391 isolates carry a run that ENA gives to another isolate

*Finding R2-040 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-040 |
| Working id (needed only to find the evidence files) | A09 |
| Studies | [OSD-391](https://osdr.nasa.gov/bio/repo/data/studies/OSD-391) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-391_runs_belong_to_other_isolates.py](../../verification-kit/OSD-391_runs_belong_to_other_isolates.py) |
| Evidence sheets | [A09.md](../evidence/fourth-batch/claims/A09.md), [E7.md](../evidence/fourth-batch-x8/claims/E7.md) |

## What is wrong

In 46 of 63 rows the run named in NASA's assay table belongs, per ENA, to a different isolate of the same species. In NASA's sample table the BioSample accession of each isolate agrees with the isolate name in all 63 rows; the run is off in 46 of them. The 17 rows with the correct run are named below in this entry. The assignment of runs to isolates rests on ENA's sample aliases. A read comparison agrees with it for 23 of the 46 rows, could not separate the isolates for 22, and could not be made for the 46th ('179-K 3C3 HS'), whose files could not be read. A second, smaller fault in the same table: the rows '179-I 9D2 HS' and '179-K 3C3 HS' list the same NCBI assembly accession, which belongs to the BioSample of '179-I 9D2 HS'.

## Where

Study OSD-391, assay table a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt, columns 'Sample Name' and 'Raw Data File' (files GLDS-391_wgs_SRRnnnnnnnn_1.fastq.gz and _2.fastq.gz), with sample table s_GLDS-391.txt, column 'Comment[BioSample accession ]' (the header has a space before the closing bracket, as written). 46 of 63 rows. The 17 rows with the correct run are 179-B10A HS, 179-C2.2 HS, 179-C7.2 HS, 179-D 1D1 HS, 179-F 3A1 HS, 179-F 3A2 HS, 179-F 5B1 HS, 179-I 10B1 HS, 179-I 5A1 HS, 179-K 1C1 HS, 179-K 2A2 HS, 179-K 2B1 HS, 179-K 3C1 HS, 179-K 5D5 HS, 179-K 6B1 HS, 179-M 8A1 HS and 179-M 9A2 HS. The other 46 are in further-findings/tables/R2-040_OSD-391_runs.csv. Assembly fault: assay table column 'Parameter Value[NCBI Assembly Accession]', 2 of 63 rows, '179-I 9D2 HS' and '179-K 3C3 HS' (both also among the 46 rows with a displaced run).

## What NASA's record says

Row '179-I 9D2 HS' (BioSample SAMN19102897) lists run SRR14491921. Row '179-K 3C3 HS' (SAMN19102898) lists SRR14491894. Row '179-D 10A1 HS' (SAMN19102896) lists SRR14491875. In 'Parameter Value[NCBI Assembly Accession]' both '179-I 9D2 HS' and '179-K 3C3 HS' list 'GCF_019037255.1'.

## What the independent source says

ENA read-run records of project PRJNA728748: SRR14491921 belongs to BioSample SAMN19102896, sample alias '179-D 10A1 HS'. SRR14491894 belongs to '179-I 9D2 HS' (SAMN19102897). SRR14491875 belongs to '179-K 3C3 HS' (SAMN19102898). ENA gives '179-I 9D2 HS' the run SRR14491894, '179-K 3C3 HS' the run SRR14491875 and '179-D 10A1 HS' the run SRR14491921. NCBI Assembly, read on 20 December 2026 (UTC): GCF_019037255.1 (ASM1903725v1, Bacillus altitudinis) belongs to BioSample SAMN19102897; the assembly of BioSample SAMN19102898 ('179-K 3C3 HS') is GCF_019036945.1 (ASM1903694v1, Bacillus altitudinis).

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-040_OSD-391_runs.csv](../tables/R2-040_OSD-391_runs.csv).

| row_key_sample_name | study | file | column | present_value | requested_value | biosample_nasa_lists | run_nasa_attaches | isolate_ENA_gives_that_run | run_ENA_gives_this_biosample | isolate_ENA_gives_the_requested_run | read_level_comparison |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 179-I 9D2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491921_1.fastq.gz, GLDS-391_wgs_SRR14491921_2.fastq.gz | GLDS-391_wgs_SRR14491894_1.fastq.gz, GLDS-391_wgs_SRR14491894_2.fastq.gz | SAMN19102897 | SRR14491921 | 179-D 10A1 HS | SRR14491894 | 179-I 9D2 HS | tied |
| 179-K 3C3 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491894_1.fastq.gz, GLDS-391_wgs_SRR14491894_2.fastq.gz | GLDS-391_wgs_SRR14491875_1.fastq.gz, GLDS-391_wgs_SRR14491875_2.fastq.gz | SAMN19102898 | SRR14491894 | 179-I 9D2 HS | SRR14491875 | 179-K 3C3 HS | unreadable |
| 179-D 10A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491875_1.fastq.gz, GLDS-391_wgs_SRR14491875_2.fastq.gz | GLDS-391_wgs_SRR14491921_1.fastq.gz, GLDS-391_wgs_SRR14491921_2.fastq.gz | SAMN19102896 | SRR14491875 | 179-K 3C3 HS | SRR14491921 | 179-D 10A1 HS | agrees |
| 179-J 6A2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491905_1.fastq.gz, GLDS-391_wgs_SRR14491905_2.fastq.gz | GLDS-391_wgs_SRR14491893_1.fastq.gz, GLDS-391_wgs_SRR14491893_2.fastq.gz | SAMN19102906 | SRR14491905 | 179-I 3A1 HS | SRR14491893 | 179-J 6A2 HS | agrees |
| 179-I 3A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491893_1.fastq.gz, GLDS-391_wgs_SRR14491893_2.fastq.gz | GLDS-391_wgs_SRR14491905_1.fastq.gz, GLDS-391_wgs_SRR14491905_2.fastq.gz | SAMN19102904 | SRR14491893 | 179-J 6A2 HS | SRR14491905 | 179-I 3A1 HS | agrees |
| 179-K 9B1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491910_1.fastq.gz, GLDS-391_wgs_SRR14491910_2.fastq.gz | GLDS-391_wgs_SRR14491882_1.fastq.gz, GLDS-391_wgs_SRR14491882_2.fastq.gz | SAMN19102907 | SRR14491910 | 179-I 1C1 HS | SRR14491882 | 179-K 9B1 HS | agrees |
| 179-I 1C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491882_1.fastq.gz, GLDS-391_wgs_SRR14491882_2.fastq.gz | GLDS-391_wgs_SRR14491910_1.fastq.gz, GLDS-391_wgs_SRR14491910_2.fastq.gz | SAMN19102903 | SRR14491882 | 179-K 9B1 HS | SRR14491910 | 179-I 1C1 HS | tied |
| 179-K 2D1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491924_1.fastq.gz, GLDS-391_wgs_SRR14491924_2.fastq.gz | GLDS-391_wgs_SRR14491884_1.fastq.gz, GLDS-391_wgs_SRR14491884_2.fastq.gz | SAMN19102924 | SRR14491924 | 179-D 9B5 HS | SRR14491884 | 179-K 2D1 HS | agrees |
| 179-F 7A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491922_1.fastq.gz, GLDS-391_wgs_SRR14491922_2.fastq.gz | GLDS-391_wgs_SRR14491912_1.fastq.gz, GLDS-391_wgs_SRR14491912_2.fastq.gz | SAMN19102921 | SRR14491922 | 179-E 5D1 HS | SRR14491912 | 179-F 7A1 HS | agrees |
| 179-F 6C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491923_1.fastq.gz, GLDS-391_wgs_SRR14491923_2.fastq.gz | GLDS-391_wgs_SRR14491913_1.fastq.gz, GLDS-391_wgs_SRR14491913_2.fastq.gz | SAMN19102920 | SRR14491923 | 179-E 7A1 HS | SRR14491913 | 179-F 6C1 HS | agrees |
| 179-E 5D1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491913_1.fastq.gz, GLDS-391_wgs_SRR14491913_2.fastq.gz | GLDS-391_wgs_SRR14491922_1.fastq.gz, GLDS-391_wgs_SRR14491922_2.fastq.gz | SAMN19102917 | SRR14491913 | 179-F 6C1 HS | SRR14491922 | 179-E 5D1 HS | agrees |
| 179-K 7B4 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491912_1.fastq.gz, GLDS-391_wgs_SRR14491912_2.fastq.gz | GLDS-391_wgs_SRR14491885_1.fastq.gz, GLDS-391_wgs_SRR14491885_2.fastq.gz | SAMN19102923 | SRR14491912 | 179-F 7A1 HS | SRR14491885 | 179-K 7B4 HS | tied |
| 179-K 3C2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491885_1.fastq.gz, GLDS-391_wgs_SRR14491885_2.fastq.gz | GLDS-391_wgs_SRR14491878_1.fastq.gz, GLDS-391_wgs_SRR14491878_2.fastq.gz | SAMN19102925 | SRR14491885 | 179-K 7B4 HS | SRR14491878 | 179-K 3C2 HS | tied |
| 179-M 4C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491884_1.fastq.gz, GLDS-391_wgs_SRR14491884_2.fastq.gz | GLDS-391_wgs_SRR14491876_1.fastq.gz, GLDS-391_wgs_SRR14491876_2.fastq.gz | SAMN19102926 | SRR14491884 | 179-K 2D1 HS | SRR14491876 | 179-M 4C1 HS | tied |
| 179-D 9B5 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491878_1.fastq.gz, GLDS-391_wgs_SRR14491878_2.fastq.gz | GLDS-391_wgs_SRR14491924_1.fastq.gz, GLDS-391_wgs_SRR14491924_2.fastq.gz | SAMN19102916 | SRR14491878 | 179-K 3C2 HS | SRR14491924 | 179-D 9B5 HS | agrees |
| 179-E 7A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491876_1.fastq.gz, GLDS-391_wgs_SRR14491876_2.fastq.gz | GLDS-391_wgs_SRR14491923_1.fastq.gz, GLDS-391_wgs_SRR14491923_2.fastq.gz | SAMN19102918 | SRR14491876 | 179-M 4C1 HS | SRR14491923 | 179-E 7A1 HS | agrees |
| 179-I 2B2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491908_1.fastq.gz, GLDS-391_wgs_SRR14491908_2.fastq.gz | GLDS-391_wgs_SRR14491907_1.fastq.gz, GLDS-391_wgs_SRR14491907_2.fastq.gz | SAMN19102928 | SRR14491908 | 179-I 2B1 HS | SRR14491907 | 179-I 2B2 HS | tied |
| 179-I 2B3 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491907_1.fastq.gz, GLDS-391_wgs_SRR14491907_2.fastq.gz | GLDS-391_wgs_SRR14491906_1.fastq.gz, GLDS-391_wgs_SRR14491906_2.fastq.gz | SAMN19102929 | SRR14491907 | 179-I 2B2 HS | SRR14491906 | 179-I 2B3 HS | tied |
| 179-I 2B1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491906_1.fastq.gz, GLDS-391_wgs_SRR14491906_2.fastq.gz | GLDS-391_wgs_SRR14491908_1.fastq.gz, GLDS-391_wgs_SRR14491908_2.fastq.gz | SAMN19102927 | SRR14491906 | 179-I 2B3 HS | SRR14491908 | 179-I 2B1 HS | tied |
| 179-I 4D1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491932_1.fastq.gz, GLDS-391_wgs_SRR14491932_2.fastq.gz | GLDS-391_wgs_SRR14491902_1.fastq.gz, GLDS-391_wgs_SRR14491902_2.fastq.gz | SAMN19102936 | SRR14491932 | 179-A4 HS | SRR14491902 | 179-I 4D1 HS | agrees |
| 179-F 10A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491887_1.fastq.gz, GLDS-391_wgs_SRR14491887_2.fastq.gz | GLDS-391_wgs_SRR14491911_1.fastq.gz, GLDS-391_wgs_SRR14491911_2.fastq.gz | SAMN19102935 | SRR14491887 | 179-C6.1 HS | SRR14491911 | 179-F 10A1 HS | agrees |
| 179-F 1A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491871_1.fastq.gz, GLDS-391_wgs_SRR14491871_2.fastq.gz | GLDS-391_wgs_SRR14491917_1.fastq.gz, GLDS-391_wgs_SRR14491917_2.fastq.gz | SAMN19102934 | SRR14491871 | 179-D 3C1 HS | SRR14491917 | 179-F 1A1 HS | agrees |
| 179-J 10A2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491929_1.fastq.gz, GLDS-391_wgs_SRR14491929_2.fastq.gz | GLDS-391_wgs_SRR14491897_1.fastq.gz, GLDS-391_wgs_SRR14491897_2.fastq.gz | SAMN19102939 | SRR14491929 | 179-D 8B1 HS | SRR14491897 | 179-J 10A2 HS | agrees |
| 179-I 7B1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491917_1.fastq.gz, GLDS-391_wgs_SRR14491917_2.fastq.gz | GLDS-391_wgs_SRR14491899_1.fastq.gz, GLDS-391_wgs_SRR14491899_2.fastq.gz | SAMN19102938 | SRR14491917 | 179-F 1A1 HS | SRR14491899 | 179-I 7B1 HS | agrees |
| 179-I 6A2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491911_1.fastq.gz, GLDS-391_wgs_SRR14491911_2.fastq.gz | GLDS-391_wgs_SRR14491904_1.fastq.gz, GLDS-391_wgs_SRR14491904_2.fastq.gz | SAMN19102937 | SRR14491911 | 179-F 10A1 HS | SRR14491904 | 179-I 6A2 HS | tied |
| 179-D 3C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491902_1.fastq.gz, GLDS-391_wgs_SRR14491902_2.fastq.gz | GLDS-391_wgs_SRR14491871_1.fastq.gz, GLDS-391_wgs_SRR14491871_2.fastq.gz | SAMN19102932 | SRR14491902 | 179-I 4D1 HS | SRR14491871 | 179-D 3C1 HS | tied |
| 179-D 8B1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491904_1.fastq.gz, GLDS-391_wgs_SRR14491904_2.fastq.gz | GLDS-391_wgs_SRR14491929_1.fastq.gz, GLDS-391_wgs_SRR14491929_2.fastq.gz | SAMN19102933 | SRR14491904 | 179-I 6A2 HS | SRR14491929 | 179-D 8B1 HS | tied |
| 179-A4 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491899_1.fastq.gz, GLDS-391_wgs_SRR14491899_2.fastq.gz | GLDS-391_wgs_SRR14491932_1.fastq.gz, GLDS-391_wgs_SRR14491932_2.fastq.gz | SAMN19102930 | SRR14491899 | 179-I 7B1 HS | SRR14491932 | 179-A4 HS | agrees |
| 179-C6.1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491897_1.fastq.gz, GLDS-391_wgs_SRR14491897_2.fastq.gz | GLDS-391_wgs_SRR14491887_1.fastq.gz, GLDS-391_wgs_SRR14491887_2.fastq.gz | SAMN19102931 | SRR14491897 | 179-J 10A2 HS | SRR14491887 | 179-C6.1 HS | agrees |
| 179-K 6B2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491925_1.fastq.gz, GLDS-391_wgs_SRR14491925_2.fastq.gz | GLDS-391_wgs_SRR14491890_1.fastq.gz, GLDS-391_wgs_SRR14491890_2.fastq.gz | SAMN19102943 | SRR14491925 | 179-D 9B4 HS | SRR14491890 | 179-K 6B2 HS | agrees |
| 179-K 6B5 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491890_1.fastq.gz, GLDS-391_wgs_SRR14491890_2.fastq.gz | GLDS-391_wgs_SRR14491889_1.fastq.gz, GLDS-391_wgs_SRR14491889_2.fastq.gz | SAMN19102944 | SRR14491890 | 179-K 6B2 HS | SRR14491889 | 179-K 6B5 HS | agrees |
| 179-K 7B3 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491889_1.fastq.gz, GLDS-391_wgs_SRR14491889_2.fastq.gz | GLDS-391_wgs_SRR14491886_1.fastq.gz, GLDS-391_wgs_SRR14491886_2.fastq.gz | SAMN19102945 | SRR14491889 | 179-K 6B5 HS | SRR14491886 | 179-K 7B3 HS | agrees |
| 179-D 9B4 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491886_1.fastq.gz, GLDS-391_wgs_SRR14491886_2.fastq.gz | GLDS-391_wgs_SRR14491925_1.fastq.gz, GLDS-391_wgs_SRR14491925_2.fastq.gz | SAMN19102942 | SRR14491886 | 179-K 7B3 HS | SRR14491925 | 179-D 9B4 HS | agrees |
| 179-K 10A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491931_1.fastq.gz, GLDS-391_wgs_SRR14491931_2.fastq.gz | GLDS-391_wgs_SRR14491881_1.fastq.gz, GLDS-391_wgs_SRR14491881_2.fastq.gz | SAMN19102913 | SRR14491931 | 179-B9C HS | SRR14491881 | 179-K 10A1 HS | agrees |
| 179-B9C HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491881_1.fastq.gz, GLDS-391_wgs_SRR14491881_2.fastq.gz | GLDS-391_wgs_SRR14491931_1.fastq.gz, GLDS-391_wgs_SRR14491931_2.fastq.gz | SAMN19102911 | SRR14491881 | 179-K 10A1 HS | SRR14491931 | 179-B9C HS | agrees |
| 179-I 5A2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491898_1.fastq.gz, GLDS-391_wgs_SRR14491898_2.fastq.gz | GLDS-391_wgs_SRR14491903_1.fastq.gz, GLDS-391_wgs_SRR14491903_2.fastq.gz | SAMN19102956 | SRR14491898 | 179-C4.1 HS | SRR14491903 | 179-I 5A2 HS | tied |
| 179-I 6A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491870_1.fastq.gz, GLDS-391_wgs_SRR14491870_2.fastq.gz | GLDS-391_wgs_SRR14491900_1.fastq.gz, GLDS-391_wgs_SRR14491900_2.fastq.gz | SAMN19102957 | SRR14491870 | 179-D 5C1 HS | SRR14491900 | 179-I 6A1 HS | tied |
| 179-I 8A1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491928_1.fastq.gz, GLDS-391_wgs_SRR14491928_2.fastq.gz | GLDS-391_wgs_SRR14491895_1.fastq.gz, GLDS-391_wgs_SRR14491895_2.fastq.gz | SAMN19102958 | SRR14491928 | 179-D 6C1 HS | SRR14491895 | 179-I 8A1 HS | tied |
| 179-C4.1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491927_1.fastq.gz, GLDS-391_wgs_SRR14491927_2.fastq.gz | GLDS-391_wgs_SRR14491898_1.fastq.gz, GLDS-391_wgs_SRR14491898_2.fastq.gz | SAMN19102948 | SRR14491927 | 179-D 7D1 HS | SRR14491898 | 179-C4.1 HS | tied |
| 179-D 5C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491926_1.fastq.gz, GLDS-391_wgs_SRR14491926_2.fastq.gz | GLDS-391_wgs_SRR14491870_1.fastq.gz, GLDS-391_wgs_SRR14491870_2.fastq.gz | SAMN19102949 | SRR14491926 | 179-D 9B1 HS | SRR14491870 | 179-D 5C1 HS | tied |
| 179-E 4C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491930_1.fastq.gz, GLDS-391_wgs_SRR14491930_2.fastq.gz | GLDS-391_wgs_SRR14491920_1.fastq.gz, GLDS-391_wgs_SRR14491920_2.fastq.gz | SAMN19102954 | SRR14491930 | 179-D 9B3 HS | SRR14491920 | 179-E 4C1 HS | tied |
| 179-E 7A2 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491920_1.fastq.gz, GLDS-391_wgs_SRR14491920_2.fastq.gz | GLDS-391_wgs_SRR14491918_1.fastq.gz, GLDS-391_wgs_SRR14491918_2.fastq.gz | SAMN19102955 | SRR14491920 | 179-E 4C1 HS | SRR14491918 | 179-E 7A2 HS | tied |
| 179-D 9B1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491918_1.fastq.gz, GLDS-391_wgs_SRR14491918_2.fastq.gz | GLDS-391_wgs_SRR14491926_1.fastq.gz, GLDS-391_wgs_SRR14491926_2.fastq.gz | SAMN19102952 | SRR14491918 | 179-E 7A2 HS | SRR14491926 | 179-D 9B1 HS | tied |
| 179-D 7D1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491903_1.fastq.gz, GLDS-391_wgs_SRR14491903_2.fastq.gz | GLDS-391_wgs_SRR14491927_1.fastq.gz, GLDS-391_wgs_SRR14491927_2.fastq.gz | SAMN19102951 | SRR14491903 | 179-I 5A2 HS | SRR14491927 | 179-D 7D1 HS | tied |
| 179-D 6C1 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491900_1.fastq.gz, GLDS-391_wgs_SRR14491900_2.fastq.gz | GLDS-391_wgs_SRR14491928_1.fastq.gz, GLDS-391_wgs_SRR14491928_2.fastq.gz | SAMN19102950 | SRR14491900 | 179-I 6A1 HS | SRR14491928 | 179-D 6C1 HS | tied |
| 179-D 9B3 HS | OSD-391 | a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt | Raw Data File | GLDS-391_wgs_SRR14491895_1.fastq.gz, GLDS-391_wgs_SRR14491895_2.fastq.gz | GLDS-391_wgs_SRR14491930_1.fastq.gz, GLDS-391_wgs_SRR14491930_2.fastq.gz | SAMN19102953 | SRR14491895 | 179-I 8A1 HS | SRR14491930 | 179-D 9B3 HS | tied |

Table file: [R2-040_OSD-391_runs.csv](../tables/R2-040_OSD-391_runs.csv)

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** The first 6,000 reads of each readable NASA file best match an assembly of the isolate that ENA gives the run in 23 of the 45 readable rows whose run ENA gives to another isolate (the 46th, '179-K 3C3 HS', could not be read); the other 22 are ties between isolates of one species, so this line supports the archive in part.

## How we know

The BioSample accession in NASA's sample table matches the isolate name in all 63 rows, while the run does not in 46. We take the archive's assignment of runs to isolates as the reference. For 23 of the 46 rows the read comparison under tests agrees with it, for 22 it could not separate the isolates and for 1 the files could not be read; for those 23 rows nothing independent of the archive decides which isolate a run belongs to, and the archive could itself be the side in error.

## What is built on it

No NASA processed table uses this value. No processed table exists for this study; a user who downloads the reads that the assay table names for an isolate receives, per ENA, another isolate's reads in 46 of 63 rows, always from an isolate of the same species.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed against ENA: 46 of 63 isolates have a run that ENA gives to another isolate. |
| Second, independent check | Confirmed. A second derivation from the ENA read-run records of project PRJNA728748 (90 runs) and NASA's assay table, for all 63 rows, found 46 rows whose run ENA gives to another isolate and 17 whose run ENA gives to the isolate itself. It also found NASA's BioSample column in agreement with the archive's BioSample of the isolate in 63 of 63 rows, and in all 46 rows the displaced run belongs to an isolate of the same species. |
| Defence review | Stands. The review found NASA's BioSample column consistent with the named isolate in 63 of 63 rows and the run column inconsistent in 46, all within the same species. The review gave the NCBI assembly column as consistent in 62 or 63 of 63 rows; we recomputed it on 20 December 2026 (UTC) from NCBI's assembly records and ENA: 62 of 63. The rows '179-I 9D2 HS' and '179-K 3C3 HS' list the same assembly, GCF_019037255.1, which belongs to BioSample SAMN19102897, the BioSample that NASA lists for '179-I 9D2 HS'. |
| Read-level comparison | 62 of 63 rows were tested; the files of the 63rd row ('179-K 3C3 HS') could not be read. For the 62 rows, each NASA file is the run NASA attaches, and 45 of those 62 are not the isolate's own run in ENA. Only the first 350 KB of each file was compared, read by read in order, with the archive's runs; this cannot show which isolate a run belongs to. In a second comparison the first 6,000 reads of each file were compared with the 63 assemblies NASA lists, as the share of sampled 21-base sequences of the reads that occur in an assembly. The best-matching assembly was that of the isolate ENA gives the run in 23 of 45 disputed rows and 14 of 17 control rows. In the other 25 rows (22 disputed, 3 control) the best and second-best assembly differed by less than 0.02 in that share, so the test cannot separate isolates of one species. In none of the 45 disputed rows was the assembly carrying NASA's name for the row the best match outside such a tie. In two tied disputed rows, '179-I 9D2 HS' and '179-K 7B4 HS', the assembly carrying NASA's name is nominally the best match, with a margin of 0.0002 in the first and an exact tie in the second. |
| Script on the live record | Read on 20 December 2026 (UTC): reproduced; 46 of 63 listed runs have an ENA sample alias different from the isolate they are listed for. |

## Limits

All 46 displaced runs belong to isolates of the same species, so species-level analyses survive. The read-to-assembly comparison cannot separate isolates of one species in 25 of the 62 rows read; it supports the archive's isolate only in the other 37 rows (23 disputed, 14 control). For the 23 disputed rows that it did not decide (22 tied, 1 unreadable) the assignment rests on the archive's sample aliases alone, and the archive could itself be in error.

## Check it yourself

1. Open a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt of OSD-391 and find the row '179-I 9D2 HS': column 'Raw Data File' is 'GLDS-391_wgs_SRR14491921_1.fastq.gz, GLDS-391_wgs_SRR14491921_2.fastq.gz'.
2. Open run SRR14491921 in ENA: its sample is SAMN19102896 with sample alias '179-D 10A1 HS'.
3. Open BioSample SAMN19102897 (the accession in s_GLDS-391.txt, column 'Comment[BioSample accession ]', for '179-I 9D2 HS'): strain '179-I 9D2 HS'; ENA lists its run as SRR14491894.
4. In the same assay table read column 'Parameter Value[NCBI Assembly Accession]' for '179-I 9D2 HS' and '179-K 3C3 HS': both 'GCF_019037255.1'. On NCBI Assembly, GCF_019037255.1 is the assembly of BioSample SAMN19102897; the assembly of SAMN19102898 is GCF_019036945.1.

## Correction requested

In a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt, column 'Raw Data File', for each of the 46 rows listed in further-findings/tables/R2-040_OSD-391_runs.csv (row key: 'Sample Name'), replace the present pair of files with the pair of the run that ENA gives that isolate's BioSample. Example: row '179-I 9D2 HS' (BioSample SAMN19102897) now has 'GLDS-391_wgs_SRR14491921_1.fastq.gz, GLDS-391_wgs_SRR14491921_2.fastq.gz' and should have 'GLDS-391_wgs_SRR14491894_1.fastq.gz, GLDS-391_wgs_SRR14491894_2.fastq.gz'. The other 17 rows need no change. In the same table, column 'Parameter Value[NCBI Assembly Accession]', row '179-K 3C3 HS': present 'GCF_019037255.1', requested 'GCF_019036945.1', the assembly that NCBI Assembly lists for its BioSample SAMN19102898 (record read on 20 December 2026 (UTC)); the derived assembly columns of that row (total length, contigs, N50 and the others) should then be checked against that assembly. Republish the assay table.

## Open for the depositing laboratory

Confirmation by the depositors (BioProject PRJNA728748) that ENA's sample aliases give the isolate of each run, for example that run SRR14491921 is isolate '179-D 10A1 HS' and run SRR14491894 is isolate '179-I 9D2 HS'. For 23 of the 46 rows the read comparison agrees with the archive; for the other 23 the archive alone gives the isolate.

## Script and evidence

Script on the live record: [OSD-391_runs_belong_to_other_isolates.py](../../verification-kit/OSD-391_runs_belong_to_other_isolates.py). Evidence sheets: [A09.md](../evidence/fourth-batch/claims/A09.md), [E7.md](../evidence/fourth-batch-x8/claims/E7.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
