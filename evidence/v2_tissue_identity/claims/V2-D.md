# V2-D  Liver studies: OSD-273 sample ..._WCar_CryoC_FirstSet_Rep4_M83 (lung) and OSD-379 sample RR8_LVR_GC_LAR_YNG_GL5 (muscle)

## Claim as given
OSD-273 (liver): `Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83` carries lung tissue. OSD-379 (liver, Rodent Research 8): `RR8_LVR_GC_LAR_YNG_GL5` carries muscle tissue.

## What I would see if it were false
Liver markers (Alb, Apoa2, Serpina1, Ahsg) dominate and lung genes (Ager, Cldn18, Aqp5) or skeletal-muscle genes (Myh4, Acta1, Atp2a1, Ckm) stay at the trace level of the other liver samples (liver samples of 17 studies; fraction 0.94 to 1.00).

## What NASA's record says today
- Looked 2026-12-18 about 11:21 UTC. OSD-273: `GLDS-273_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` date_updated 2026-07-23T23:52:20Z, 11,198,002 bytes, same as our copy. OSD-379: `GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` date_updated 2025-09-09T15:37:44Z, 22,520,654 bytes, same as our copy. Neither corrected.
- ISA: OSD-273 "Liver", female C57BL/6J, whole carcass preserved in a cryochiller ("Rapid Preservation" validation; 62 samples); OSD-379 "Left lobe of the liver", female BALB/cAnNTac, young, ground control, live animal return (141 samples).

## What the original deposit and paper say
No GEO/ENA accession in the ISA files; OSDR holds the raw data. No linked paper.

## Method (including controls and error rate)
As in V2-A / `summary.md`; lung markers from Expression Atlas E-MTAB-2801 (three strains), muscle markers from Soellner 2017 (quadriceps) and E-MTAB-2801 (skeletal muscle). Raw-read headers: end of this sheet.

## Result (numbers)
**M83 (OSD-273).** Fractions (95% interval): liver 0.31 (0.29-0.35), lung 0.66 (0.62-0.69), nothing else above 0.05. Secondary method: nearest labelled reference is lung (r 0.86), liver r 0.74. Raw counts: Ager (lung) 61,256 against peer median 4 (maximum 15); Alb 1,428,594 against median 4,438,825 (a third). So the claim is true and understated: the sample is two-thirds lung. Same animal (`WCar_CryoC_FirstSet_Rep4_M83`): spleen (OSD-272) 0.92 and soleus (OSD-274) 0.94 are normal. There is no lung study in this mission, so no partner can be sought. Female-type, as recorded. The other 61 liver samples of the study are not flagged. Effect on results (`checks/14_de_rerun.out`): the study has no flight comparison; for the whole-carcass cryochiller (15 samples) vs liquid-nitrogen (4) contrast, 0 significant genes with M83 and 16 without it, so M83 hides every difference.
**GL5 (OSD-379).** Fractions: liver 0.50 (0.34-0.60), skeletal muscle 0.37 (0.27-0.60), heart 0.05. Secondary method: nearest reference muscle (r 0.77), liver class r 0.66. Raw counts: Myh4 287,111 against peer median 3; Acta1 444,722 against 7; Alb 823,678 against 2,197,694 (37%). Female-type (Xist 160 CPM, Y 0) as recorded. Same animal: the matching mammary sample of the same mission (`OSD-511 RRRM1_MG_GC_LAR_YNG_GL5`, same animal name) is normal (fat pad 0.90). Context: three more samples of the same study carry 12 to 19% muscle (`FLT_ISS-T_OLD_FI16` 0.14, `FLT_ISS-T_OLD_FI17` 0.19, `VIV_ISS-T_OLD_VI14` 0.12; tier 1, moderate); the other 137 are clean. A diaphragm fragment attached to the liver is the likely mechanism; the strongest case is GL5. Effect on results: flight vs ground, young, 40 days, live return: 49 significant genes (my method) with GL5, 31 without; 25 lost, 7 gained (more than half of the calls change); NASA lists 163 for this contrast.

## Innocent explanations considered
- Liver next to lung/diaphragm: the right/left lobes touch the diaphragm, not the lung; 66% lung cannot be a trace. For muscle, a diaphragm strip is possible but 37% is more than a trace and the other 137 samples show none.
- Natural expression: Ager, Myh4, Acta1 are not expressed in liver (peer medians 4, 3, 7 counts).
- Mixed tubes after whole-carcass preservation (OSD-273 is a carcass-preservation test) or mix at library preparation: both are laboratory-stage causes; they do not alter the verdict.
- Method artefact: the model-free analysis agrees (nearest reference lung for M83, muscle for GL5).
- Different animal/strain: sex consistent with record; BALB/c-specific marker not testable; same-flow-cell question: headers below.

## Verdict
M83: CONFIRMED (more lung than liver). GL5: CONFIRMED (muscle 37%).

## Who appears to be wrong
Laboratory/dissection or preservation stage; NASA's labels ("Liver") are wrong for the two samples (partly) and NASA's tables include them without a flag.

## Correction to request
OSD-273, `GLDS-273_rna_seq_SampleTable_GLbulkRNAseq.csv` and ISA sample sheet: flag `Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83` as "contaminated: 66% lung, 31% liver"; exclude from the count/VST/DE tables (GLDS-273 DE files) and re-run. OSD-379: flag `RR8_LVR_GC_LAR_YNG_GL5` "contaminated: 37% skeletal muscle"; exclude; flag the three moderate samples; re-run DESeq2. NASA cannot repair them; a flag plus exclusion is the right action.

## Five-minute check
1. OSD-273 RSEM counts file: row ENSMUSG00000015452 (Ager); column `..._FirstSet_Rep4_M83` = 61,256, every other column 15 or less.
2. OSD-379 RSEM counts file: rows ENSMUSG00000057003 (Myh4) and ENSMUSG00000031972 (Acta1); column `RR8_LVR_GC_LAR_YNG_GL5` = 287,111 and 444,722; typical liver column 0 to 10.

## Confidence
High for both. Would be raised by the dissection log, or by a lung/muscle sample from the same animal for a swap test (none exists on disk).

## Scripts and outputs
`checks/12_flags.py`, `14_de_rerun.py`, `15_sample_neighbours.py`, `17_crosscheck_animals.py`, `21_gene_evidence.py`; `all_flags.csv`.

## Raw read headers and raw-read marker counts (added after partial download)
OSD-379: `GL5` (35,968 reads) and `GL6` (2,771 reads, a clean liver) both `A00654:37:HKTTTDSXY:1`; exact 25-mer hits per 100,000 reads in GL5: Myh4 1,012, Acta1 1,043, Atp2a1 247, Ckm 576 (liver GL6: 0, 36, 0, 0; very few reads). OSD-273: `M83` header `A00654:30:H3H3TDSXY:1` (98,582 reads; Alb 1,060, Acta1 84); no peer file was downloaded for this study, so a same-run comparison for M83 was not made (not needed for the verdict: tables, raw counts and model agree; no lung k-mer panel was fetched).
