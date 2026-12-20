# R2-022, Locations of samples SP7 and SP8 are exchanged against the archive

*Finding R2-022 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-022 |
| Working id (needed only to find the evidence files) | LA03 |
| Studies | [OSD-276](https://osdr.nasa.gov/bio/repo/data/studies/OSD-276) |
| Seriousness | 1 |
| Where the error is | Side not determined |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-276_two_sample_locations_exchanged.py](../../verification-kit/OSD-276_two_sample_locations_exchanged.py) |
| Evidence sheets | [LA03.md](../evidence/label-reading/verification_A/claims/LA03.md) |

## What is wrong

NASA's OSD-276 sample table gives SP7 the location 'STBD crew quarters air vent' and SP8 the location 'lab aft air vent'. The BioSample and European Nucleotide Archive (ENA) records of the same two samples give the reverse: SP7 'lab aft air vent' and SP8 'STBD crew quarters air vent'. The other 13 of 15 samples agree with the archive, apart from spelling.

## Where

Study OSD-276, sample table s_OSD-276.txt, column 'Factor Value[Sample Location]', 2 of 15 rows: SP7 and SP8 (Source Name and Sample Name are both 'SP7' and 'SP8').

## What NASA's record says

In s_OSD-276.txt, SP7 has 'Factor Value[Sample Location]' 'STBD crew quarters air vent' and SP8 has 'lab aft air vent'. The assay table a_OSD-276_amplicon-sequencing_16s_Illumina.txt links SP7 to GLDS-276_Amplicon_SRR5336324.fastq.gz and SP8 to GLDS-276_Amplicon_SRR5336323.fastq.gz.

## What the independent source says

BioSample SAMN06392627 (name 'SP7', sample accession SRS2042977) has 'description' 'lab aft air vent', and BioSample SAMN06392628 (name 'SP8', sample accession SRS2042975) has 'description' 'STBD crew quarters air vent'; the ENA sample records carry the same descriptions. ENA run SRR5336324 belongs to SAMN06392627 (experiment title 'Illumina MiSeq sequencing: SP7') and run SRR5336323 to SAMN06392628 ('Illumina MiSeq sequencing: SP8'), so the run links in NASA's assay table agree with the archive. Table 1 of Lang et al., PeerJ 2017 (PMID 29492330, PMC5827671) lists 15 sites in an order that matches SP1 to SP15 for the 13 samples not in dispute; its 7th row is 'Aft lab vent' and its 8th row is 'Starboard crew vent'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** Further lines that agree with the archive: the order of the rows of Table 1 in the paper (an inference, because the paper does not number the samples) and a comparison fixed in advance of how different each sample's microbial community is from the other 14 (mean Bray-Curtis dissimilarity), the second one weakly.

## How we know

The archive's two records and the order of the paper's table agree with each other against NASA's table, but the paper does not number the samples, so the order is an inference. The original investigator's sample sheet is not public, so we cannot say whether NASA or the archive copied it wrongly, and the archive could itself be the side in error.

## What is built on it

No NASA processed table uses this value. The processed files of OSD-276 are amplicon count and taxonomy tables per sample, and none groups or compares samples by location.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. Two of the 15 sample locations differ between NASA's table and the BioSample record; the other 13 agree apart from NASA's spelling differences such as 'pot' for 'port'. |
| Blind check | A separate run of the tool that was asked to compare the location recorded for each of SP1 to SP15 with the paper, the archive record and any sampling plan, and was not told what we had found, reported that SP7 and SP8 do not agree and that the other 13 of 15 agree; the scoring of the blind check rated the answer as agreeing with ours. |
| Defence review | Stands with a caveat. The defence review, a separate run of the tool arguing NASA's side, called the paper's table order an inference. The mean Bray-Curtis dissimilarity of each sample to the other 14, computed from NASA's count table GLDS-276_GAmplicon_counts.tsv, is largest for SP8 (0.944) and second largest for SP7 (0.932), and the paper says that one sample, the starboard crew vent, appears distinct from all of the other samples in its Bray-Curtis ordination (Fig. 2A). Under the archive's assignment SP8 is the starboard crew vent, so this supports the archive's assignment, weakly (one observation). A comparison of species richness with the paper's table did not decide: the correlation between the paper's observed species counts and our counts per sample was 0.17 with the archive's assignment and 0.30 with NASA's, and the two counts measure different things (OTUs, operational taxonomic units, at 97% similarity in the paper; sequence variants in NASA's table). |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and BioSample: exactly SP7 and SP8 of 15 samples have a location different from their BioSample record. |

## Limits

The paper's table order is an inference, not a sentence in the paper. The community profiles of the two samples support the archive's assignment only weakly, and a second comparison, of species richness with the paper's table, did not decide (correlation 0.17 with the archive's assignment, 0.30 with NASA's). The investigators' original sample sheet would settle it.

## Check it yourself

1. Open s_OSD-276.txt in study OSD-276 and read 'Factor Value[Sample Location]' for SP7: 'STBD crew quarters air vent'.
2. Open BioSample SAMN06392627 (name SP7): the description is 'lab aft air vent'.
3. Open Table 1 of PMC5827671 and count down to the 7th row: 'Aft lab vent'; the 8th row is 'Starboard crew vent'.

## Correction requested

We ask first for the investigators' original sample sheet, because it is the record that gives the answer. If it confirms the archive, in s_OSD-276.txt, column 'Factor Value[Sample Location]': row SP7, present 'STBD crew quarters air vent', requested 'lab aft air vent'; row SP8, present 'lab aft air vent', requested 'STBD crew quarters air vent'. If it confirms NASA's table, the BioSample and ENA descriptions of SAMN06392627 (SP7) and SAMN06392628 (SP8) need the correction instead. No processed table uses location (the processed files of OSD-276 are per-sample count and taxonomy tables), so none needs regeneration.

## Open for the depositing laboratory

Which location belongs to SP7 and which to SP8, from the investigators' original sample sheet. Whether the archive's descriptions of SAMN06392627 (SP7) and SAMN06392628 (SP8) are correct.

## Script and evidence

Script on the live record: [OSD-276_two_sample_locations_exchanged.py](../../verification-kit/OSD-276_two_sample_locations_exchanged.py). Evidence sheets: [LA03.md](../evidence/label-reading/verification_A/claims/LA03.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
