# Stated before running

Predictions and decision rules written down before the checks in this folder were run.

## Written before the checks were run

### Tier scale used (stated 2026-12-20 before assigning any tier)

- Tier 1: the error changes which sequencing or array data, or which factor value used in comparisons, NASA attaches
  to a sample or group, or would change NASA's processed outputs (swapped files or labels between samples, wrong
  genotype/condition/tissue factor, wrong group membership). Shown from primary data.
- Tier 2: a wrong value or wrong file link in the record that misleads a reader or user of a non-processed assay but
  does not change NASA's processed outputs (wrong descriptive parameter, wrong image link where the right file exists,
  wrong publication link).
- Tier 3: clerical: missing or placeholder values, links to files not served, autofill artefacts in descriptive
  fields, inconsistencies a reader would recognise, with no analytic consequence.

### B109 test plan (written before any score was computed, 2026-12-20)
Marker sets (TAIR ids):
- Leaf (photosynthesis, mesophyll), 10 genes: AT1G67090 RBCS1A, AT5G38430 RBCS1B, AT5G38420 RBCS2B, AT1G29920 CAB2,
  AT1G29910 CAB3, AT2G34430 LHCB1.4, AT5G54270 LHCB3, AT3G54890 LHCA1, AT1G06680 PSBP-1, AT5G66570 PSBO1.
- Root (root hair, root epidermis, root peroxidase, root phosphate transporters), 8 genes: AT1G12560 EXPA7,
  AT1G62980 EXPA18, AT3G62680 PRP3, AT1G12040 LRX1, AT5G49270 COBL9, AT1G05260 RCI3, AT5G43350 PHT1;1, AT5G43370 PHT1;2.
Score per library = log2((sum of leaf-marker normalized counts + 1) / (sum of root-marker normalized counts + 1)).
Call: score > 0 leaf, score < 0 root. Threshold fixed at 0 before seeing any data.
Validation (positive controls, NASA current-generation GLbulkRNAseq normalized tables): roots OSD-120 (36 root tips),
OSD-281 (32 roots), OSD-193 (32 roots), OSD-218 (32 roots); aboveground OSD-476 (20 leaves/aboveground biomass).
Error rate = misclassified / total controls.
Application: (a) OSD-217's own normalized table (older generation; no current-generation table exists for OSD-217);
(b) raw reads: first reads of each of the 12 runs from ENA, exact 25-mer matches to the marker cDNAs; same score
with read counts instead of normalized counts, same threshold.
B142 extra test (stated before computing): PHYA AT1G09570 and PHYB AT2G18790 normalized counts by labelled genotype; a group median below 0.5x the other group's would suggest a transcript-reducing allele in that group; equal levels are uninformative.

## Changes made after seeing results

- Raw reads: GSM2516800-802 score +0.13, +0.94, +0.48: 'leaf' by threshold 0 but inside the root range seen in validation,
  and their leaf-marker read share (0.12-0.17%) is 40-60 times lower than in the leaf runs (5.2-7.8%). They were read as root
  by cluster/gap, not by the pre-set threshold. This is a change made after seeing results and is stated as such.
