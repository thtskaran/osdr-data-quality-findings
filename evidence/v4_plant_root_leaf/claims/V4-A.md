# V4-A. Root and leaf libraries indistinguishable in NASA's processed tables for OSD-217

## Claim as given
In NASA's processed expression tables for OSD-217 (the tables NASA's own pipeline produced from the raw reads),
the libraries labelled root and the libraries labelled leaf have almost the same expression profile: genes
specific to green tissue (for example the small subunit of Rubisco and the light-harvesting proteins) are at the
same high level in both, and root-specific genes likewise do not differ. Real roots and leaves differ enormously.

## What I would see if it were false
The six "leaf" columns would carry photosynthesis transcripts at 10,000+ counts per million and near-zero
root-hair/endodermis transcripts, the six "root" columns the reverse, and the first principal component would
split the columns by their organ label (as it does in every control study, below).

## What NASA's record says today
Checked live 2026-12-18 11:28 UTC (`https://osdr.nasa.gov/osdr/data/osd/files/217`, `.../meta/217`).
Processed files (all `date_created` = `date_updated` = 2022-03-01, byte-identical in size to our 17 Dec copy):
`GLDS-217_rna_seq_Unnormalized_Counts.csv` (1,788,499 B), `GLDS-217_rna_seq_Normalized_Counts.csv` (4,791,239 B),
`GLDS-217_rna_seq_differential_expression.csv` (35,323,188 B), `GLDS-217_rna_seq_SampleTable.csv`,
`GLDS-217_rna_seq_contrasts.csv`. The ISA archive `OSD-217_metadata_OSD-217-ISA.zip` (2024-06-26) is byte-identical
to our local copy. No VST table and no run sheet exist for this study (older pipeline; the md5 list mentions
`visualization_PCA_table.csv` / `visualization_output_table.csv`, which are not in the file listing).
Column order of the raw and normalised tables is identical to the sample table (12 columns, 3 per group).

## What the original deposit and paper say
GEO GSE95586 (sub-series of GSE95646); paper Zhou et al. 2019 BMC Genomics 20:205 (PMC6416986): seedlings
dissected into leaves and roots (hypocotyl discarded), 3 plates per condition = 3 biological replicates per
organ x condition, constant LED light 100-135 umol m-2 s-1, 11 days. "roots and leaves have widely different
patterns of gene expression" (PCA/clustering, Additional files 7-9).

## Method
Marker panel fixed before looking at OSD-217 (checks/markers.py, literature sources listed there): 20 leaf /
photosynthesis genes (RBCS1A/1B/2B/3B, LHCB1-3, LHCA1/3, PSBO1, CA1, RCA, GAPA/GAPB, FBA2, SBPase, PORB), 16 root
genes (EXPA7, EXPA18, PRP3, COBL9, LRX1, CASP1, MYB36, SCR, SHR, PLT1, PLT2, WOX5, PHT1;1, IRT1, NRT2.1, RHD2), 7
reference genes (Czechowski et al. 2005). Organ score = mean log2(CPM+1) of leaf panel minus root panel; also
column correlations and PCA on the 2,000 most variable genes.
Controls (checks/c07): the identical test on every Arabidopsis study on disk with two organs in its table:
OSD-223, OSD-411, OSD-427, OSD-565, OSD-624 (RNA-seq) and OSD-7 (microarray): 237 organ-labelled samples, every
green-organ sample scores above every root sample in every study (median gaps 7.3-13.2 log2 units), 0/237
samples on the wrong side. Error rate of the test on controls: 0/237.

## Result (checks/c01_nasa_tables.out, c07_organ_test_all.out)
- The 12 columns do NOT all look alike. They fall into two sharply different blocks of six, and the split
  follows NASA's flight label, not its organ label:
  - the six columns labelled Ground Control (root_GC_Rep1-3 and leaf_GC_Rep1-3) are all root-like: RBCS1A
    124-299 CPM, LHCB1.3 233-642 CPM, root markers present (PRP3 108-181 CPM, PHT1;1 148-181, CASP1 88-135),
    organ score -0.48 to +0.85;
  - the six columns labelled Space Flight (root_FLT and leaf_FLT) are all leaf-like: RBCS1A 14,374-16,181
    CPM, LHCB1.3 7,918-16,597 CPM, root markers ~0 (PRP3 0.2-0.6, PHT1;1 0.2-0.8), organ score 10.4-11.0.
