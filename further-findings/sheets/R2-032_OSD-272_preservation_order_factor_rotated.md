# R2-032, 'Factor Value[Order of Preservation]' differs from NASA's run sheet in 15 of 58 OSD-272 samples

*Finding R2-032 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-032 |
| Working id (needed only to find the evidence files) | A15 |
| Studies | [OSD-272](https://osdr.nasa.gov/bio/repo/data/studies/OSD-272) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-272_preservation_order_factor_rotated.py](../../verification-kit/OSD-272_preservation_order_factor_rotated.py) |
| Evidence sheets | [A15.md](../evidence/fourth-batch/claims/A15.md) |

## What is wrong

In the sample table, 15 of 58 samples carry the 'Order of Preservation' value of the next set instead of their own, taking the sets in the order First set, Second set, Third set, Fourth set, Dry Ice Control Set, Liquid Nitrogen Control Set and passing over any set that the sample's series (I_, PCar_ or WCar_) does not have. The Liquid Nitrogen control sample of the I_ series and of the PCar_ series carries the value of the first set; the three Liquid Nitrogen control samples of the WCar_ series are not among the 15. NASA's run sheet and NASA's SampleTable file use the unshifted values for the same 15 samples. In all 15, the set written in the sample name (for example 'FirstSet' in 'Mmus_C57-6J_SPL_I_GF_FirstSet_Rep4_M4') is the set that the run sheet gives.

## Where

Study OSD-272, sample table s_OSD-272.txt, column 'Factor Value[Order of Preservation]'. 15 of 58 rows, one sample in each set that is affected: 4 rows of the I_ series (I_GF_FirstSet_Rep4_M4, I_GF_SecondSet_Rep4_M7, I_GF_ThirdSet_Rep4_M25, I_LN2_CTRLSet_Rep4_M9), 6 rows of the PCar_ series (one in each of its six sets, PCar_CryoC_FirstSet_Rep3_M57 to PCar_LN2_CTRLSet_Rep4_M70 in the list under the correction) and 5 rows of the WCar_ series (one in each of its first five sets, WCar_CryoC_FirstSet_Rep4_M83 to WCar_DI_CTRLSet_Rep4_M77 in the same list). All 15 rows are in further-findings/tables/R2-032_OSD-272_order_of_preservation.csv. Sample names in the files carry the prefix 'Mmus_C57-6J_SPL_'.

## What NASA's record says

For Mmus_C57-6J_SPL_I_GF_FirstSet_Rep4_M4 the sample table says 'Second set of animals processed in a day of operations'. For Mmus_C57-6J_SPL_I_GF_SecondSet_Rep4_M7 it says 'Third set of animals processed in a day of operations'. For Mmus_C57-6J_SPL_I_GF_ThirdSet_Rep4_M25 it says 'Liquid Nitrogen Control Set'. For Mmus_C57-6J_SPL_I_LN2_CTRLSet_Rep4_M9 it says 'First set of animals processed in a day of operations'. The other 11 rows follow the same shift.

## What the independent source says

No independent source was used. NASA's own run sheet GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv, column 'Factor Value[Order of Preservation]', gives 'First set of animals processed in a day of operations', 'Second set of animals processed in a day of operations', 'Third set of animals processed in a day of operations' and 'Liquid Nitrogen Control Set' for the four samples above. NASA's SampleTable file GLDS-272_rna_seq_SampleTable_GLbulkRNAseq.csv gives the same sets for them.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-032_OSD-272_order_of_preservation.csv](../tables/R2-032_OSD-272_order_of_preservation.csv).

