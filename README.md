# Record and data-quality findings in the NASA Open Science Data Repository

A verification report on 42 findings in 80 of the 650 studies in NASA's
[Open Science Data Repository](https://osdr.nasa.gov/bio/) (OSDR), with the evidence, scripts and saved outputs behind every one.

**Read the report: [OSDR-findings-verification-report.pdf](OSDR-findings-verification-report.pdf)** (1.3 MB, 42 pages). **Browse the index: [FINDINGS.md](FINDINGS.md).**

## What this is

While analysing the repository for a research project we found records and tables that contradict their own data. Before reporting
them we tested every one again from nothing, by a second analysis that had no access to the first one's code or results. This
repository holds what survived, and what did not.

- **NASA's own processing is sound.** We tested the direction of every comparison in 421 of NASA's standard result tables
  (21,736 columns) and found none reversed.
- **10 findings change a result in a published table** (group A, below).
- **The rest are smaller:** samples that carry another tissue (B), field values that contradict sister studies or the original
  deposit (C), studies entered twice (D), two patterns in tooling (E), and conventions or formatting where no value is wrong (F).
- **Where the errors entered:** 6 in the original deposit that NASA copied, 8 in the sample as
  collected by the laboratory, 27 in NASA's records, processing or web service, 1 from a convention.
- **We also report what we got wrong:** 8 first observations that did not survive re-testing, and
  9 checks in which the repository proved correct.

### The findings that change a published result

| No. | Study | Finding | Consequence |
|---|---|---|---|
| **A1** | OSD-217 | Six sample labels are crossed, so “flight versus ground” compares leaves with roots | Both flight-versus-ground comparisons in NASA's table are organ comparisons |
| **A2** | OSD-152, OSD-157 | Donor sex, dose and donor grouping are mislabelled for 50 human blood arrays | Dose groups in NASA's comparison tables mix irradiated and unirradiated arrays |
| **A3** | OSD-244 | Ten thymus samples contain little thymus, and they produce most of the flight effect in NASA's table | 5,027 significant genes fall to between 22 and 258 without the affected samples |
| **A4** | OSD-515 | Three flight thymus samples carry muscle and heart tissue and produce about 90% of the flight effect | 3,947 significant genes fall to about 370 without them |
| **A5** | OSD-576 | One “muscle” sample contains no muscle, and its presence changes every comparison in the study | About 1,500 to 2,150 more significant genes once it is excluded |
| **A6** | OSD-771 | The Age factor is wrong for 16 samples, so six of NASA's ten comparison groups mix young and old animals | Comparison groups in the processed tables mix two ages |
| **A7** | OSD-418 | One sample was never processed: its column is a copy of another animal's data | Two columns of the count tables are the same animal; one group has three animals, not four |
| **A8** | OSD-569 | Recovery-period results of the crew blood study have their direction reversed | “Higher after return” reads as “lower”, in two workbooks |
| **A9** | OSD-246 | A results table was computed on a different set of samples from the count table it is published with | The ribosomal-RNA-removed results and counts of this study cannot be used together |
| **A10** | OSD-719 | The run sheet assigns raw files to the wrong samples, so eight columns hold another sample's data | Sex is wrong for four processed columns and radiation group for four; the comparison tables use mixed groups |

The full list of 42 is in [FINDINGS.md](FINDINGS.md).

## What is here

| Path | What it is |
|---|---|
| [`OSDR-findings-verification-report.pdf`](OSDR-findings-verification-report.pdf) | The report. For each finding: what is wrong, where, the evidence, how it was checked, a five-minute check that needs no code, the correction requested, and what still needs confirmation from others |
| [`FINDINGS.md`](FINDINGS.md) | Index of all findings with links to NASA's study pages and to the evidence folders |
| [`evidence/`](evidence) | The evidence, unpacked for browsing: 86 per-claim evidence sheets, 386 scripts with their saved outputs, result tables, and the files that build the report. Start with [`evidence/README.md`](evidence/README.md) |
| [`OSDR-findings-supplement.zip`](OSDR-findings-supplement.zip) | The same evidence as one archive, with a manifest of per-file checksums. Its SHA-256 is printed in the report |
| [`CHECKSUMS.sha256`](CHECKSUMS.sha256) | SHA-256 of the report and of the archive |

Files worth knowing about:

- [`evidence/v1_blood_labels/proposed_relabelling.csv`](evidence/v1_blood_labels/proposed_relabelling.csv) : a proposed relabelling of 50 human blood arrays (finding A2). A proposal, pending the depositing laboratory's records.
- [`evidence/v6_identifiers/osd665_corrected_columns.csv`](evidence/v6_identifiers/osd665_corrected_columns.csv) : corrected tag and body-weight columns for one muscle study (finding C1).
- [`evidence/v2_tissue_identity/all_flags.csv`](evidence/v2_tissue_identity/all_flags.csv) and [`evidence/x2_tissue_second_check/de_consequences.csv`](evidence/x2_tissue_second_check/de_consequences.csv) : tissue-identity flags and their effect on computed comparisons (findings A3 to A5, B1 to B5).
- [`evidence/v5_duplicates/duplicate_scan.csv`](evidence/v5_duplicates/duplicate_scan.csv) : every pair of studies that share samples (findings D1 to D3).
- [`evidence/lead_checks/`](evidence/lead_checks) : short stand-alone checks of the most consequential findings.

## How it was done

The analysis was carried out with Argus ([argus.obvix.io](https://argus.obvix.io)), an AI-assisted research tool. Each candidate
error was examined against NASA's live record, the original deposit and paper, and the raw data where that decides the matter.
Every finding was then derived a second time by an independent analysis that was given only a one-sentence statement of the claim.
Methods were first run on cases where the answer is certain. Findings the second analysis did not reproduce were dropped or
narrowed. The report's second section describes this in full.

Because the verification was automated, each finding comes with a five-minute check that a person can do with a browser and a
spreadsheet, without our code.

## Checking the files

```
sha256sum -c CHECKSUMS.sha256
unzip OSDR-findings-supplement.zip && cd OSDR-findings-supplement && sha256sum -c MANIFEST.sha256
```

The archive's checksum is `e6abaa8b33ab3b533897d054c132cc23adb6c1b62d6432ad046f668af2e48c50`, as printed in the report's last section.

## Status and scope

- The repository copy examined was downloaded on 17 December 2026 and compared with NASA's live service on 18 December 2026, 10:56 to 13:35 UTC. Nothing listed
  here had been corrected at that time.
- Some points cannot be settled from public data and are marked "still to be confirmed by others" in the report and in
  [FINDINGS.md](FINDINGS.md). Where we propose corrected values, they are proposals.
- The list is not complete. Raw reads were examined only where a finding needed them, and several scans cover only studies whose
  processed tables we had.
- NASA's data and the papers are not redistributed here; each evidence sheet names the public files it used.
- Of the 10 findings that change a published result, 6 entered before the data reached NASA, in the original deposits or in
  the samples as collected. This report is offered to help the repository's curators and the depositing laboratories, and the rate of problems found is comparable
  to what published surveys report for other public gene-expression archives.

## Contact

Karan Prasad, [connect@obvix.io](mailto:connect@obvix.io). Corrections to this report are as welcome as the ones it
proposes: please open an issue or write.
