# R2-057, One collection date, 06-Feb-2017, for all 96 samples of OSD-794; the paper gives 11 dates

*Finding R2-057 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-057 |
| Working id (needed only to find the evidence files) | LB13 |
| Studies | [OSD-794](https://osdr.nasa.gov/bio/repo/data/studies/OSD-794) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-794_one_collection_date_for_96_samples.py](../../verification-kit/OSD-794_one_collection_date_for_96_samples.py) |
| Evidence sheets | [LB13.md](../evidence/label-reading/verification_B/claims/LB13.md) |

## What is wrong

Table 1 of the paper that describes these samples gives the sampling date of each of the 96 sample IDs: 11 different days between 12/14/2016 and 6/26/2017, and 2/6/2017 only for the 10 samples of SET-3. s_OSD-794.txt gives Comment[Collection Date] '06-Feb-2017' for all 96 samples, so its date differs from the paper's for 86 of 96 samples (for example JC-018: paper 12/28/2016, NASA '06-Feb-2017'; JC-004: paper 3/15/2017, NASA '06-Feb-2017'). The paper's dates for every row are in the repository table named under "Where".

## Where

Study OSD-794, sample table s_OSD-794.txt, column 'Comment[Collection Date]', 86 of 96 rows: every row except the 10 SET-3 samples JC-003, JC-014, JC-020, JC-025, JC-046, JC-051, JC-062, JC-068, JC-073 and JC-094. The per-sample dates, paper against NASA, are in the repository table further-findings/tables/R2-057_OSD-794_collection_dates.csv.

## What NASA's record says

'06-Feb-2017' in each of the 96 rows, for example Source Name 'JC-018' (Sample Name 'SRX5952027') and Source Name 'JC-025' (Sample Name 'SRX5952025').

## What the independent source says

The paper Danko et al., 'Characterization of Spacesuit Associated Microbial Communities and Their Implications for NASA Missions', Front Microbiol 2021;12:608478 (PMID 34394013, PMC8358432), says 'Over a period of 7 months between December 2016 and June 2017, 176 spacesuits, environmental control, and floor samples were collected during eight sampling time periods at JSC.' Its Table 1 lists each 'Metagenome sample ID' with a set and a 'Sampling date', for example JC-018 (SET-1) '12/28/2016' and JC-025 (SET-3) '2/6/2017'. The BioSample records of BioProject PRJNA545796, read through the ENA run table, give 13 different collection dates; for JC-018 (SAMN11931038) it is '2016-12-16'. The BioSample date equals the paper's for 78 of 96 samples.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-057_OSD-794_collection_dates.csv](../tables/R2-057_OSD-794_collection_dates.csv).

| row_key_source_name | sample_name | study | file | column | present_value | requested_value_paper_Table1 | paper_Table1_sampling_date_iso | paper_Table1_set | biosample | biosample_collection_date_via_ENA | paper_and_biosample_agree |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JC-026 | SRX5952026 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931046 | 2017-03-15 | yes |
| JC-018 | SRX5952027 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931038 | 2016-12-16 | no |
| JC-017 | SRX5952028 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931037 | 2017-06-26 | yes |
| JC-016 | SRX5952029 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931036 | 2017-05-30 | yes |
| JC-015 | SRX5952030 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931035 | 2017-03-15 | yes |
| JC-013 | SRX5952032 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931033 | 2016-12-16 | no |
| JC-012 | SRX5952033 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931032 | 2017-06-26 | yes |
| JC-011 | SRX5952034 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931031 | 2017-06-12 | yes |
| JC-019 | SRX5952036 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931039 | 2016-12-16 | no |
| JC-096 | SRX5952037 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-Mar-2017 | 2017-03-16 | SET-5 | SAMN11931116 | 2017-03-16 | yes |
| JC-095 | SRX5952038 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931115 | 2017-03-15 | yes |
| JC-093 | SRX5952040 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931113 | 2016-12-14 | yes |
| JC-092 | SRX5952041 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931112 | 2016-12-28 | yes |
| JC-091 | SRX5952042 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931111 | 2017-06-26 | yes |
| JC-089 | SRX5952043 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931109 | 2017-05-30 | yes |
| JC-090 | SRX5952044 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Jun-2017 | 2017-06-14 | SET-6 | SAMN11931110 | 2017-06-14 | yes |
| JC-081 | SRX5952045 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931101 | 2017-06-26 | yes |
| JC-082 | SRX5952046 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931102 | 2016-12-28 | yes |
| JC-083 | SRX5952047 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931103 | 2017-03-15 | yes |
| JC-084 | SRX5952048 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931104 | 2017-05-30 | yes |
| JC-085 | SRX5952049 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931105 | 2017-06-26 | yes |
| JC-086 | SRX5952050 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931106 | 2016-12-28 | yes |
| JC-087 | SRX5952051 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931107 | 2016-12-14 | yes |
| JC-088 | SRX5952052 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931108 | 2017-03-15 | yes |
| JC-004 | SRX5952053 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931024 | 2017-03-15 | yes |
| JC-002 | SRX5952055 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931022 | 2016-12-16 | no |
| JC-001 | SRX5952056 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931021 | 2016-12-16 | no |
| JC-008 | SRX5952057 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931028 | 2017-06-08 | yes |
| JC-007 | SRX5952058 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931027 | 2017-05-30 | yes |
| JC-006 | SRX5952059 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-5 | SAMN11931026 | 2017-03-16 | no |
| JC-005 | SRX5952060 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-May-2017 | 2017-05-16 | SET-5 | SAMN11931025 | 2017-03-16 | no |
| JC-010 | SRX5952061 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931030 | 2017-06-12 | yes |
| JC-009 | SRX5952062 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931029 | 2017-06-08 | yes |
| JC-076 | SRX5952063 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-5 | SAMN11931096 | 2017-05-30 | yes |
| JC-075 | SRX5952064 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-May-2017 | 2017-05-16 | SET-5 | SAMN11931095 | 2017-05-16 | yes |
| JC-078 | SRX5952065 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931098 | 2017-06-08 | yes |
| JC-077 | SRX5952066 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931097 | 2017-05-30 | yes |
| JC-072 | SRX5952067 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931092 | 2016-12-14 | yes |
| JC-071 | SRX5952068 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931091 | 2016-12-28 | yes |
| JC-074 | SRX5952069 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931094 | 2017-03-15 | yes |
| JC-080 | SRX5952071 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931100 | 2017-06-12 | yes |
| JC-079 | SRX5952072 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931099 | 2017-06-12 | yes |
| JC-067 | SRX5952073 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931087 | 2016-12-14 | yes |
| JC-065 | SRX5952075 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931085 | 2017-06-26 | yes |
| JC-066 | SRX5952076 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931086 | 2016-12-28 | yes |
| JC-063 | SRX5952077 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931083 | 2017-03-15 | yes |
| JC-064 | SRX5952078 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931084 | 2017-05-30 | yes |
| JC-061 | SRX5952079 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931081 | 2016-12-28 | yes |
| JC-069 | SRX5952081 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931089 | 2017-03-15 | yes |
| JC-070 | SRX5952082 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931090 | 2017-05-30 | yes |
| JC-054 | SRX5952083 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-5 | SAMN11931074 | 2017-05-30 | yes |
| JC-053 | SRX5952084 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-May-2017 | 2017-05-16 | SET-5 | SAMN11931073 | 2017-05-16 | yes |
| JC-052 | SRX5952085 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931072 | 2017-03-15 | yes |
| JC-058 | SRX5952087 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931078 | 2017-06-12 | yes |
| JC-057 | SRX5952088 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931077 | 2017-06-08 | yes |
| JC-056 | SRX5952089 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931076 | 2017-06-08 | yes |
| JC-055 | SRX5952090 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931075 | 2017-05-30 | yes |
| JC-060 | SRX5952091 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931080 | 2017-06-26 | yes |
| JC-059 | SRX5952092 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931079 | 2017-06-12 | yes |
| JC-049 | SRX5952093 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931069 | 2016-12-28 | yes |
| JC-050 | SRX5952094 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931070 | 2016-12-14 | yes |
| JC-045 | SRX5952095 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931065 | 2016-12-16 | no |
| JC-047 | SRX5952097 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931067 | 2017-03-15 | yes |
| JC-048 | SRX5952098 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-Mar-2017 | 2017-03-16 | SET-5 | SAMN11931068 | 2017-03-16 | yes |
| JC-041 | SRX5952099 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931061 | 2017-05-30 | yes |
| JC-042 | SRX5952100 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Jun-2017 | 2017-06-14 | SET-6 | SAMN11931062 | 2017-06-14 | yes |
| JC-043 | SRX5952101 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931063 | 2017-05-16 | no |
| JC-044 | SRX5952102 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931064 | 2016-12-16 | no |
| JC-040 | SRX5952103 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931060 | 2017-03-15 | yes |
| JC-039 | SRX5952104 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931059 | 2016-12-16 | no |
| JC-032 | SRX5952105 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931052 | 2017-06-12 | yes |
| JC-031 | SRX5952106 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 12-Jun-2017 | 2017-06-12 | SET-6 | SAMN11931051 | 2017-06-12 | yes |
| JC-034 | SRX5952107 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931054 | 2016-12-16 | no |
| JC-033 | SRX5952108 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931053 | 2017-06-26 | yes |
| JC-036 | SRX5952109 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931056 | 2017-05-30 | yes |
| JC-035 | SRX5952110 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931055 | 2016-03-15 | no |
| JC-038 | SRX5952111 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931058 | 2016-12-16 | no |
| JC-037 | SRX5952112 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 26-Jun-2017 | 2017-06-26 | SET-7 | SAMN11931057 | 2017-06-26 | yes |
| JC-029 | SRX5952113 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931049 | 2017-05-30 | yes |
| JC-030 | SRX5952114 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 08-Jun-2017 | 2017-06-08 | SET-6 | SAMN11931050 | 2017-06-08 | yes |
| JC-023 | SRX5952115 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 28-Dec-2016 | 2016-12-28 | SET-1 | SAMN11931043 | 2016-12-16 | no |
| JC-024 | SRX5952116 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 14-Dec-2016 | 2016-12-14 | SET-2 | SAMN11931044 | 2016-12-16 | no |
| JC-021 | SRX5952117 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 15-Mar-2017 | 2017-03-15 | SET-4 | SAMN11931041 | 2017-03-15 | yes |
| JC-022 | SRX5952118 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-6 | SAMN11931042 | 2017-05-30 | yes |
| JC-027 | SRX5952119 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 16-May-2017 | 2017-05-16 | SET-5 | SAMN11931047 | 2017-03-16 | no |
| JC-028 | SRX5952120 | OSD-794 | s_OSD-794.txt | Comment[Collection Date] | 06-Feb-2017 | 30-May-2017 | 2017-05-30 | SET-5 | SAMN11931048 | 2017-03-16 | no |

Table file: [R2-057_OSD-794_collection_dates.csv](../tables/R2-057_OSD-794_collection_dates.csv)

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** For 68 of the 86 rows concerned, the paper's Table 1 and the BioSample record give the same date and NASA's date differs from it; for the other 18 rows the paper and the BioSample record disagree with each other and NASA's date equals neither. For the 10 SET-3 rows all three agree.

## How we know

NASA's single date equals the paper's for 10 of 96 samples and no per-sample source gives it for the rest. For 18 samples the BioSample date and the paper disagree (for example JC-035: BioSample '2016-03-15', paper '3/15/2017'), so the archive is also wrong for some samples; where the two disagree we take the paper's Table 1 as the reference, which is our judgement: it gives a date for every one of the 96 sample IDs, and the BioSample date of JC-035 ('2016-03-15') lies outside the December 2016 to June 2017 sampling period that the paper states.

## What is built on it

No NASA processed table uses this value. Collection date is a comment in the sample table and not a factor of any comparison.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: NASA gives one date for 96 samples, the BioSample records give 13 dates, and only the 10 SET-3 samples have 2017-02-06. |
| Blind check | In a blind check, a separate run of the tool, which was not told what we had found, was asked whether NASA's collection dates agree with the archive's, and found the same discrepancy: one date at NASA against several in the archive. |
| Defence review | A defence review, a separate run of the tool instructed to argue NASA's side, proposed that the date might be a deliberate study-level date; it equals the paper's date for only 10 of 96 samples, so the finding stands. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and ENA: NASA gives one date ('06-Feb-2017') for 96 samples, ENA gives 13 distinct dates, and 10 runs carry 2017-02-06; reproduced. |

## Limits

The paper's Table 1 is not machine-readable metadata, so we transcribed it; we read all 96 sample IDs and dates from it. The paper's date and the BioSample date disagree for 18 samples (SET-1: 7, SET-2: 5, SET-5: 4, SET-4: 1, SET-7: 1), so a single correct value for those needs the depositors. A single collection date on most rows of a study is not in itself a fault: columns of that kind occur in 13 other studies of NASA's records, and a date shared by samples collected together is legitimate. The finding rests on the paper's 11 dates, which differ from the field row by row.

## Check it yourself

1. Open s_OSD-794.txt and sort the column 'Comment[Collection Date]': it holds one value, '06-Feb-2017', in all 96 rows.
2. Open Table 1 of the paper (PMC8358432) and find 'JC-018': SET-1, sampling date '12/28/2016'. Find 'JC-025': SET-3, '2/6/2017'.
3. Open BioSample SAMN11931038 (sample name JC-018): collection date '2016-12-16'.

## Correction requested

In s_OSD-794.txt, column 'Comment[Collection Date]' (row key: Source Name), for 68 of the 86 rows concerned replace '06-Feb-2017' with the date that Table 1 of the paper and the BioSample record both give (example: JC-004, Sample Name 'SRX5952053', '15-Mar-2017'; all 86 rows are in further-findings/tables/R2-057_OSD-794_collection_dates.csv). For the other 18 rows (JC-001, JC-002, JC-005, JC-006, JC-013, JC-018, JC-019, JC-023, JC-024, JC-027, JC-028, JC-034, JC-035, JC-038, JC-039, JC-043, JC-044 and JC-045) the paper and the BioSample record disagree: we ask first for the depositors' confirmation; if NASA decides not to wait for the depositors, we suggest the date of Table 1 (example: JC-018, Sample Name 'SRX5952027', '28-Dec-2016', where the BioSample says '2016-12-16'), for the reason given under "Where the error is". The 10 SET-3 rows keep '06-Feb-2017'.

## Open for the depositing laboratory

Which date is right for the 18 samples where the paper's Table 1 and the BioSample record disagree.

## Script and evidence

Script on the live record: [OSD-794_one_collection_date_for_96_samples.py](../../verification-kit/OSD-794_one_collection_date_for_96_samples.py). Evidence sheets: [LB13.md](../evidence/label-reading/verification_B/claims/LB13.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
