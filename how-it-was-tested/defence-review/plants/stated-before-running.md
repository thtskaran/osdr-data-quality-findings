# Stated before running

Predictions and decision rules written down before the checks in this folder were run.

## Written before the checks were run

#### Methods

M1 is a method of the review's own (not the claims' method). For a comparison of two sets of samples A and B:
- input: NASA's RSEM unnormalised gene counts (current-generation `*_GLbulkRNAseq.csv` where they exist; for
  OSD-565 the only generation NASA publishes, `GLDS-558_rna_seq_*`), rounded to integers, restricted to the
  samples of A and B;
- filter: keep genes with CPM >= 1 in at least min(|A|, |B|) samples (the rule of edgeR's filterByExpr, simplified);
- normalisation: TMM (trim 30% of log-ratios, 5% of mean log-expression, precision weights), reference sample the
  one whose upper quartile is closest to the mean upper quartile, as in edgeR;
- values: log2 CPM with prior count 2 on TMM-scaled library sizes;
- test: per-gene two-group linear model, residual variances moderated by an empirical Bayes prior estimated by
  limma's method of moments (fitFDist), moderated t, Benjamini-Hochberg;
- a gene is counted if FDR < 0.05; also reported with |log2FC| >= 1.
M2, for comparability with the claims: pydeseq2 0.7 (DESeq2 port), Wald test, BH, padj < 0.05, model fitted on the
samples of the comparison only (two-group model) unless stated.
Neither method can reproduce NASA's own counts exactly (NASA adds tximport length offsets). Effects are judged only
method against the same method. NASA's published numbers are put beside, never equated.

#### Distinguishability test (claims that suspect samples differ from the rest of their group)
For a NASA group G holding suspect subset S (size k) and the rest R: enumerate every way of choosing k samples of
G (for k = |G|/2, unordered splits). Statistic T1 = number of genes at FDR < 0.05 by M1 for chosen-v-rest.
Statistic T2 = mean between-subset minus mean within-subset (1 - Pearson r) distance on log2 CPM of the 2,000 genes
with the highest variance across G. Result: rank of the declared split S v R among all splits for each statistic
(exact permutation p = rank / number of splits, the floor set by the group size), and the ratio of the declared
split's T1 to the next highest. Decision rule fixed now: the claim of a distinct subset STANDS if S v R ranks first
on both statistics and its T1 is at least 5 times the next highest; WEAKENED if it ranks first on one only or the
ratio is below 5; FALLS if it is not first on either.

#### Effect test (claims that the pooling changes NASA's comparison)
For each NASA contrast that uses G: count genes by M1 (and M2) with (a) NASA's grouping, (b) the grouping the claim
says is right, (c) power controls: the same comparison with k samples other than S removed from G, every such
choice (or all choices up to 70; random 70 if more). The claim that the composition (not just the size) matters
STANDS if (b) lies outside the range of (c) or the log2FC correlation between (a) and (b) is below the lowest
correlation between (a) and any (c); otherwise the change is attributed to power and the claim is WEAKENED.

#### Per study, fixed now
- OSD-38: G = `Ground.Control...RNALater` (6); S = rl1-3; R = G2S1-3. 10 splits. Main contrast flight (G1S1-3) v
  ground. Power controls: flight v every 3 of the 6 (20 choices).
- OSD-476: G = `JSC.1A.lunar.simulant` (8); S = GSM5691027-030; R = GSM5691011/015/019/023. 35 splits. Contrasts:
  each Apollo site (4) v JSC. Power controls: site v every 4 of the 8 (70 choices). Apollo 11 part: Apollo 11
  without GSM5691024 v without each other plant (4 choices) against JSC plates 1-4.
- OSD-510: per genotype, mocks (12) with times from Source Name. Structure test: the true time pairing of the 12
  mocks against all 10,395 perfect pairings, statistic = mean within-pair (1 - r) distance on the 2,000 most
  variable genes (smaller = tighter). Effect: irradiated at t (2) v pooled mocks (12), v mocks at t (2), and v
  each of the five other-time mock pairs (2; power control at equal n). All 6 times, both genotypes.
- OSD-565: G = Roots Treatment 1 (15): R = GSM6604838-40, S = GSM6604865-76. Split test: R (3) v rest among all
  455 choices of 3 of 15. Contrasts: Roots T1 v T2, T3, T4, T5 (clinostat), T6 (plate): reference pooled (15),
  time-course only (3), and power controls: every 3 of the 12 KFT samples (220 choices).
- OSD-217: organ by markers, fixed now: leaf RBCS1A AT1G67090, LHCB2.1 AT2G05070, CA1 AT3G01500, LHCB3 AT5G54270;
  root PRP3 AT3G62680, COBL9 AT5G49270, PHT1;1 AT5G43350, LRX1 AT1G12040. Score = mean log2(count + 1) of leaf
  markers minus that of root markers. Leaf if score > 2, root if < -2, otherwise undetermined. Validated on the
  six samples whose labels nobody disputes (root_GC, leaf_FLT) before reading the six disputed ones.
- OSD-531: label-free test fixed now: on NASA's four raw Feature Extraction files, the genome-wide correlation of
  per-gene log2(Cy5/Cy3) between the two arrays of one time point. If both channels of each array held the same
  flank (NASA's rows), each array is a self-self hybridisation and the two arrays share only dye bias: correlation
  positive. If GEO's channels are right, the arrays measure the flank contrast with reversed dyes: a flank effect
  larger than dye bias gives a negative correlation. Decisive only if negative; a positive value does not decide.
- Record claims (OSD-301, 531, 205, 147, 210, 120, 193, 625, 321, 416): live ISA re-fetched and compared row by
  row; archive records re-read live; papers read for the design.

#### Added 20 December, before the OSD-217 data were opened (after reading GEO GSM2516797: title and source name
both say spaceflight, only the material type says leaves)
- OSD-217 flight-status test. The report's fix (A1) moves six libraries across both organ AND flight. The rival
  reading is that only the organ labels are wrong, which would leave six leaf-flight and six root-ground libraries
  and no root-flight or leaf-ground data at all. Test: within each true organ (six libraries by the markers above),
  rank the split by GEO title trio (e.g. leaf: GSM2516797-799 v GSM2516803-805) among the 10 splits, by T1 and T2.
  If the title-trio split is first in both organs, the six libraries of an organ fall into two conditions as the
  A1 fix requires; if it is not first, the rival reading cannot be excluded. Also report the gene count of each
  title-trio split against the paper's 743 (leaves) and 75 (roots) flight-responsive genes.

## Changes made after seeing results

- d05 root part ran on four libraries because the pre-set organ threshold left two "undetermined"; it is meaningless
  and superseded by d07(a), which used the six non-leaf libraries (a choice made after seeing the scores).

The marker read-out d06c uses the paper's genes, not a set fixed in advance.
