# V5-B: OSD-720 and OSD-825 share 20 samples

## Claim as given
OSD-720 and OSD-825 share 20 samples (same original sample records and data), control animals of one original series split across two entries; the reuse is not stated in either description.

## What I would see if it were false
Different GSM ids; different raw files; no wording about sharing anywhere.

## What NASA's record says today
Live 2026-12-18 ~11:05 UTC; file lists identical to the 17 Dec manifest (1,114 and 754 files, no differences).
- OSD-720 (radiation, PMID 39966642), OSD-825 (Western diet, PMID 39732652); both released 17-Jul-2024; both Data Source Accession GSE272168.
- Shared samples: GSM8394927-31, 947-51, 967-71, 987-91 (20). In OSD-720 they are "sham irradiated" (440/660/550 d after IR); in OSD-825 "Normal Diet" (530/750/640 d of age). The ages are consistent (mice were 3 months old at IR: 90+440=530, 90+660=750, 90+550=640), so they are the same animals under two labels.
- Declaration: NOT in either description, but YES in the ISA/metadata "Nucleic Acid Extraction" protocol description of each study: OSD-720: "The samples from the sham-irradiated animals are shared in OSD-825."; OSD-825: "The samples from the normal diet-fed animals are shared in OSD-720." (local ISA `i_Investigation.txt` of both, and live `meta/720`, `meta/825`; also in the visualization API `viz_720.json`). `scan_declared_refs.tsv` shows these two as the only such statements for this pair.
- File names in the data folder use GLDS-699 (OSD-720) and GLDS-701 (OSD-825): the GLDS number differs from the OSD number (not an error; the investigation lists the GLDS id).

## Original deposit
GEO GSE272168 (80 samples, public 17 Jul 2024, last update 11 Mar 2025, PMIDs 39732652 and 39966642): one series for both papers; summary says "Control groups consisted of non-irradiated (non-IR) mice and normal diet-fed mice. Control groups were followed up similarly to the treatment groups." Sample GSM8394927 = title M6, diet Normal, field Sham, dose 0 cGy (`GSE272168_brief.txt`, `GSM8394927.txt`). 60 (OSD-720) + 40 (OSD-825) - 20 shared = 80 = whole series.

## Method
`checks/pair_compare_rnaseq.py 720 825`: raw FASTQ md5 from each study's `raw_md5sum` tsv; STAR/RSEM unnormalised counts for shared sample columns; normalised/VST for information. Also full-vector fingerprints (d_compare_rnaseq).

## Result
- Raw FASTQ: 40 files (20 samples x R1,R2) with the same name; md5 identical for 40/40.
- STAR and RSEM unnormalised counts: 20/20 samples exactly identical on all 57,186 genes.
- Normalised and VST counts differ (Pearson >=0.99996 / 0.9999) because each study is normalised with its own sample set (24,751 vs 23,435 genes after filtering).
- Manifest: 240 files with same name stem and size, 180 >=100 KB.

## Innocent explanations
Intended sharing of controls from one animal cohort: yes, and stated in the protocol text and the GEO summary.

## Verdict
CONFIRMED IN PART. Data identity confirmed (byte-identical raw reads, identical counts). "Not stated in either description" is literally true, but the reuse IS declared in the Nucleic Acid Extraction protocol text of both records, and both cite GSE272168. So it is declared (weakly: free text in a protocol field, not in the description or a structured field), intended, legitimate reuse; not an error of data.

## Who appears to be wrong
Nobody; at most NASA could make the declaration more visible.

## Correction to request
Optional: repeat the sentence in the study description of both, and populate a structured related-study field. No data change. Pooling users must drop the 20 duplicates (they are the only 20 of 80 GSE272168 samples that overlap).

## Five-minute check
Open OSD-720 on the study page, Protocols tab, "Nucleic Acid Extraction": the sentence about OSD-825. Compare the sample lists: GSM8394927-31 etc. in both. `raw_md5sum` tsv of each study: the same md5 for GSM8394927_*_R1_raw.fastq.gz.

## Confidence
High.

## Scripts and outputs
checks/pair_compare_rnaseq.py, pair_compare_rnaseq_720_825.out, scan_declared_refs.tsv, d_rnaseq_exact_fingerprints.tsv; external/.../GSE272168_brief.txt, GSM8394927.txt, live/OSD-720, OSD-825.
