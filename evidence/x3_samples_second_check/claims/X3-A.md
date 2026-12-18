# X3-A  OSD-217: root and leaf libraries crossed (6 of 12)

## Claim as given
Six sample labels are crossed. `root_FLT_Rep1-3` (GSM2516797-99) are really ground-control leaves; `leaf_GC_Rep1-3` (GSM2516800-02) are really flight roots. The wrong labels are in the GEO sample titles, which NASA copied; another field of the same deposit records the right organ. Consequently NASA's flight-vs-ground contrasts compare root with leaf. Asked: say how sure the flight-or-ground part is, separately from the organ part.

## What I would see if it were false
- Libraries labelled root would express root genes (root-hair, extensin-type genes) and have little photosynthesis RNA; libraries labelled leaf the reverse. 12/12.
- The four label groups (root GC, root FLT, leaf GC, leaf FLT) would each form a tight cluster; organ would be the main axis, flight/ground a minor axis.
- NASA's "leaf FLT vs leaf GC" contrast would give a few hundred genes, like the authors' tables (608 leaf, 65 root), not thousands.

## What NASA's record says today
- Live service read 2026-12-18 13:10-13:50 UTC: `https://osdr.nasa.gov/osdr/data/osd/meta/217` and `/files/217` (saved in `external/verification/x3_samples_second_check/live/`). ISA zip `OSD-217_metadata_OSD-217-ISA.zip`, date_updated 2024-06-26. Nothing differs from the local 17-Dec copy.
- Sample table `s_OSD-217.txt` (and live meta): `Atha_Ws_root_FLT_Rep1-3` = Factor Organism Part "root", Spaceflight "Space Flight", Comment[Sample name notes] "Spaceflight, Root Rep. 1" and Original Submitted Sample Name column = GSM2516797..99; `Atha_Ws_leaf_GC_Rep1-3` = "leaf", "Ground Control", "Ground Control, Leaf Rep. 1" = GSM2516800..02. NASA took organ and treatment from the GEO titles.
- Count tables `GLDS-217_rna_seq_Unnormalized_Counts.csv`, `..._Normalized_Counts.csv`, `..._SampleTable.csv` use the same names; `GLDS-217_rna_seq_differential_expression.csv` has 12 contrasts built on them.

## What the original deposit and paper say
- GEO series GSE95586 (RNA-seq; sub-series of GSE95646), full text records fetched (`external/.../geo/GSM25167xx.txt`). Field by field, for the 12 samples:

| GSM | title | source_name (growth) | material type / organism part | BioSample |
|---|---|---|---|---|
| 2516794-96 | Ground Control, Root Rep 1-3 | grown on the ground | Roots / Whole roots | SAMN06468129,..127,..124 |
| 2516797-99 | Spaceflight, Root Rep 1-3 | grown on the ISS | **Leaves / Leaves** | SAMN06468121,..119,..117 |
| 2516800-02 | Ground Control, Leaf Rep 1-3 | grown on the ground | **Roots / Whole roots** | SAMN06468115,..112,..110 |
| 2516803-05 | Spaceflight, Leaf Rep 1-3 | grown on the ISS | Leaves / Leaves | SAMN06468108,..106,..104 |

  The organ fields (also copied into the BioSample records, checked in ENA XML) contradict the title for the two middle triplets, exactly as claimed. BUT the source_name field (flight/ground) agrees with the title for every library, so on flight/ground the deposit itself does not hold a competing correct value. The claim that "another field records the right organ" is true; the equivalent statement for flight/ground is not.
- The deposit's description field names `ROOTFT.vs.ROOTGC` for GSM2516794-799 and `LEAFFT.vs.LEAFGC` for 800-805, i.e. the authors' comparison groups follow the titles in the GEO text, not their own analysis tables (below).
- Paper (Zhou et al. 2019, BMC Genomics, PMC6416986, text in `external/.../paper/`): 3 plates per treatment; from each plate leaf and root were dissected, so 3 biological replicates for each treatment x organ combination; 12 RNA-seq libraries; 75 root DEGs and 743 leaf DEGs (FDR<0.05, 2-fold). No sample-level direction of expression is stated.
- The authors' supplementary tables (GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx and ..._ROOT..., copies on NASA as `GLDS-217_rna-seq_GSE95586_*.xlsx`) carry per-sample CPM columns named `X01_GC1.ROOT, X02_GC1.LEAF, X03_GC2.ROOT, ... X07_FT1.ROOT, X08_FT1.LEAF ...`: their own labelling of the 12 libraries.

