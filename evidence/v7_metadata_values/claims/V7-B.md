# V7-B  OSD-297: "13.5G by parabolic flight"

## Claim as given
Gravity factor value "13.5G by parabolic flight". A parabolic aircraft flight reaches about 1.8 g; the study description is said to mention a sounding rocket, so the platform in the label is probably wrong.

## What I would see if it were false
The papers and the GEO deposit would describe an aircraft campaign with a 13.5 g phase, or the "parabolic" label would be matched by 75 s / 20 s durations typical of aircraft.

## What NASA's record says today
Looked 2026-12-18. `https://osdr.nasa.gov/osdr/data/osd/meta/297` (saved live/meta_297.json): the string "by parabolic flight" occurs 32 times: "13.5G by parabolic flight" 10 (5 samples x 2 places) and "uG by parabolic flight" 22 (11 samples x 2). ISA `s_OSD-297.txt`, `Factor Value[Altered Gravity]`: 11 x "uG by parabolic flight" (sample titles "U937 300s microgravity", 7 without and 4 with inhibitor SKF96365), 5 x "13.5G by parabolic flight" (titles "U937 75s hypergravity"), 10 x "1G on Earth". Study title (same record): "Dynamic gene expression response to altered gravity in human myelomonocytic U937 cells [sounding rocket]"; description: "exposed to altered gravity during a sounding rocket mission"; catalogue fields: project type High Altitude Study, flight program "TEXUS-49 and TEXUS-51", space program ESRANGE. File list (`/osdr/data/osd/files/297`): raw microarray files dated 2020-05-19, ISA zip `date_updated` 2024-09-21 (epoch 1726879145), so the record has been revised since 2020 without changing these labels.
So NASA's record contradicts itself: title, description, programme say sounding rocket; the two gravity factor values say parabolic flight.

## What the original deposit and paper say
- GEO GSE101299 (public 16 Oct 2018, 26 samples): title "[sounding rocket]", overall design "exposed to altered gravity during a sounding rocket mission"; sample GSM2700800/801: characteristics "altered gravity condition: hypergravity baseline TEXUS campaign", treatment "exposed to altered gravity conditions during a sounding rocket flight". Sample titles carry "75s hypergravity", "300s microgravity", i.e. TEXUS durations (a parabola gives 20 s).
- Paper PMID 30185876, Thiel et al. 2018 Sci Rep, "Rapid coupling between gravitational forces and the transcriptome in human myelomonocytic U937 cells", full text read (PMC6125427, saved as external/.../papers/PMC6125427.txt). Table 1: for the 19th DLR parabolic flight campaign: hyper-g "1.8 g, 20 s", microgravity 20 s; for TEXUS-49: "BL-TX hyp-g [max. 13.5 g, 75 s]", microgravity "[300 s]", plus "H/W 1 g GC", "µg SKF [300 s]" (TEXUS only). Methods: TEXUS-49 "samples were acquired 75 s after lift-off after the hypergravity launch phase and before the microgravity phase, and after 5 min of microgravity flight". Flight profile: "peak thrust acceleration of 6.3 g (first stage), mean 5.03 g ... second stage peak thrust acceleration of 13.5 g, mean thrust acceleration 7.30 g, burnout at 43.0 s, yo-yo despin 56.0 s, engine separation 59.0 s ... 378 s of microgravity with a quality better than 1e-5 g". Sister papers PMC6164947 and PMC6358763 give the same ("max. 13.5 g").
- OSD-297 holds only the TEXUS groups: 26 samples = 6 + 4 hardware 1 g ground controls, 5 hyper-g, 7 + 4 microgravity (5 groups as in the TEXUS column of Table 1). The parabolic-flight part (1.8 g, 20 s) is a different OSDR study family (OSD-172, OSD-283, OSD-485: "1.8G by parabolic flight", "1G by horizontal flight", "uG by parabolic flight").

## Method
Read the ISA tables, live JSON, GEO text and the three papers in full-text search for "13.5", "parabolic", "TEXUS"; cross-checked sample titles and durations. Control: OSD-172 values "1.8G by parabolic flight" match the paper's 1.8 g, showing the labelling convention is otherwise right.

## Result
- Platform is a sounding rocket (TEXUS-49), not an aircraft: for all 16 flight samples (5 hyper-g + 11 micro-g), not only the 13.5G ones. "uG by parabolic flight" (22 mentions) is equally wrong.
- Acceleration profile: 13.5 g is the peak (maximum) thrust acceleration of the second stage; the mean second-stage thrust acceleration was 7.30 g, first stage peak 6.3 g (mean 5.03 g), engines off at 43 s; hypergravity group fixed at 75 s after lift-off; microgravity group fixed after 300 s (about 5 min) of weightlessness (total about 378 s). So "13.5G" is a maximum over about 75 s, not a constant level.
- 13.5 g itself is not an error relative to the paper's "max. 13.5 g".

## Innocent explanations considered
A curator may have applied a default "by parabolic flight" template. No sign of a deliberate reuse. The same article describes both campaigns (parabolic and TEXUS), which probably caused the mix-up; but only TEXUS samples are in this study.

## Verdict
CONFIRMED (platform wording wrong; level "13.5" is the documented peak).

## Who appears to be wrong
NASA's curation of the ISA study table / JSON metadata (not the GEO deposit, which says sounding rocket / TEXUS).

## Correction to request
Record OSD-297, `s_OSD-297.txt` and the JSON `factorValues`, field `Factor Value[Altered Gravity]`:
- "13.5G by parabolic flight" (5 samples, titles "75s hypergravity") -> "13.5G (maximum) by sounding rocket" (or "hypergravity (max 13.5G) by sounding rocket launch phase").
- "uG by parabolic flight" (11 samples, "300s microgravity") -> "uG by sounding rocket".
Evidence: GEO GSE101299 sample characteristics, PMC6125427 Table 1 and Methods.

## Five-minute check
Open https://osdr.nasa.gov/bio/repo/data/studies/OSD-297: read the title ("[sounding rocket]") and the factor values. Open GEO GSE101299 (same title) and the paper's Table 1.

## Confidence
High. Would be raised by the mission documentation of TEXUS-49 (DLR/ESRANGE) for the full acceleration trace; not needed for the verdict.

## Scripts and outputs
live/meta_297.json, live/GSE101299_brief.txt, papers/PMC6125427.txt (all under external/verification/v7_metadata_values/). Local ISA parse shown in this session; `gravity_factor_values.csv` row "13.5G by parabolic flight".
