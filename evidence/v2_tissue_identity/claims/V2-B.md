# V2-B  OSD-244 (thymus, RR-6): five samples said to contain other organs, ten more said weaker

## Claim as given
Five thymus samples (ending `BSL_LAR_Rep4_B4`, `FLT_LAR_Rep3_F4`, `FLT_LAR_Rep7_F8`, `BSL_ISS-T_Rep2_B2`, `FLT_ISS-T_Rep8_F8`) contain other organs (heart, lung, muscle or liver) with the thymus signal reduced. A further ten thymus samples are weaker cases.

## What I would see if it were false
All 57 samples would show thymus markers (Cd3e, Cd8a, Dntt, Rag1, Trbc2) at similar levels, with heart/lung/muscle/liver markers at the trace level that ordinary thymus carries (the anatomy question, below).

## What NASA's record says today
- Looked 2026-12-18 about 11:21 UTC. `https://osdr.nasa.gov/osdr/data/osd/files/244`: `GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` date_updated 2025-07-18T00:48:03Z, 10,694,116 bytes, same size as our 17 December copy; ISA zip 2026-02-18. Not corrected.
- Metadata: 57 samples, female C57BL/6NTac, 32 weeks old at launch (study description in `i_Investigation.txt`), groups "Basal / Ground Control / Space Flight" x "Carcass / Upon euthanasia"; sample names carry LAR (live animal return) or ISS-T (terminal on ISS, carcass).
- All 57 samples are in NASA's tables and contrasts. NASA's SampleTable has 54 (three samples, `GC_LAR_Rep7_G8`, `FLT_LAR_Rep1_F1`, `FLT_LAR_Rep8_F9`, are in the counts file but not in the DE design).

## What the original deposit and paper say
No GEO/ENA accession in the ISA file; OSDR holds the raw data (`GLDS-244_rna-seq_..._raw.fastq.gz`). No paper linked in the ISA file.

## Method (including controls and error rate)
Same method as V2-A (see `summary.md`): the mixture model on 462 atlas-chosen marker genes with 11 tissue families (thymus, heart, liver, skeletal muscle, brain, kidney, colon, lung, spleen/B-lymphoid, adipose, blood); references from labelled samples of all studies except the study under test. Because the claim speaks of heart, lung, muscle and liver, I first used nine families; the unexplained part then fitted none of them and the top expressed genes of the five samples (Scd1, Fasn, Car3, Fabp4, Cfd, Adipoq, Hbb, Ighm) pointed to fat and B-lymphoid tissue, so adipose and blood were added (literature adipocyte-specific genes and globins, curated against labelled samples). Controls: artificial mixtures (5% admixture found 90%, 10% found 99%; no false call at the 10% bar in 2,200 pure simulations); 44 independent atlas samples. Secondary, model-free check: Pearson correlation over 3,000 tissue-variable genes against all labelled references of other studies.

## Result (numbers)
Estimated RNA fractions, point estimate (95% interval over marker genes). Ordinary thymus samples of this study: thymus fraction median 0.86.

| sample | thymus | adipose | B-lymphoid ("spleen") | lung | heart | muscle | liver |
|---|---|---|---|---|---|---|---|
| BSL_LAR_Rep4_B4 | 0.00 (0.00-0.02) | 0.24 (0.18-0.34) | 0.29 (0.08-0.39) | 0.34 (0.21-0.49) | 0.07 (0.03-0.11) | - | - |
| FLT_LAR_Rep3_F4 | 0.03 (0.02-0.03) | 0.35 (0.27-0.46) | 0.13 (0.08-0.21) | 0.37 (0.25-0.45) | - | 0.08 (0.07-0.12) | - |
| FLT_LAR_Rep7_F8 | 0.02 (0.01-0.06) | 0.45 (0.30-0.59) | 0.50 (0.33-0.64) | - | - | - | - |
| BSL_ISS-T_Rep2_B2 | 0.10 (0.04-0.15) | 0.15 (0.08-0.26) | 0.39 (0.22-0.59) | 0.07 (0.01-0.14) | 0.12 (0.06-0.18) | 0.15 (0.06-0.19) | - |
| FLT_ISS-T_Rep8_F8 | 0.00 (0.00-0.01) | 0.26 (0.20-0.37) | 0.60 (0.43-0.66) | - | - | - | 0.11 (0.10-0.15) |

