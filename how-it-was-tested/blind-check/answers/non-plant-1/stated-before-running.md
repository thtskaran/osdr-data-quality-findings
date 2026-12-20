# Stated before running

Predictions and decision rules written down before the checks in this folder were run.

## Written before the checks were run

### Tests and thresholds stated before running
- Text and table briefs (most): exact string or number comparison of NASA's ISA-Tab fields with GEO sample records (text form), ENA file reports, BioSample, and paper text. No thresholds.
- B102 (sex of 8 libraries from reads): panel Xist (female); Ddx3y, Eif2s3y, Kdm5d (male); 25-mers, exact, both strands, k-mers shared between genes dropped, first 400,000 reads. Call MALE if Y reads >= 10 and Xist < Y; FEMALE if Xist >= 10 and Y <= 2; otherwise UNCLEAR. Script checks/b102_sexkmer.py.
- B097, B134 (foreign-tissue share in liver) and B110 (eye): marker sets in checks/markers.py (liver, muscle, pancreas, eye). Share = marker RSEM expected counts / all counts of the sample. For a liver sample, flag if muscle or pancreas share >= 0.5 percent. Validation on known tissues (checks/markers_validation.out): clean liver (OSD-47, 9 samples) had muscle <= 0.001 percent and pancreas <= 0.001 percent; muscle studies had 13 to 18 percent muscle share; kidney (OSD-102) had all sets <= 0.03 percent; eye (OSD-100, 12 samples) had muscle 0.27 to 1.07 percent, so whole-eye samples carry some extraocular muscle and the 0.5 percent rule must not be used for eye. For eye the threshold is muscle >= 3 percent or liver >= 0.5 percent or pancreas >= 0.5 percent. This eye threshold was set AFTER seeing the OSD-100 validation values (a change from the first rule, stated here).
- B127 (mandible raw files): checks/b127_mand.py. Panels BAT and bone (checks/b127_markers.tsv). Decision rule: BAT-like if BAT share >= 1 percent and > 5 times bone share.
