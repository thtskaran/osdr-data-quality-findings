# NEW-2 (observation). OSD-217 bisulfite samples: NASA's organ labels are right; GEO's "material type" is wrong

## Question (mine)
The bisulfite-sequencing GEO samples of the same experiment (GSE95594, GSM2517002-013) carry the same conflict as
the RNA-seq samples: GSM2517005-007 titled "Spaceflight, Root Rep. 1-3 [BS]" but "material type: Leaves";
GSM2517008-010 titled "Ground Control, Leaf Rep. 1-3 [BS]" but "material type: Roots" (GEO records fetched
2026-12-18, external/verification/v4_plant_root_leaf/geo/GSM25170*.txt). NASA's `s_OSD-217.txt` labels these
samples by the titles (GSM2517005-007 root / Space Flight; GSM2517008-010 leaf / Ground Control). Are the WGBS
labels in NASA's record wrong too?

## What I would see if NASA's WGBS labels were wrong
GSM2517005-007 reads with leaf-level chloroplast DNA (~35 %), GSM2517008-010 with root level (~6-8 %).

## Method
As NEW-1: chloroplast read fraction in the first 200,000 mate-1 reads of the first run of each sample (NCBI SRA
stream), with the OSD-416 controls (8/8 correct).

## Result (checks/c12_out/wgbs.tsv)
| GSM (title)                         | run        | chloroplast reads | organ |
|-------------------------------------|------------|-------------------|-------|
| 2517002-004 (GC root; GEO: Roots)   | SRR5310738/741/744 | 6.1 / 6.3 / 6.2 % | root |
| 2517005-007 (FT root; GEO: Leaves)  | SRR5310747/750/753 | 6.7 / 6.2 / 6.1 % | root |
| 2517008-010 (GC leaf; GEO: Roots)   | SRR5310756/759/762 | 37.5 / 36.8 / 36.9 % | leaf |
| 2517011-013 (FT leaf; GEO: Leaves)  | SRR5310765/768/771 | 34.7 / 34.6 / 35.7 % | leaf |

## Verdict
NASA's organ labels for the 12 bisulfite samples agree with the reads (12/12); no NASA error. GEO's
"material type / organism part" fields are wrong for GSM2517005-010 (6 of 12). Flight/ground status of the WGBS
samples cannot be tested from DNA; nothing indicates an error.
Significance for V4-D: the GEO characteristics of both sub-series were filled in one fixed pattern
(Roots, Leaves, Roots, Leaves by block), which happens to match the RNA-seq data but not the WGBS data. So in the
RNA-seq series it is the titles that are wrong, not the reads.

## Who appears to be wrong / correction
Depositing laboratory / GEO only: correct "material type" and "organism part" of GSM2517005-007 (Roots) and
GSM2517008-010 (Leaves). NASA: nothing to change; optionally a note.

## Confidence
High for organ (control error rate 0/8, gap 6.7 % vs 33.4 %).

## Scripts and outputs
checks/c12_wgbs_chloroplast.py, c12_out/wgbs.tsv, c13_fetch_wgbs_heads.sh, c13_fetch_log.tsv