- Mean labelled-leaf / labelled-root log2 fold change across the panel: -0.85 to +0.54 (RBCS1A -0.04).
- PC1 = 98.4 % of variance on the top-2,000 genes; it separates GC columns (PC1 -91 to -102) from FLT columns
  (+96 to +102) regardless of organ label. Correlation (log2 CPM, top-2,000 genes) root_GC vs leaf_GC 0.975-0.991;
  root_FLT vs leaf_FLT 0.979-0.989; GC vs FLT -0.17 to -0.30.
- Organ test verdict: OSD-217 FAIL (median gap 0.24, 6 of 12 samples on the wrong side); all six controls PASS.
- The normalised table and the sample columns of the DE table (normalised + 1 pseudocount) show the same.

## Innocent explanations considered
- Whole seedlings sequenced and only labelled by organ: no; half the libraries are clearly roots (root-hair,
  endodermis, meristem genes at root levels and photosynthesis 50-100x lower) and half clearly leaves.
- Etiolated tissue: no; grown in constant light, and the leaf-like libraries have RBCS/LHCB at >1 % of reads.
- Light-grown green roots: roots in light do make some photosynthesis transcript, which is why the root-like
  libraries carry RBCS1A at 124-299 CPM, but that is ~1 % of leaf level and their root markers are at root level.
- A real flight effect: impossible in size and kind; flight does not abolish root-hair and endodermis gene
  expression in roots or switch on photosynthesis at leaf level in roots, and the authors' own data (V4-B) show
  no such effect.
- Column shuffle by NASA: column order equals the sample table; see V4-B/V4-D for what the columns contain.

## Verdict
CONFIRMED IN PART. True: in NASA's tables the organ labels do not separate the libraries; leaf-labelled and
root-labelled columns of the same flight label are nearly identical (r 0.975-0.991). Not as stated: the
libraries are not all alike and green-tissue genes are not "at the same high level in both" organ groups. The 12
columns are six real roots and six real leaves, but the organ difference lines up with NASA's
Ground Control / Space Flight label: every "GC" column is a root, every "FLT" column a leaf. This is the signature
of a sample-label error affecting 6 of 12 libraries (V4-B, V4-D), not of mixed or merged libraries.

## Who appears to be wrong
NASA's sample labels (copied from the GEO sample titles); see V4-D. NASA's processing itself is consistent.

## Correction to request
See V4-D (relabel GSM2516797-799 and GSM2516800-802 and regenerate the DE table).

## Five-minute check
Open `GLDS-217_rna_seq_Unnormalized_Counts.csv`; find row `AT1G67090` (RBCS1A, Rubisco small subunit). The values
are 3,894-9,240 in the six columns labelled `_GC_` (both `root_GC` and `leaf_GC`) and 443,550-603,499 in the six
labelled `_FLT_` (both `root_FLT` and `leaf_FLT`). Row `AT3G62680` (PRP3, root-hair protein): 3,341-7,299 in all
`_GC_` columns, 6-18 in all `_FLT_` columns. Row `AT5G43350` (PHT1;1, root phosphate transporter): 4,420-6,162 in
`_GC_`, 7-31 in `_FLT_`. So each "GC" column is a root and each "FLT" column a leaf, whatever its organ label.

## Confidence
High. The organ calls rest on dozens of independent genes, and the test has zero errors on 237 control samples.

## Scripts and outputs
checks/markers.py; checks/c01_nasa_tables.py/.out; checks/c04_live_record.py/.out; checks/c06_find_multiorgan_arabidopsis.py/.out; checks/c07_organ_test_all.py/.out
