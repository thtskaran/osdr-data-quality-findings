# V7-G  OSD-190 organism missing for 18 samples; OSD-70 gravity values "12G" and "6G"

## Claim as given
OSD-190: 18 samples have no organism recorded (worms on a centrifuge at 5, 10, 15 g). OSD-70: gravity values "12G" and "6G" said to be plausible for a fruit-fly hypergravity series.

## What I would see if it were false
Organism present in the ISA tables; or 12 g / 6 g not described in the OSD-70 paper.

## What NASA's record says today (2026-12-18)
- OSD-190, file `s_OSD-190.txt`: column `Characteristics [organism]` (with a space before the bracket) = "Caenorhabditis elegans", term source NCBITAXON, accession http://purl.bioontology.org/ontology/NCBITAXON/6239, in all 18 of 18 rows. Factor values: "15G by centrifugation" (3), "10G" (3), "5G" (3), "1G on Earth" (9).
- Live JSON `https://osdr.nasa.gov/osdr/data/osd/meta/190`: each sample has `"characteristics": []` (no organism), and the second interface `https://visualization.osdr.nasa.gov/biodata/api/v2/dataset/OSD-190/?format=json` gives `"organism": ""`. Catalogue (derived locally) also blank for the 18.
- So the organism is recorded in the ISA tab files but is invisible in NASA's JSON/API. The cause visible in the file: the header is spelled `Characteristics [organism]` (space), not `Characteristics[organism]`; 12 studies have the spaced Characteristics headers (OSD-20, 36, 46, 55, 56, 107, 124, 127, 140, 157, 159, 190). I did not test the JSON of the other 11.
- OSD-161 also has 2 blank organisms in the catalogue; both are "Empty pool 1/2" samples (legitimately no organism).
- OSD-70 (catalogue/studies.csv; `s_OSD-70.txt`): "12G with centrifugation" 10 rows, "6G with centrifugation" 8 rows, with "1G with centrifugation" 11, "1G with magnetic levitator" 6, "uG with random positioning machine", etc.

## What the original deposit and paper say
- OSD-190: ArrayExpress/GEO GSE38877 (public 22 Jun 2013): "!Series_sample_organism = Caenorhabditis elegans"; summary "Worms spun at higher than normal g values for 4 days on 20G centrifuge"; protocol: "5x, 10x, 15x unit gravity", "3 replicates for each G level" (x 3 levels + controls = 18 arrays). No paper (doi/pubmed empty).
- OSD-70: Herranz et al., BMC Evolutionary Biology 2013, 13:133 (10.1186/1471-2148-13-133), full text read: "Each row represents an altered gravity level or an internal control (12 g, 6 g, rotational control, ug sim (RPM), 0 g*, 1 g*, 2 g*, 1 g Open container control)"; the 12 g and 6 g experiments are the Large Diameter Centrifuge (ESA-ESTEC) hypergravity runs. So 12G and 6G are correct.

## Method
Read s_ tables; compared JSON, viz API and GEO; read the BMC paper (saved papers/osd70.txt).

## Result
- OSD-190: "no organism for 18 samples" is TRUE for NASA's JSON API and the study listing (organism empty), FALSE for NASA's ISA files (organism present for 18/18). The gravity values 5, 10, 15 g are right.
- OSD-70: values correct; not an error. (Unrelated, noted: "Normal Termperature" typo in OSD-70 group names; not examined further.)

## Innocent explanations considered
Header formatting is the likely cause (parser expects `Characteristics[organism]`); I did not read NASA's parser. Not claimed.

## Verdict
V7-G(a) OSD-190: CONFIRMED IN PART (missing in the JSON/API layer, present in the ISA files). V7-G(b) OSD-70: NOT CONFIRMED as an error (correct and consistent with paper).

## Who appears to be wrong
NASA's metadata conversion (ISA-Tab -> JSON/API) for OSD-190; the original ISA file is right.

## Correction to request
OSD-190: rename the header `Characteristics [organism]` to `Characteristics[organism]` (and the other `Characteristics [..]`, `Factor Value [..]` headers in the 12 affected studies) and regenerate the JSON; or make the converter tolerate spaces. Evidence: the ISA file itself.

## Five-minute check
Open https://visualization.osdr.nasa.gov/biodata/api/v2/dataset/OSD-190/?format=json and look for "organism": "". Open s_OSD-190.txt: column "Characteristics [organism]".

## Confidence
High for the observation; medium for the cause.

## Scripts and outputs
live/meta_190.json, live/viz_190.json, live/GSE38877_brief.txt, papers/osd70.txt, /tmp scratch g1.py (header scan; copied below not needed).