(source `all_flags.csv`; "-" = under 0.05). Secondary method: the nearest labelled reference of B4, F4 (LAR), F8 (LAR) and F8 (ISS-T) is the mammary fat pad class (r 0.78 to 0.84) with the thymus class at r 0.66 to 0.78.
Gene level (raw counts, `GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv`): Cd3e 895 (B4) and 1,329 (F8 LAR) against study median 6,077; Dntt 603 and 678 against 17,890; Adipoq 67,345 and 69,084 against 5,473; Ager (lung) 6,018 in B4 against 94; Alb (liver) in F8 ISS-T 11,350 CPM against 11.
Sex and strain: all five are female-type (Xist 575 to 2,635 CPM before nuisance correction, Y genes 0) as recorded, and express Nnt (4.6 to 45 CPM; C57BL/6J would be zero), so they are RR-6 animals; no foreign-animal signal. Raw read headers: see the end of this sheet.
Same animal in the other RR-6 studies (`checks/17_crosscheck_animals.out`): B4 skin 0.94, colon 1.00, lung 0.85 (all normal); F8 (LAR) liver 1.00; F4 (LAR), B2 and F8 (ISS-T) have no or one other sample on disk (F8 ISS-T lung is itself flagged: lung 0.74, lymphoid 0.22). So the faults are specific to the thymus dissection of those animals.
Wider picture: 20 of 57 samples exceed the bar. Tier 1 (outside the ordinary variation of the study): 9 wrong-tissue (thymus under 20%: the five named plus `FLT_ISS-T_Rep4_F4` 0.08, `FLT_LAR_Rep2_F2` 0.13, `FLT_LAR_Rep4_F5` 0.04, `GC_ISS-T_Rep4_G4` 0.06), 4 with a major deficit (`BSL_ISS-T_Rep1_B1` 0.48, `BSL_ISS-T_Rep3_B3` 0.47, `BSL_LAR_Rep3_B3` 0.53, `GC_LAR_Rep8_G9` 0.43) and 3 moderate (`BSL_ISS-T_Rep7_B7`, `FLT_ISS-T_Rep3_F3`, `GC_ISS-T_Rep5_G5`, thymus 0.71 to 0.78 with 11 to 14% muscle or heart). That is 11 samples beyond the named five, matching the "further ten weaker" of the claim; 4 more are lymphoid-only calls (tier 2).
Effect on results (`checks/14_de_rerun.out`; my simplified DESeq2-like analysis, 3,807 of my 5,843 significant genes are in NASA's own 5,027): flight (30 days, live return) vs ground control, NASA's contrast `(Ground Control & ~30 day & On Earth & Upon euthanasia)v(Space Flight & ~30 day & On Earth & Upon euthanasia)`: 5,853 significant genes with all samples, 13 after removing only the two claimed flight samples F4 and F8 (5,840 lost, none gained, no sign changes), 9 after removing the four flagged flight samples. Flight 60 days on ISS vs ground control (carcass): 577 with all samples, 71 after removing only the claimed `FLT_ISS-T_Rep8_F8` (506 lost); 561 vs 170 after removing the three flagged samples in that contrast. NASA's published table lists 5,027 and 1,878 genes with adjusted p below 0.05 for these two contrasts. So essentially all published significant genes of the 30-day contrast come from the contaminated samples (four of the seven flight samples).

## Innocent explanations considered
- Anatomy: the thymus lies on the heart and near the lung. Ordinary thymus samples (not flagged) carry: heart median 0.00, 90th percentile 0.01, maximum 0.05; lung median 0.00-0.02, 90th 0.02-0.06, maximum 0.08; muscle maximum 0.04; liver maximum 0.01 (`checks/18_context_tables.py`). Three independent atlas thymus samples (Soellner 2017) carry 0.00 to 0.2% of any other family. Heart, lung, muscle or liver at 7 to 40% are therefore far outside anatomy-level traces; the bar (10% for most families) is above ordinary values and below the claimed samples.
- Age: these mice are 32 weeks old and the thymus is involuted and fat-replaced, so an adipose fraction is normal in this study (median of unflagged samples 0.02, 90th percentile 0.20, maximum 0.36, because involuted thymus is hard to separate from perithymic fat); this is why adipose gets a higher bar (0.15) and the test is relative to the study. The five samples are not "thymus with some fat": their thymus fraction is 0 to 10%.
- Carcass storage: ISS-T samples were dissected from carcasses; but the LAR (fresh) samples B4, F4 (LAR), F8 (LAR) are equally affected, so storage does not explain it.
- Lymph node or spleen: the "spleen" family is B-cell and erythroid-poor lymphoid signal (Cr2, Cd19, Ms4a1, Pax5, Ighm); a mediastinal lymph node attached to the thymus would give it too. I cannot tell lymph node from spleen. Either way it is not thymus.
- Method artefact: an alternative method without my marker model (correlation over 3,000 genes) puts four of five nearest to fat pad and none nearest to thymus except B2.
- Label swap with another animal's sample: the five are not near-pure copies of another tissue (largest single component 0.60), the other tissues of the same animals are normal, and sex/strain agree; so it is a mixture from dissecting the wrong region, not a swap.

## Verdict
CONFIRMED IN PART. Confirmed: five samples are not thymus (thymus fraction 0.00 to 0.10; ordinary 0.86) and they distort NASA's flight-vs-ground results. Different from the claim: the main contaminant is fat and B-lymphoid tissue, not heart/lung/muscle/liver; those organs are present but secondary (lung 0.34 to 0.37 in two samples, heart 0.07 to 0.12 in two, muscle 0.08 to 0.15 in two, liver 0.11 in one; none in F8 LAR). The "further ten weaker" claim is supported by 11 tier-1 samples.

## Who appears to be wrong
The laboratory/dissection stage (wrong tissue region taken, or tissues mixed in the tube). NASA's metadata label (tissue "Thymus") is wrong for these samples and NASA's processing and DE tables include them without a flag.

## Correction to request
For each sample in `GLDS-244_rna_seq_SampleTable_GLbulkRNAseq.csv` and the ISA sample sheet `s_OSD-244.txt`: add a quality flag "not thymus (thymus fraction under 10%; adipose and lymphoid tissue)" for the five named samples and for `FLT_ISS-T_Rep4_F4`, `FLT_LAR_Rep2_F2`, `FLT_LAR_Rep4_F5`, `GC_ISS-T_Rep4_G4`; a flag "contaminated (thymus 43 to 53%)" for `BSL_ISS-T_Rep1_B1`, `BSL_ISS-T_Rep3_B3`, `BSL_LAR_Rep3_B3`, `GC_LAR_Rep8_G9`. Exclude the first group from the count/VST/DE tables, re-run DESeq2, and replace `GLDS-244_rna_seq_differential_expression_GLbulkRNAseq.csv` (and the rRNA-removed twin). NASA cannot repair a contaminated sample; a flag and exclusion are the right action. Evidence: `all_flags.csv`, `claims/gene_evidence_claimed_samples.csv`.

## Five-minute check
1. Download `GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` (OSD-244 files).
2. Rows ENSMUSG00000032093 (Cd3e), ENSMUSG00000025014 (Dntt), ENSMUSG00000022878 (Adipoq).
3. Compare columns `Mmus_C57-6T_TMS_BSL_LAR_Rep4_B4` and `..._FLT_LAR_Rep7_F8` with the others: Cd3e about 900 to 1,300 against 6,000 (median), Dntt about 600 against 18,000, Adipoq 67,000 against 5,000.

## Confidence
High that the five are not thymus; medium-high on composition (adipose and B-lymphoid are certain, heart/lung/muscle/liver minor). Would be raised by histology notes from the dissection team (which tissue was put in the tube) or by lymph-node versus spleen marker panels.

## Scripts and outputs
`checks/05_estimate_all.py`, `12_flags.py`, `13_atlas_controls.py`, `14_de_rerun.py`, `17_crosscheck_animals.py`, `18_context_tables.py`, `21_gene_evidence.py`; `all_flags.csv`; `external/verification/v2_tissue_identity/estimates_all_annotated.csv`.

## Raw read headers and raw-read marker counts (added after partial download)
First 6 MB of R1 (about 91,000 to 98,000 reads each) of `BSL_LAR_Rep4_B4`, `FLT_LAR_Rep7_F8`, `FLT_ISS-T_Rep8_F8` (flagged) and `BSL_LAR_Rep1_B1`, `BSL_LAR_Rep9_B9` (not flagged): all five have the header `A00654:13:HFYFVDSXX:1` (NovaSeq 6000, run 13, flow cell HFYFVDSXX, lane 1; `checks/16_read_kmers_other.tsv`), so the flagged samples come from the same sequencing run as ordinary ones; no foreign-run signal. Exact 25-mer hits per 100,000 reads: Adipoq 63 to 71 and Cfd 23 to 90 in the flagged samples against 1 to 10 and 3 to 15 in the ordinary ones; Alb 683 in `FLT_ISS-T_Rep8_F8` against 0; Hbb-bs 1,185 in B4 against 22 to 62. The raw reads therefore show the same composition as the tables.