## Method
1. Organ from NASA's count table, with markers I chose from the literature (listed by AGI locus): 9 leaf/photosynthesis genes (light-harvesting complex genes AT1G29910, AT1G29920, AT1G29930 and AT2G05100; RuBisCO small subunits AT1G67090, AT5G38410, AT5G38420; carbonic anhydrase AT3G01500; PSI subunit AT1G30380) and 9 root genes (root-hair / root-specific: EXPA7 AT1G12560, EXPA18 AT1G62980, PRP3 AT3G62680, LRX1 AT1G12040, COBL9 AT5G49270, RSL4 AT1G27740, PRP1 AT1G54970, ABCB4 AT2G47000, AT5G22410), plus an unsupervised PCA and correlation analysis (`checks/a1_organ_counts.py`).
2. Map every NASA library to a column of the authors' tables by correlation of CPM over the 651 genes they list (`checks/a2_authors_table_map.py`); this gives the authors' own label for each library independent of GEO titles.
3. Raw reads: first 8 MB of the NASA-held R1 fastq of all 12 libraries (about 137,000 reads each), plus partial ENA reads for 5; exact 31-mer matching to CDS of 8 leaf and 6 root marker genes from Ensembl (`checks/a6_rawreads_markers.py`).
4. Design: within each organ-type triplet pair, is the labelled split the most distinct of all 10 possible 3-v-3 splits? (`checks/a3_design_de.py`, `checks/a5_within_organ_separation.py`; limma-style moderated t implemented by me).
5. Orientation anchors: flight-minus-ground log2FC from OSD-427 (same lab, Veggie, Col-0 11-day leaf and root, SpaceX-10) and OSD-281 (WS roots, same SpaceX-5 flight), correlated with the two within-organ contrasts of OSD-217 (`checks/a4_anchor_other_flights.py`).
6. Consequence: NASA's own DE table (`checks/a7_nasa_de_consequence.py`).
- Controls: the 12 libraries are their own controls (6 vs 6 gap is 50- to 100-fold in raw reads); the method agrees with itself across three data layers (counts, authors' tables, raw reads), no library is ambiguous. Error rate of the organ call on this study: 0 of 12 ambiguous. The k-mer method was not validated on a separate truth set; none was needed given the size of the gap.

## Result
ORGAN (certain)
- Count table, mean log2CPM of the 9 leaf markers / 9 root markers: libraries labelled root_FLT 12.14, 12.16, 12.07 / 0.46, 0.47, 0.46; leaf_FLT 11.52, 12.06, 12.05 / 0.54, 0.48, 0.68; root_GC 4.21, 4.36, 4.46 / 5.51, 5.44, 5.64; leaf_GC 4.98, 5.27, 4.41 / 5.66, 5.20, 5.74. (`checks/a1_organ_counts.out`)
- PCA: PC1 = 94.2% of variance, separates {root_FLT, leaf_FLT} (+117 to +132) from {root_GC, leaf_GC} (-117 to -128). In PC1 the label "root" vs "leaf" does not separate anything; the label "FLT" vs "GC" does. Spearman between libraries: 0.965-0.994 within {root_FLT + leaf_FLT}, 0.986-0.996 within {root_GC + leaf_GC}, 0.64-0.69 across.
- Authors' tables: each NASA library has a best-matching authors' column with r 0.885-0.929 (within the authors' correct organ block) and r 0.07-0.24 against the other organ block. root_GC Rep1-3 -> X01/X03/X05 (GC ROOT); **root_FLT Rep1-3 -> X02/X04/X06 (GC LEAF)**; **leaf_GC Rep1-3 -> X07/X09/X11 (FT ROOT)**; leaf_FLT Rep1-3 -> X08/X10/X12 (FT LEAF). Median ratio authors' CPM / mine 1.02-1.06 for all 12, i.e. same libraries. So the authors' own tables match the claimed reassignment exactly, 12 of 12.
- Raw reads (NASA files, first ~137k reads): reads hitting leaf markers: root_FLT 8371, 8774, 8722; leaf_FLT 6211, 8195, 8163 (4.5-6.4%) versus leaf_GC 133, 178, 81 and root_GC 67, 67, 78 (0.05-0.13%); reads hitting root markers: 0-1 in all six "FLT" libraries versus 39-63 in all six "GC" libraries. ENA partial reads agree. (`checks/a6_rawreads_markers.out`)
- GEO organ fields: as in the table above, agree with the data for all 12.
=> Organ of each library: root_FLT and leaf_FLT = leaf; root_GC and leaf_GC = root. Certain (four independent lines, no exceptions).

FLIGHT/GROUND (less certain)
- Design: with the corrected organ, each organ has two triplets that must be two different treatments. Within the leaf-type libraries the labelled split root_FLT vs leaf_FLT is the single most distinct of all 10 possible 3-v-3 splits (138 genes at p<0.001 against 7-46 for the nine others; 193 genes at q<0.05 and |log2FC|>1 against 0 for each of the others); within the root-type libraries it is again the top split (65 genes at p<0.001 versus 5-34; PC1 separates the triplets perfectly). So {root_FLT, leaf_FLT} are NOT both flight leaves, and {root_GC, leaf_GC} are NOT both ground roots, as the GEO titles and source_name fields would imply (that would be an experiment of 6 flight leaves and 6 ground roots, which the paper rules out).
- Orientation (which triplet of each pair is flight): (i) The authors' own tables call root_FLT = "GC LEAF" and leaf_GC = "FT ROOT" (and leaf_FLT = FT LEAF, root_GC = GC ROOT). (ii) The two libraries not in dispute (leaf_FLT, root_GC) have title, source_name and organ field all consistent; the reassignment keeps them and flips only the two with a title/organ conflict. (iii) Concordance with independent flight datasets: Spearman rho of moderated t over ~20,000 genes between OSD-217 "leaf_FLT minus root_FLT" and OSD-427 Col-0 leaf FLT-GC = +0.205 (+0.296 among 3071 genes with |t|>3 in OSD-427; same sign for 63% of them); OSD-217 "leaf_GC minus root_GC" vs OSD-427 Col-0 root FLT-GC = +0.215 (+0.218, 65% same sign). The alternatives would give the opposite signs. vs OSD-281 WS roots the picture is mixed (4-day +0.04/+0.42, 8-day -0.11/-0.21). (iv) The two within-organ contrasts correlate positively with each other (+0.16 over 20,201 genes), as expected for a shared flight response, and as the claimed assignment predicts; assignments flipping one organ only would give -0.16. (`checks/a4_...out`, `checks/a3_design_de.out`)
- The authors' tables are the only source of the orientation that is independent of the GEO titles; they cannot be checked against a primary sample sheet from the lab (not public).
- Consequence in NASA's table (`GLDS-217_rna_seq_differential_expression.csv`, adj.p<0.05 and |log2FC|>1): "leaf FLT vs leaf GC" 9,069 genes (median |log2FC| 2.80); "root FLT vs root GC" 9,206 genes (2.86); versus the authors' 608 and 65 for the same libraries correctly paired. NASA's "leaf GC vs root GC" has 58 DEGs and "leaf FLT vs root FLT" 1,029: the organ contrast has vanished because each is really root vs root (or leaf vs leaf). (`checks/a7_nasa_de_consequence.out`)

## Innocent explanations considered
- Biological: seedling "roots" containing photosynthetic tissue (contamination) - no; the libraries are 6 clean leaf and 6 clean root profiles, no intermediates (PC1 gap, root-marker reads 0-1 in leaf libraries).
- A real experiment of 6 flight leaves vs 6 ground roots - rejected: the paper's design, and the labelled triplets within each organ differ strongly.
- A different naming convention (e.g. "root" meaning something else) - no, the GEO organ fields say Leaves/Whole roots for the same libraries.
- My matching of GSM to column wrong - excluded: NASA's file names embed the GSM, the ISA assay table lists the SRR runs per sample, ENA run->GSM mapping consistent, raw-read results agree with the count table.
- The authors' tables themselves mislabelled (so the claim just copies a lab error): cannot be excluded from public data; but the authors' labels are the only ones consistent with a 2x2 design, and the independent concordance (iii) points the same way.

## Verdict
- Organ part: CONFIRMED (the NASA sample table and count-table column names for 6 of 12 libraries give the wrong organ).
- Flight-or-ground part: CONFIRMED IN PART. The title/source_name flight-or-ground values of root_FLT and leaf_GC are certainly inconsistent with the data (the labelled design is impossible), and the reassignment root_FLT -> ground leaf, leaf_GC -> flight root is the unique assignment that fits the 2x2 design with the two undisputed groups kept and agrees with the authors' own tables, but it is inferred, not read from a primary record. Confidence: high that the labels are wrong; medium-high (roughly 85-90%) that the proposed treatment assignment is the right one.
- NASA's within-organ flight-vs-ground contrasts do compare mismatched organs: CONFIRMED.

## Who appears to be wrong
First the depositing laboratory / GEO deposit (titles and source_name for GSM2516797-802; the authors' tables show their analysis used different labels, so the error entered when the GEO titles were assigned). NASA then copied it without checking the organ field; NASA's processing and DE contrasts inherit it. NASA is wrong to the extent that the deposit's own organ field disagrees with the title, a check available to a curator.

## Correction to request
- To the depositors (Ferl lab, Univ. of Florida) via GEO: correct titles, source_name and description of GSM2516797-799 (organ leaf, ground control) and GSM2516800-802 (organ root, flight), or state which labelling is right.
- To NASA OSDR for OSD-217: (a) in `s_OSD-217.txt` and the RNA-seq assay table change Factor Value[Organism Part]/[Spaceflight], Characteristics[Material Type] and sample names for rows `Atha_Ws_root_FLT_Rep1-3` (root, Space Flight -> leaf, Ground Control) and `Atha_Ws_leaf_GC_Rep1-3` (leaf, Ground Control -> root, Space Flight); (b) regenerate SampleTable, contrasts and differential_expression with the corrected groups; (c) until the depositor confirms, flag the study. The correct values cannot be proven from public data alone; the depositor (R. Ferl, M. Zhou) holds the plate/tube records.

## Five-minute check
1. Open `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2516797`: title "Spaceflight, Root Rep. 1", but "material type: Leaves". Open GSM2516800: "Ground Control, Leaf Rep. 1", "material type: Roots".
2. Open `GLDS-217_rna_seq_Normalized_Counts.csv`, look up AT1G67090 (RBCS1A, a photosynthesis gene): 558,000-728,000 in all six "FLT" libraries (root_FLT and leaf_FLT) and 3,400-8,100 in all six "GC" libraries. AT3G62680 (PRP3, a root-hair gene): 7-23 in the six "FLT" libraries, 2,900-4,800 in the six "GC" libraries. Organ, not the root/leaf label, is what splits them.
3. Open the authors' `GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx`: its per-sample columns X02/X04/X06 ("GC LEAF") equal the NASA columns `Atha_Ws_root_FLT_Rep1-3`.

## Confidence
Organ: high. Flight/ground assignment: medium-high. Raise it by: the depositors' sample sheet/tube labels; or a flight-induced marker of known direction in leaf.

## Scripts and outputs
`checks/a1_organ_counts.py/.out`, `a2_authors_table_map.py/.out`, `a3_design_de.py/.out`, `a4_anchor_other_flights.py/.out`, `a5_within_organ_separation.py/.out`, `a6_rawreads_markers.py/.out`, `a7_nasa_de_consequence.py/.out`; raw downloads in `external/verification/x3_samples_second_check/{geo,paper,x217,reads,live}/`.
