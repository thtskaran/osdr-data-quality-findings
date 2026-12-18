# X4-L. OSD-970 (RT-PCR): Extract Name vs Sample Name; Ct file format

## Claim as given
In the assay table the Extract Name does not match the Sample Name in 12 of 16 rows and appears to be the animal list of sister OSD-969; the file `GLDS-790_RT-PCR_WAT_Ct-values.csv` is an Excel workbook.

## What I would see if it were false
Matching names; a text CSV.

## What NASA's record says today
Live ISA zip of 970 and 969 identical to local. File list (live): `GLDS-790_RT-PCR_WAT_Ct-values.csv`, 25202 bytes, `date_updated` 2026-03-04. First four bytes of the live download = `PK\003\004` (zip/OOXML). Local copy: `file` reports "Microsoft Excel 2007+", one sheet "Sheet1", 89 rows x 18 columns (header: Position, Symbol, 16 sample columns). Content-Type of the redirect is XML/binary, not text/csv. OSD-969's Ct file is a real CSV.
Assay table `a_OSD-970_...real-time-pcr...txt` (16 rows): Sample Name Ground ctl #33..#40 and Flight #23..#30; Extract Name Ground ctl #31, 32, 34, 35, 36, 37, 38, 39 and Flight #21, 22, 23, 25, 27, 28, 29, 30. Mismatched rows: all 8 ground rows plus flight rows #23, #24, #25, #26 = 12 of 16; matching: flight #27-#30.

## What the original deposit says
OSD-969's assay table lists exactly these animals (Ground ctl #31, 32, 34-39; Flight #21, 22, 23, 25, 27-30) with Extract Name = Sample Name; in OSD-970 the sample table (Source RR1_GC_M33-40, RR1_FLT_M23-30) and the data columns of the Ct workbook (Ground ctl #33-#40, Flight #23-#30) agree with the Sample Names. So the Extract Name column of 970 is a copy of 969's list.

## Method
`checks/l_970.py`, `l_ct.py` (copy workbook to .xlsx and open with openpyxl; compare columns).

## Result
12/16 confirmed; Extract Name set equals 969's sample set exactly; Ct file confirmed Excel.

## Innocent explanations considered
Different extracts pooled to a sample: no, Extract list identical to 969's animals and the data columns use the Sample Names.

## Verdict
CONFIRMED (both parts).

## Who appears to be wrong
NASA's metadata record of OSD-970 (assay table copied from 969); file naming by NASA/depositor.

## Correction to request
`a_OSD-970_...txt` `Extract Name` = `Sample Name` for all 16 rows (12 changes). Rename `GLDS-790_RT-PCR_WAT_Ct-values.csv` to `.xlsx` (and update `Raw Data File` column) or convert it to CSV like 969.

## Five-minute check
Open the 970 assay table; compare the first two columns. Rename the Ct file to .xlsx and open it.

## Confidence
High.

## Scripts and outputs
`checks/l_970.py/.out`, `l_ct.py/.out`.
