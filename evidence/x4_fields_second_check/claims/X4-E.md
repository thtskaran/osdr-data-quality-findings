# X4-E. OSD-457 vs OSD-690: C57BL/6NCrl vs C57BL/6J (JAXA MHU-3)

## Claim as given
OSD-457 and OSD-690 describe the same JAXA mission's mice as different substrains (C57BL/6NCrl vs C57BL/6J), and OSD-457's strain field contradicts its own protocol text. Establish which is right; if raw reads can settle it (6J carries a deletion of exons of Nnt), design and validate a test.

## What I would see if it were false
Different strains for the two studies would be right (different cohorts) or both documents would say 6NCrl.

## What NASA's record says today
Live ISA zips of OSD-457 and OSD-690 identical to local (2026-12-18); the live meta JSON agrees (OSD-457: 192 samples, strain C57BL/6NCrl 192/192; OSD-690: C57BL/6J 24/24; the OSD-457 JSON needed three requests, the first two came back cut at 1,572,864 bytes). OSD-457 `Characteristics[Strain]` = C57BL/6NCrl (192/192 rows); protocol text: "Nrf2-KO (Nfe212)16 and WT male mice in the C57BL/6J background were bred at Charles River Laboratories Japan for MHU3." OSD-690 strain C57BL/6J (24/24), text identical in meaning ("C57BL/6J background... Charles River Laboratories Japan for MHU3"). Both: MHU-3, 31 days on ISS.

## What the original deposit and paper say
GEO GSE152382 (OSD-457 source) title and summary: six Nrf2-KO and six WT mice, 31 days on the ISS; the GEO record has no strain assignment other than via sample text. The literature on MHU-3 (JAXA Kibo experiment, launched SpX-14, 2 April 2018, returned 5 May 2018) states the Nrf2-KO and WT mice are on the C57BL/6J background (Nrf2 KO Nfe2l2tm1Ymk, backcrossed to C57BL/6J); search results: Communications Biology 2020 and 2021 MHU papers, JAXA humans-in-space MHU-3 page. I did not retrieve the JAXA page text itself.

## Method (reads)
Design: reads over exons of the canonical Nnt transcript (ENSMUST00000099149, 17 exons, Ensembl REST, GRCm39) counted with exact 25-mers (stride 3, both strands) in the first 12 MB of read-1 FASTQ of: 6J-labelled liver (OSD-235 x3, OSD-463 x3) and kidney (OSD-513 x3), 6N-labelled liver (OSD-245 x3, OSD-294 x2; OSD-173 had no usable reads) and kidney (OSD-771 x3), and 457 liver (4 samples) and kidney (4). Metric: read density in the exons expected to be missing in 6J relative to flanking exons. (`checks/e_*.py`.)

## Result
Controls (first 12 MB of read 1; `e_counts.tsv`, `e_summary.out`, `e_summary2.out`). Metric = read density in canonical exons 7-11 divided by density in flanking exons 1-4 and 12-16 (exon 17, the long 3' UTR exon, left out).
- Liver, 6J-labelled (OSD-235 x3, OSD-463 x3; 2.05 M reads): 3 reads in exons 7-11, 24 in flank, ratio 0.22. Liver, 6N-labelled (OSD-245 x3, OSD-294 x2; 2.10 M reads): 32 and 46, ratio 1.23. Separation in liver is clear but rests on 3 versus 32 reads.
- Kidney, 6J-labelled (OSD-513 x3): 9 and 18, ratio 0.87; 6N-labelled (OSD-771 x3): 54 and 99, ratio 0.97. NOT separated: the kidney control failed validation (either the OSD-513 label is wrong, the exon numbering of the deletion does not equal Ensembl's canonical numbering, or depth is too low). Because of this the read test is not validated as a classifier; its error rate is unknown (kidney: the 6J-labelled samples would be called 6N; liver: 0 of 11 control samples misclassified by pooled counts, but single samples have 0-30 reads).
- OSD-457 liver, all 24 samples at 12-30 MB each (`e_counts2.tsv`, ~0.2-0.5 M reads each): Nrf2-KO (12 samples) pooled ratio about 1.5 (238 reads in exons 7-11, 274 in flank) = 6N-like; wild type (12 samples) pooled about 0.8 (62 and 134) = between the 6J (0.22) and 6N (1.23) liver controls. KO vs WT differ (Fisher on pooled counts p = 0.0004; `e_stats.out`); WT liver differs from the 6J liver controls only weakly (p = 0.04) and not from the 6N liver controls (p = 0.16); KO liver is indistinguishable from 6N liver controls (p = 0.39); the 6J and 6N liver controls differ with p = 0.004 and the kidney controls not at all (p = 1.0). Flight vs ground do not differ. Per sample, KO ratios 0.94-2.38, WT 0.40-1.19.
- Kidney 457 (4 samples, 12 MB): pooled 1.00 (uninformative given the kidney control result).

## Innocent explanations considered
Labelled controls may themselves be wrongly labelled (OSD-513 kidney); the exon numbering of the 6J deletion (literature: exons 7-11 of the full-length gene) may not equal Ensembl canonical numbering; low depth; expression differences between genotypes (Nnt is expressed more in KO livers: about 50 vs 20 Nnt reads per 500 k reads), which shifts the exon ratio only if the deleted allele makes a residual transcript.

## Verdict
CONFIRMED on documents for the narrow claim that the 457 strain field (C57BL/6NCrl, 192/192 rows) contradicts the study's own protocol text (C57BL/6J) and OSD-690 and the MHU-3 literature (C57BL/6J background). The question which substrain is physically right is CANNOT DETERMINE from my reads: the test did not validate in kidney and the liver result is exploratory. Notably, the exploratory liver data do not support "all mice are 6J": the pooled liver counts of both genotypes lean towards the 6N controls (KO clearly, WT weakly). This needs deeper sequencing (tens of millions of reads of liver or brown fat), spliced alignment to the Nnt locus, and a known-6J liver control from the same lab, or direct genotyping from JAXA/Tohoku, before NASA is told to change 'NCrl' to '6J'.

## Who appears to be wrong
By documents: NASA's 457 strain field. By reads: unresolved; possibly the depositors' text for the KO group (a 6N-derived Nnt allele in the KO line is a hypothesis, not a finding).

## Correction to request
OSD-457 `Characteristics[Strain]`: C57BL/6NCrl -> C57BL/6J (192 rows), only after the depositors (Tohoku/JAXA, GEO GSE152382 contact) confirm the substrain. Ask the depositor in the same message.

## Five-minute check
Open OSD-457 s-table, column Strain (C57BL/6NCrl), then its Study Protocol Description ("C57BL/6J background") and the strain column of OSD-690.

## Confidence
Medium that the strain field is inconsistent with the documents (documents agree, but the underlying truth is unresolved); low for the read test.

## Scripts and outputs
`checks/e_pick.py`, `e_download.sh`, `e_count.py`, `e_counts.tsv`, `e_summarise.py`, `e_summary.out`, `e_scan.py/.out`.
