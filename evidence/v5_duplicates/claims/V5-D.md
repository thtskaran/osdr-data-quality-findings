# V5-D: OSD-152 is contained in OSD-157

## Claim as given
OSD-152 is contained in OSD-157 (the same arrays). (Containment only; another checker studies it in depth.)

## NASA record today
Live 2026-12-18 ~11:07-11:08 UTC; file lists identical to the manifest (61 and 94 files).
- OSD-152: E-GEOD-8917 (GSE8917), 50 Agilent arrays GSM225984-GSM226033, human blood irradiated ex vivo, 6 h and 24 h, released 18-Oct-2008, PMID 18572087.
- OSD-157: E-GEOD-44201 (GSE44201), 75 arrays (50 on platform file G4112A: 6 h and 24 h; 25 on G4112F: 48 h), released 11-Sep-2013, PMID 24168352.
- No reference to OSD-152 in OSD-157's records (description says results "were compared with those from earlier times").

## Evidence
`checks/d1_152_157.py`: the array file name of every G4112A sample of OSD-157 embeds the older GSM id (e.g. GLDS-157_microarray_GSM1080589_GSM225985.txt.gz): 50/50 map one-to-one onto the 50 GSMs of OSD-152. Normalised expression on 41,058 common probes: for every mapped pair Pearson 0.9990-0.9999 (49/50 > 0.999), 99.76-99.77% of values exactly equal (the rest differ; not investigated here), and each 157 sample's best-correlated 152 sample is its mapped partner (50/50). So the same 50 hybridisations were re-submitted to GEO in 2013 under new GSM ids and re-imported by NASA as part of OSD-157; none is a different sample.

## Verdict
CONFIRMED (containment: 50 of 50 arrays of OSD-152 are in OSD-157; OSD-157 additionally has 25 new 48 h arrays). Undeclared in NASA's records (the embedded old GSM id in file names is the only trace).

## Who
Original deposit (GSE44201 re-deposited the older arrays) and NASA's curation (no cross-reference).

## Correction
Cross-reference in both records: "OSD-157 samples GSM1080589-GSM1080648 are the same arrays as OSD-152 (GSM225984-GSM226033)"; mark OSD-152 as subsumed by OSD-157 for the 6 h/24 h data (no deletion). Pooling users must drop one copy (50 samples double counted).

## Confidence
High on containment.

## Outputs
checks/d1_152_157.py/.out