| row_key_sample_name | study | file | column | present_value | requested_value | source_name | set_written_in_sample_name | requested_value_taken_from |
|---|---|---|---|---|---|---|---|---|
| Mmus_C57-6J_SPL_I_GF_FirstSet_Rep4_M4 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Second set of animals processed in a day of operations | First set of animals processed in a day of operations | M4 | FirstSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_I_GF_SecondSet_Rep4_M7 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Third set of animals processed in a day of operations | Second set of animals processed in a day of operations | M7 | SecondSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_I_GF_ThirdSet_Rep4_M25 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Liquid Nitrogen Control Set | Third set of animals processed in a day of operations | M25 | ThirdSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_I_LN2_CTRLSet_Rep4_M9 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | First set of animals processed in a day of operations | Liquid Nitrogen Control Set | M9 | LN2_CTRLSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_CryoC_FirstSet_Rep3_M57 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Second set of animals processed in a day of operations | First set of animals processed in a day of operations | M57 | FirstSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_CryoC_SecondSet_Rep4_M81 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Third set of animals processed in a day of operations | Second set of animals processed in a day of operations | M81 | SecondSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_CryoC_ThirdSet_Rep3_M59 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Fourth set of animals processed in a day of operations | Third set of animals processed in a day of operations | M59 | ThirdSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_CryoC_FourthSet_Rep4_M72 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Dry Ice Control Set | Fourth set of animals processed in a day of operations | M72 | FourthSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_DI_CTRLSet_Rep3_M67 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Liquid Nitrogen Control Set | Dry Ice Control Set | M67 | DI_CTRLSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_PCar_LN2_CTRLSet_Rep4_M70 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | First set of animals processed in a day of operations | Liquid Nitrogen Control Set | M70 | LN2_CTRLSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_WCar_CryoC_FirstSet_Rep4_M83 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Second set of animals processed in a day of operations | First set of animals processed in a day of operations | M83 | FirstSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_WCar_CryoC_SecondSet_Rep4_M62 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Third set of animals processed in a day of operations | Second set of animals processed in a day of operations | M62 | SecondSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_WCar_CryoC_ThirdSet_Rep3_M46 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Fourth set of animals processed in a day of operations | Third set of animals processed in a day of operations | M46 | ThirdSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_WCar_CryoC_FourthSet_Rep3_M73 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Dry Ice Control Set | Fourth set of animals processed in a day of operations | M73 | FourthSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |
| Mmus_C57-6J_SPL_WCar_DI_CTRLSet_Rep4_M77 | OSD-272 | s_OSD-272.txt | Factor Value[Order of Preservation] | Liquid Nitrogen Control Set | Dry Ice Control Set | M77 | DI_CTRLSet | GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv |

Table file: [R2-032_OSD-272_order_of_preservation.csv](../tables/R2-032_OSD-272_order_of_preservation.csv)

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The sample table s_OSD-272.txt is the only one of three NASA files that differs. In all 15 rows the set written in the sample name agrees with the run sheet and the SampleTable file and not with the sample table. No source outside NASA was found that says which set an animal belonged to, so the comparison is the sample-table column against the sample names, the run sheet and the SampleTable file. The sample names could in principle themselves carry the wrong set.

## What is built on it

No NASA processed table uses this value. The SampleTable file used for NASA's processed results, GLDS-272_rna_seq_SampleTable_GLbulkRNAseq.csv, follows the run sheet. A user who groups samples by the sample-table factor gets 15 samples in the wrong group.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 15 of 58 rows differ between the sample table and the run sheet. |
| Blind check | Confirmed. A blind check (a separate run of the tool that was not told our finding) compared the sample table with the run sheet and the SampleTable file and found the same 15 of 58 rows; it also found that the set written in the sample name agrees with the run sheet and the SampleTable file in 58 of 58 rows. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service: 15 of 58 rows have a sample-table value that differs from the run sheet. |

## Limits

No source independent of NASA was used. We take as correct the value in NASA's run sheet and SampleTable file, which agree with each other and with the set written in the sample name in 58 of 58 rows; the sample names could themselves carry the wrong set.

## Check it yourself

