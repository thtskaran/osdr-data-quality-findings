# Verification protocol

The rules of evidence that every check of a finding followed. "A check" is a run of the tool (see [METHODS.md](METHODS.md)) that tested one claim or one batch of claims. The protocol was written on 18 December 2026; the further rules of section 6 apply to the tests that began on 19 December 2026.

The protocol defines no seriousness scale. Where a check gave a "tier", the scale meant is the one defined in [../README.md](../README.md) (seriousness 1, 2 and 3; the working files call it "tier").

## 1. Purpose

Every claim is tested again from nothing, by a check that has not seen how the claim was first found. A claim that turns out false, weaker than stated, or already fixed by NASA is a result like any other.

## 2. Independence

- A check is given each claim as a plain statement.
- It does not read earlier check scripts or earlier findings on the claim. It writes its own code, and chooses its own marker genes, thresholds and methods, justifying them from the literature or from the data.
- It does not assume that the claim is true. It starts by stating what it would expect to see if the claim were false.

## 3. Where to look, in this order

1. **NASA's record as it is today.** The local copy of NASA's files was downloaded on 17 December 2026. A check confirms it against the live service, because NASA may have corrected something:
   - metadata: `https://osdr.nasa.gov/osdr/data/osd/meta/<n>` (JSON)
   - file list with dates: `https://osdr.nasa.gov/osdr/data/osd/files/<n>`
   - file download: `https://osdr.nasa.gov/geode-py/ws/studies/OSD-<n>/download?source=datamanager&file=<name>`
   - second interface: `https://visualization.osdr.nasa.gov/biodata/api/v2/dataset/OSD-<n>/?format=json`
   - the study page a person would see: `https://osdr.nasa.gov/bio/repo/data/studies/OSD-<n>`

   The date and time of looking and the file's `date_updated` are recorded.
2. **The original deposit**, to find where the error entered: NCBI GEO (series and sample records in text form, `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=<GSE or GSM>&targ=self&form=text&view=full`; series matrix and supplementary files under `https://ftp.ncbi.nlm.nih.gov/geo/series/`), ArrayExpress and BioStudies, the sequence archives (ENA run tables, `https://www.ebi.ac.uk/ena/portal/api/filereport?accession=<project or run>&result=read_run&fields=run_accession,sample_title,sample_alias,fastq_ftp,fastq_md5,fastq_bytes,read_count`), and the paper with its supplement.
3. **The raw data where it decides the matter.** A compressed read file does not have to be downloaded whole: the first part is requested with an HTTP range (`curl -r 0-200000000`), decompressed, and the first few hundred thousand reads are used. Read headers give instrument, run, flow cell and lane. A few hundred thousand reads are enough to count reads matching a short list of marker transcripts by exact k-mer matching in plain Python (transcript sequences from Ensembl's REST service). For array data the raw files are used, not only the normalised table.

Requests to outside services use a generic client name and no personal data, at no more than a few requests per second.

## 4. Standards of proof

- Each claim receives one verdict: CONFIRMED (the record is wrong, shown from primary data); CONFIRMED IN PART (saying exactly which part); NOT CONFIRMED (the record is right, or the evidence does not show an error); ALREADY CORRECTED (wrong in the December copy, right on the live service); CANNOT DETERMINE (saying what is missing). Section 6 gives the verdict words of the later tests.
- Every innocent explanation is considered, and the check says why it does or does not account for what is seen: a biological exception, a documented convention, intended reuse of samples, a quality-control exclusion, a difference of pipeline that is not an error, a detection limit, a mistake in matching identifiers.
- A method is validated on cases where the answer is certain (positive and negative controls) before it is used on the claim, and its error rate is reported.
- The check says who appears to be wrong: NASA's metadata record, NASA's processing, the original deposit that NASA copied, the laboratory (for example contamination at dissection), or nobody.
- Numbers are stated with their source file, row and column. A value that was not read or computed is not stated.
- Scope is exact: which samples, how many of how many.
- What could not be done is stated.

## 5. For each confirmed error: the correction and the five-minute check

The correction says precisely what NASA would need to change, in terms a curator can act on: the file, the field, the current value, the correct value and the evidence for the correct value. If the correct value cannot be known from public data (for example which of two swapped samples is which), the check says so and says who could supply it. If the right action is a note or a flag and not a change of value, it says that. If the fault is in the original deposit, it says what the depositing laboratory or the archive would need to change, and what NASA could do meanwhile.

For each confirmed error the check also gives a **five-minute check**: the shortest sequence of steps by which a curator with a browser and a spreadsheet could see the problem without the check's code.

Each claim has a sheet with these headings: Claim as given; What would be seen if it were false; What NASA's record says today (with URLs, file names, dates); What the original deposit and paper say; Method (including controls and error rate); Result (numbers); Innocent explanations considered; Verdict; Who appears to be wrong; Correction to request; Five-minute check; Confidence (high, medium, low) and what would raise it; Scripts and outputs (paths).

## 6. Further rules of the later tests (from 19 December 2026)

- **NASA's tables.** The current-generation files (names containing GLbulkRNAseq or GLmicroarray) are used. Older-generation tables in the same folders are a trap. Gene counts recomputed from NASA's published count tables lack NASA's per-gene length offsets and can run up to 1.5 times high, so a method is compared with itself.
- **Stated beforehand.** Every test, marker set and threshold is stated in writing before it is run. If one is changed after a result has been seen, that is said.
- **Verdict words for a claim under test:** STANDS, STANDS WITH A CAVEAT, WEAKENED, FALLS, CANNOT TEST. The single piece of evidence that decides the verdict is given, with the strongest argument against the verdict.
- Results are written in plain sentences, with numbers, denominators and intervals.
