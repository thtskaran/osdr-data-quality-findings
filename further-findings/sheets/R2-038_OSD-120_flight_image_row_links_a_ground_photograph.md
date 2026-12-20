# R2-038, 1 of 89 image rows links a ground-control plate photograph to a flight sample

*Finding R2-038 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-038 |
| Working id (needed only to find the evidence files) | LP07 |
| Studies | [OSD-120](https://osdr.nasa.gov/bio/repo/data/studies/OSD-120) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-120_flight_image_row_links_a_ground_photograph.py](../../verification-kit/OSD-120_flight_image_row_links_a_ground_photograph.py) |
| Evidence sheets | [LP07.md](../evidence/label-reading/verification_P/claims/LP07.md) |

## What is wrong

In the image-analysis assay table of OSD-120, the row of the flight sample Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13 (Col-0 PhyD, dark-grown, spaceflight) links a photograph named for a different sample, the ground-control WS sample GSM2493773, and taken with the ground camera. The sample's own two photographs (image1 and image2) are on NASA's file list, and NASA's curation workbook in the same study names image2 for this row.

## Where

Study OSD-120 (its photograph files are named LSDS-33), assay table a_OSD-120_image-analysis_photography_cara.txt, column 'Parameter Value[Raw image files]'; 1 of the 89 rows that link a photograph (90 rows in all): Sample Name Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13.

## What NASA's record says

The row gives Parameter Value[Raw image files] 'LSDS-33_morphometric-photography_Atha_Ws_root_GC_dark_Rep3_GSM2493773_Day13_image2.jpg' and Parameter Value[Camera Make And Model] 'Nikon D3S'. NASA's curation workbook OSD-120_sup_images_correlated-08-June-2023.xlsx, tab 'Final-Assay-Table', row of the same sample, gives 'LSDS-33_morphometric-photography_Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13_image2.jpg'; its tab 'Images' assigns plate CDK13109 (Nikon D3S, 2014-05-13) to GSM2493794 and plate CDK13143 (Panasonic DMC-ZS3, 2014-05-14) to GSM2493773.

## What the independent source says

GEO series GSE94983, read on 19 December 2026 (UTC): GSM2493794 is 'Dark grown, Spaceflight, PhyD Rep3' and GSM2493773 is 'Dark grown, Ground Control, WS Rep3'. The camera data embedded in the linked file, as served by NASA, read 'DMC-ZS3' (Panasonic) and '2014:05:14 07:50:03'; those embedded in the sample's own photograph LSDS-33_morphometric-photography_Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13_image2.jpg read 'NIKON D3S' and '2014:05:13 15:47:44'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

NASA's own curation workbook links the sample's own photograph. The linked file's name and its embedded camera data belong to the ground plate, and the row's own camera field names the flight camera. The error is therefore in the file name in the assay table.

## What is built on it

No NASA processed table uses this value. The RNA-seq SampleTable file GLDS-120_rna_seq_SampleTable_GLbulkRNAseq.csv places GSM2493794 in 'Col.0.PhyD...Space.Flight...Dark.Treatment' and GSM2493773 in 'Wassilewskija.ecotype...Ground.Control...Dark.Treatment', and NASA publishes no processed morphometric result. A user who measures plants from the image assay table would measure a ground-control WS plate as the flight Col-0 PhyD sample.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 1 of the 89 image rows that link a photograph names another sample's file; NASA's curation workbook gives the right file, and both of this sample's own photographs are on NASA's file list. |
| Blind check | A separate run of the tool, asked to compare the sample accession and image file of each image row with NASA's curation workbook and GEO and not told what we had found, reported the same row (1 of 89 rows that carry a file) and the same correction from the workbook. |
| Defence review | Stands. The camera data inside the linked file (Panasonic DMC-ZS3, 14 May 2014) are those of the ground camera, while the row names a Nikon D3S and the sample's own photograph was taken with a Nikon D3S on 13 May 2014. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: exactly one image row names a photograph of another sample (the flight sample GSM2493794 lists the ground sample GSM2493773's photograph). Finding reproduced. |

## Limits

None.

## Check it yourself

1. Open a_OSD-120_image-analysis_photography_cara.txt from the OSD-120 metadata archive, second-to-last row (Sample Name Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13): Parameter Value[Raw image files] 'LSDS-33_morphometric-photography_Atha_Ws_root_GC_dark_Rep3_GSM2493773_Day13_image2.jpg'; Parameter Value[Camera Make And Model] 'Nikon D3S'.
2. Open OSD-120_sup_images_correlated-08-June-2023.xlsx from the same study, tab 'Final-Assay-Table', row of the same sample: Raw Image Files 'LSDS-33_morphometric-photography_Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13_image2.jpg'.
3. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM2493773: 'Dark grown, Ground Control, WS Rep3'; GSM2493794: 'Dark grown, Spaceflight, PhyD Rep3'.

## Correction requested

In a_OSD-120_image-analysis_photography_cara.txt, row Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13, set Parameter Value[Raw image files] from 'LSDS-33_morphometric-photography_Atha_Ws_root_GC_dark_Rep3_GSM2493773_Day13_image2.jpg' to 'LSDS-33_morphometric-photography_Atha_Col-0-PhyD_root_FLT_dark_Rep3_GSM2493794_Day13_image2.jpg', as in NASA's curation workbook. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-120_flight_image_row_links_a_ground_photograph.py](../../verification-kit/OSD-120_flight_image_row_links_a_ground_photograph.py). Evidence sheets: [LP07.md](../evidence/label-reading/verification_P/claims/LP07.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