1. Open s_OSD-272.txt and filter 'Sample Name' for 'I_GF_FirstSet_Rep4_M4'; read 'Factor Value[Order of Preservation]': 'Second set of animals processed in a day of operations'.
2. Open GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv and read 'Factor Value[Order of Preservation]' for the same sample: 'First set of animals processed in a day of operations'.
3. Repeat for I_GF_ThirdSet_Rep4_M25 (sample table 'Liquid Nitrogen Control Set', run sheet 'Third set of animals processed in a day of operations').

## Correction requested

In s_OSD-272.txt, column 'Factor Value[Order of Preservation]', rows keyed by 'Sample Name', set the value to the one in GLDS-272_rna_seq_bulkRNASeq_v2_runsheet.csv for the same sample: Mmus_C57-6J_SPL_I_GF_FirstSet_Rep4_M4: present 'Second set of animals processed in a day of operations', requested 'First set of animals processed in a day of operations'; Mmus_C57-6J_SPL_I_GF_SecondSet_Rep4_M7: present 'Third set of animals processed in a day of operations', requested 'Second set of animals processed in a day of operations'; Mmus_C57-6J_SPL_I_GF_ThirdSet_Rep4_M25: present 'Liquid Nitrogen Control Set', requested 'Third set of animals processed in a day of operations'; Mmus_C57-6J_SPL_I_LN2_CTRLSet_Rep4_M9: present 'First set of animals processed in a day of operations', requested 'Liquid Nitrogen Control Set'; Mmus_C57-6J_SPL_PCar_CryoC_FirstSet_Rep3_M57: present 'Second set of animals processed in a day of operations', requested 'First set of animals processed in a day of operations'; Mmus_C57-6J_SPL_PCar_CryoC_SecondSet_Rep4_M81: present 'Third set of animals processed in a day of operations', requested 'Second set of animals processed in a day of operations'; Mmus_C57-6J_SPL_PCar_CryoC_ThirdSet_Rep3_M59: present 'Fourth set of animals processed in a day of operations', requested 'Third set of animals processed in a day of operations'; Mmus_C57-6J_SPL_PCar_CryoC_FourthSet_Rep4_M72: present 'Dry Ice Control Set', requested 'Fourth set of animals processed in a day of operations'; Mmus_C57-6J_SPL_PCar_DI_CTRLSet_Rep3_M67: present 'Liquid Nitrogen Control Set', requested 'Dry Ice Control Set'; Mmus_C57-6J_SPL_PCar_LN2_CTRLSet_Rep4_M70: present 'First set of animals processed in a day of operations', requested 'Liquid Nitrogen Control Set'; Mmus_C57-6J_SPL_WCar_CryoC_FirstSet_Rep4_M83: present 'Second set of animals processed in a day of operations', requested 'First set of animals processed in a day of operations'; Mmus_C57-6J_SPL_WCar_CryoC_SecondSet_Rep4_M62: present 'Third set of animals processed in a day of operations', requested 'Second set of animals processed in a day of operations'; Mmus_C57-6J_SPL_WCar_CryoC_ThirdSet_Rep3_M46: present 'Fourth set of animals processed in a day of operations', requested 'Third set of animals processed in a day of operations'; Mmus_C57-6J_SPL_WCar_CryoC_FourthSet_Rep3_M73: present 'Dry Ice Control Set', requested 'Fourth set of animals processed in a day of operations'; Mmus_C57-6J_SPL_WCar_DI_CTRLSet_Rep4_M77: present 'Liquid Nitrogen Control Set', requested 'Dry Ice Control Set'. No processed table needs regenerating.

## Open for the depositing laboratory

Confirmation by the depositing laboratory of the order-of-preservation set of the 15 samples listed, which the sample names and NASA's run sheet give as in the requested values.

## Script and evidence

Script on the live record: [OSD-272_preservation_order_factor_rotated.py](../../verification-kit/OSD-272_preservation_order_factor_rotated.py). Evidence sheets: [A15.md](../evidence/fourth-batch/claims/A15.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
