# R2-030, Genotype text of 2 of 5 mutants gives balloon M0 plants; they are particle-beam M1 plants

*Finding R2-030 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-030 |
| Working id (needed only to find the evidence files) | LP16 |
| Studies | [OSD-210](https://osdr.nasa.gov/bio/repo/data/studies/OSD-210) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-210_mutant_generation_described_wrongly.py](../../verification-kit/OSD-210_mutant_generation_described_wrongly.py) |
| Evidence sheets | [LP16.md](../evidence/label-reading/verification_P/claims/LP16.md) |

## What is wrong

OSD-210 holds five Arabidopsis mutant samples: three from seeds flown on a high-altitude balloon above Antarctica (ANT, generation M0: Mutant #1, Mutant #2 and a pool of Mutants #7 and #8) and two, Mutant #4 and Mutant #5, from the next generation (M1) of seeds exposed to simulated galactic cosmic rays at Brookhaven National Laboratory (BNL). NASA's Genotype factor describes the two BNL mutants, GSM3426326 and GSM3426327, as 'from the M0 generation of ANT plants'. GEO and the paper give them as M1 generation of BNL plants, and NASA's own radiation fields on the same rows name the cosmic-ray simulation of the NASA Space Radiation Laboratory (NSRL) at Brookhaven.

## Where

Study OSD-210, sample table s_OSD-210.txt, column 'Factor Value[Genotype]'; 2 of 5 rows: GSM3426326 and GSM3426327.

## What NASA's record says

Factor Value[Genotype] is 'Mutant #4, from the M0 generation of ANT plants' for GSM3426326 and 'Mutant #5, from the M0 generation of ANT plants' for GSM3426327. The same two rows have Factor Value[Ionizing Radiation] 'mixed radiation' and Parameter Value[ionizing radiation categorized by source] 'NSRL Galactic Cosmic Ray Simulation', while the three balloon rows have 'background radiation' and 'stratosphere'. NASA's own 'nucleic acid extraction' protocol in i_Investigation.txt names the sequenced samples, among them 'Mutant4-M1BNL H13-1 H10' and 'Mutant5-M1BNL P18-3 F3'.

## What the independent source says

GEO series GSE121111, read on 19 December 2026 (UTC): GSM3426326 is titled 'Mutant4-M1BNL_H13-1 H10', with source 'Mutant #4, from the M1 generation of BNL plants, from Plate 1 of bin H13, on grid H10' and 'radiation environment: Simulated Cosmic Radiation'; GSM3426327 is titled 'Mutant5-M1BNL_P18-3 F3', with source 'Mutant #5, from the M1 generation of BNL plants, from Plate 3 of bin P18, on grid F3' and 'radiation environment: Simulated Cosmic Radiation'. The paper (Califar et al., Gravitational and Space Research 6(2):54-73, doi 10.2478/gsr-2018-0010) names the sequenced mutants Mutant1-M0ANT W3-2 D7, Mutant2-M0ANT H16-2 K9, Mutant4-M1BNL H13-1 H10 and Mutant5-M1BNL P18-3 F3 (generation numbers set as subscripts).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** The depositors' record is GEO's sample records and the paper, which both give the two mutants as M1 BNL plants (Mutant4-M1BNL, Mutant5-M1BNL). The further line is NASA's own record: the radiation fields on the same two rows name the beam ('NSRL Galactic Cosmic Ray Simulation') and not the balloon flight ('stratosphere', as on the three balloon rows), and NASA's protocol text names the two samples 'Mutant4-M1BNL' and 'Mutant5-M1BNL'.

## How we know

GEO and the paper agree with each other, with NASA's own radiation fields on the same two rows and with NASA's own protocol text; only NASA's Genotype text differs, and it carries the words 'from the M0 generation of ANT plants' of the three balloon rows.

## What is built on it

No NASA processed table uses this value. NASA holds the five raw sequencing read files and the metadata only. Anyone reading the Genotype text is told the wrong exposure and generation for two of the five mutants.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: 2 of 5 rows. GEO and the paper name these mutants M1 BNL, and NASA's own radiation fields on the same rows name the NSRL beam. |
| Blind check | A separate run of the tool, asked to compare the genotype and generation text of the beam-irradiated mutants with the archive record and not told what we had found, reported the same 2 of 5 rows and the same corrected text from GEO. |
| Defence review | Stands with a caveat on the consequence only. The labels are unique to each sample, so nothing is grouped by them; the radiation factor of the two rows is right. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: exactly GSM3426326 and GSM3426327 read M0 and ANT in NASA's record and M1 and BNL in GEO. Finding reproduced. |

## Limits

Each mutant has a Genotype value of its own, so the wrong text changes no grouping of samples; this is the defence review's caveat, and it limits the consequence, not the finding.

## Check it yourself

1. Open s_OSD-210.txt from the OSD-210 metadata archive: rows GSM3426326 and GSM3426327 read 'from the M0 generation of ANT plants' in Factor Value[Genotype] (column 13) and 'NSRL Galactic Cosmic Ray Simulation' in Parameter Value[ionizing radiation categorized by source] (column 53).
2. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM3426326: title 'Mutant4-M1BNL_H13-1 H10', source 'Mutant #4, from the M1 generation of BNL plants, from Plate 1 of bin H13, on grid H10'. GSM3426327 reads the same way for Mutant #5.

## Correction requested

In s_OSD-210.txt set Factor Value[Genotype] of GSM3426326 from 'Mutant #4, from the M0 generation of ANT plants' to 'Mutant #4, from the M1 generation of BNL plants' and of GSM3426327 from 'Mutant #5, from the M0 generation of ANT plants' to 'Mutant #5, from the M1 generation of BNL plants', as in GEO. No processed table exists to regenerate.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-210_mutant_generation_described_wrongly.py](../../verification-kit/OSD-210_mutant_generation_described_wrongly.py). Evidence sheets: [LP16.md](../evidence/label-reading/verification_P/claims/LP16.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
