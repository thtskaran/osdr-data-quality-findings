# V2-C  OSD-248 (lung, RR-6): sample Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4

## Claim as given
The sample looks like liver or carries liver.

## What I would see if it were false
Lung markers (Ager, Cldn18, Aqp5, Scgb3a1) at the study's level and liver genes (Alb, Apoa2, Serpina1) at the trace level of the other 57 lung samples.

## What NASA's record says today
- Looked 2026-12-18 about 11:21 UTC. `https://osdr.nasa.gov/osdr/data/osd/files/248`: `GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` date_updated 2026-07-23T23:22:58Z, 10,945,033 bytes, same size as our 17 December copy (so the July 2026 re-release is what we hold); ISA zip 2026-07-23. Not corrected.
- ISA metadata: tissue "Left Lung", female C57BL/6NTac, Ground Control, ~60 day, carcass. The sample is in NASA's counts, VST and DE tables.

## What the original deposit and paper say
No GEO/ENA accession in the ISA file; OSDR holds the raw data. No paper linked.

## Method (including controls and error rate)
As in V2-A and `summary.md` (mixture model, 11 tissue families, references from other studies, controls: artificial mixtures and 44 atlas samples; lung markers come from Expression Atlas E-MTAB-2801, lung in three mouse strains). Raw-read headers: see the end of this sheet.

## Result (numbers)
- Fractions (95% interval): lung 0.02 (0.00-0.06); adipose 0.41 (0.32-0.55); B-lymphoid ("spleen") 0.34 (0.17-0.42); liver 0.21 (0.17-0.27). Ordinary lung samples of this study: lung fraction median 0.91.
- Secondary method: nearest labelled reference is the mammary fat pad (r 0.83) and white fat (0.76); lung class r 0.65. Its nearest individual samples are RR-6 thymus samples that are also fat/lymphoid (`OSD-244 FLT_ISS-T_Rep8_F8` r 0.96).
- Raw counts (`GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv`): Alb (ENSMUSG00000029368) 1,145,503 against peer median 1,328 (the peer maximum, 1,897,717, is another lung sample, F3, which also carries liver); Ager (ENSMUSG00000015452, lung) 54 against 32,760; Adipoq 95,119 against 693.
- Sex/strain: female-type (Xist 391 CPM, Y genes 0) as recorded; Nnt 25.6 CPM (C57BL/6N expresses it; C57BL/6J would be near zero). No foreign-animal signal.
- Same animal (RR-6 `GC_ISS-T_Rep4_G4`): skin (OSD-243) 0.98 and colon (OSD-247) 0.81 are normal; the thymus of the same animal (OSD-244) is also abnormal (thymus 0.06, adipose 0.60, lymphoid 0.21). So the thoracic organs of this animal were both wrongly dissected; no swap with another animal.
- Study context: 10 of 58 lung samples exceed the bar. Tier 1: `GC_ISS-T_Rep4_G4` (this one), `GC_ISS-T_Rep6_G6` (lung 0.16; lymphoid 0.42, adipose 0.25, liver 0.11), `FLT_ISS-T_Rep3_F3` (NEW: lung 0.56, liver 0.40), `GC_ISS-T_Rep9_G9` (lung 0.81, muscle 0.14); six more are lymphoid-only (tier 2).
- Effect on results (`checks/14_de_rerun.out`): flight vs ground, 60 days on ISS, carcass: 83 significant genes with all samples (my method), 68 without G4 and G6; 32 lost and 17 gained (40% of the calls change); NASA's table has 366 for this contrast.

## Innocent explanations considered
- Liver adjacent to the lung: the left lung does not touch the liver; the diaphragm separates them; 21% liver plus 41% fat is not a trace.
- Lung with lymphoid tissue and fat: bronchus-associated lymphoid tissue and hilar nodes exist, but the lung fraction here is 2% (ordinary 91%).
- Method artefact: the model-free nearest-reference analysis agrees (fat pad, not lung).
- Carcass dissection after storage: the "carcass" group carries 8 of the 10 flagged samples; this is a plausible mechanism (tissues dissected from thawed carcasses are easier to mis-take) and I note it, but it is a cause, not an excuse: the sample is still not lung.

## Verdict
CONFIRMED IN PART. "Carries liver": confirmed (about 21% of RNA; Alb 1.1 million counts against 1,328 median). "Looks like liver": not supported; the sample is mostly fat (41%) and B-lymphoid tissue (34%) and only 2% lung. In any reading it is not lung.

## Who appears to be wrong
Laboratory/dissection stage; NASA's label ("Left Lung") is wrong for the sample, and NASA's tables include it.

## Correction to request
In `GLDS-248_rna_seq_SampleTable_GLbulkRNAseq.csv` and `s_OSD-248.txt`: flag `Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4` (and `..._GC_ISS-T_Rep6_G6`) as "not lung (lung fraction 2% / 16%)"; flag `..._FLT_ISS-T_Rep3_F3` as "contaminated with liver (40%)"; exclude G4 and G6 from the DE tables and re-run. The liver and thymus samples of the same animal need no correction (liver of this animal was not flagged; thymus is covered by V2-B).

## Five-minute check
1. Download the RSEM counts file of OSD-248.
2. Row ENSMUSG00000029368 (Alb) and ENSMUSG00000015452 (Ager).
3. Column `..._LNG_GC_ISS-T_Rep4_G4`: Alb 1.1 million, Ager 54; any ordinary lung column: Alb median 1,328 and Ager median 32,760.

## Confidence
High that the sample is not lung and carries liver; medium on the exact split between fat and lymphoid tissue. Would be raised by the dissection log of this animal.

## Scripts and outputs
`checks/12_flags.py`, `14_de_rerun.py`, `15_sample_neighbours.py`, `17_crosscheck_animals.py`, `21_gene_evidence.py`; `all_flags.csv`.

## Raw read headers and raw-read marker counts (added after partial download)
First reads (28,160 for G4, 44,098 for the ordinary lung `GC_ISS-T_Rep3_G3`): both `A00654:14:HKKV5DSXX:1` (same run and flow cell). Exact 25-mer hits per 100,000 reads: Alb 1,342 in G4 against 20 in G3; Adipoq 75 against 0; Hbb-bs 611 against 127. The raw reads show the liver and fat signal, so it is not created by NASA's processing.
