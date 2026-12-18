# V8-C  OSD-952 (Rodent Research-1 habitat video): light/dark labels in the clip metadata versus the inference table

## Claim as given
For 10 of 177 flight clips the light or dark phase in the study's sample metadata disagrees with the phase in the inference table, and 8 inference-table labels contradict the stated lights-on period of 06:00 to 18:00 UTC given the clip's own timestamp.

## What I would see if it were false
The two tables would agree for all 177 clips (matching on clip name), and every clip stamped inside 06:00-18:00 UTC would be Light and every other clip Dark; where a clip is stamped just outside the window the video would show the phase the label says only if the timestamp were off.

## What NASA's record says today
- Live service looked at 2026-12-18 ~11:05 and ~12:15 UTC: `https://osdr.nasa.gov/osdr/data/osd/files/952` lists `LSDS-168_Behavioral Segmentation_inferences_aligned.csv` (108146317 bytes, date_updated 1777620408.894) and `OSD-952_metadata_OSD-952-ISA.zip` (657820 bytes, 1778130214.302): identical to the local copies of 17 Dec. Not corrected.
- Sample metadata: `s_OSD-952.txt` (177 rows, one per clip), columns `Parameter Value[Recording Date]`, `[Recording Time (UTC)]`, `[Recording Light Cycle]` (Dark 121, Light 56), `Factor Value[Mission Time]`. Habitat light schedule in the same file: "12 h light/dark cycle"; the investigation file says "(0600-1800 GMT light)".
- Inference table: `LSDS-168_Behavioral Segmentation_inferences_aligned.csv`, one row per frame-behaviour, columns original_frame, predicted_behavior, Day, Light Cycle Phase, original_file, global_frame_index. 177 distinct original_file values, each with exactly one (Day, phase) pair (Dark 131, Light 46).
- The two tables share 177 identical clip names (all matched exactly, no unmatched on either side).

## What the original deposit and paper say
- Paper: "Automated behavioral segmentation and markerless pose tracking of mice during spaceflight" (bioRxiv 2026.04.30.721950; PMC13345185). Methods: "Mice were kept on a 12h/12h light/dark cycle (0600-1800 GMT light)"; "Video capture began on flight day 5 ... were captured between 15 minutes and 2 hours following the start of a light cycle phase. Timestamps and recording dates conform to the ISS National Laboratory's GMT+0 timezone."; "Of the 354 archived flight and ground filter videos, only 177 were flight videos of suitable quality."
- Mission documentation of the schedule: Ronca et al., Sci Rep 2019 (doi 10.1038/s41598-019-40789-y) "12:12 hour dark/light cycle (lights on: 0600-1800 GMT)" and "Validation of a New Rodent Experimental System to Investigate Consequences of Long Duration Space Habitation", Sci Rep 2020 (PMC7012842) "Lights were programmed on a 12:12 hr light/dark cycle (6:00-18:00 GMT, lights on)" for the flight Habitats for the whole flight; I found no mention of any shift of the schedule during the mission. So: source = those two papers (NASA RR-1 teams); time base = GMT = UTC; not changed. Ronca et al. also state that on a day around L+30 hourly around-the-clock video was taken starting 19:00 and that "video corresponding to 1700-1900 hr and 0530-0730 hr was not captured", i.e. that hourly set includes night-time clips such as 02:00-03:00.
- Video itself: not public. NASA states original video is "available upon request through the RR-1 payload record". What is public is the pose-estimation training package `LSDS-168_Pose Estimation_splits.undistorted.seed0-...zip` (607,706,775 bytes; I downloaded it; total download for this claim ~0.62 GB, under the 2 GB limit) whose SLEAP `.pkg.slp` files embed 1,967 labelled PNG frames from 27 clip-files (in `Light Cycle` and `Dark Cycle` folders named by the depositors).

## Method (including controls and error rate)
1. Joined `s_OSD-952.txt` and the inference table on clip name (script c1, c2). Schedule label = Light if 06:00 <= time < 18:00 UTC. Clip time from `Recording Time (UTC)`; it equals the time in the file name for all 177 (51 differ only by a missing leading zero, e.g. 6:02:15 vs 06:02:15).
2. Behaviour fingerprint (c5): from the inference table, the fraction of frames per predicted behaviour per clip; mice are nocturnal, so dark clips should show much eating/circling and few frames with no mouse in view (class "background"), light clips the opposite. Reference groups are the clips whose label, schedule and tables all agree.
3. Video content (c7, c10, c11): decoded the embedded frames; per-frame brightness, colour-spread and distribution features; logistic classifier IR (dark phase: infrared) vs white-light (light phase) trained only on clips whose phase is beyond doubt (dark: start 18:00-20:30 UTC, 8 clips; light: start 06:20-12:00 UTC, 7 clips), validated leave-one-clip-out. Error rate: frame level accuracy 0.83 (sensitivity for light 0.64, specificity for dark 0.89), AUC 0.91; clip level accuracy 14/15 (0.93). It is a moderate classifier, so I use it on one-minute bins and read frames by eye (montages in `external/verification/v8_crew_file_video_qpcr/montage1.png`, `montage2.png`).
4. No software installed system-wide: h5py was unpacked from a PyPI wheel into `external/verification/v8_crew_file_video_qpcr/pylib`.

## Result
Numbers reproduce exactly: meta Dark / inference Dark 121, meta Light / inference Light 46, meta Light / inference Dark 10, meta Dark / inference Light 0 (c2_compare_phase.out). Against the 06:00-18:00 rule: metadata is wrong for 18 clips (10 + the 8 below), inference table wrong for 8.

### Group 1 - 10 clips, metadata says Light, inference table says Dark
| clip | recorded (UTC) | metadata | inference |
|---|---|---|---|
| 298_03-07-50_5002_Feeder_1.1 and _Feeder_2.1 | 26-Oct-2014 03:07:50 | Light | Dark |
| 298_03-19-05_5002-Feeder_1.1 and 298_03-19-05_5002_Feeder_2.1 | 26-Oct-2014 03:19:05 | Light | Dark |
| 299_02-37-46_5002_Feeder_1.1 and _Feeder_2.1 | 27-Oct-2014 02:37:46 | Light | Dark |
| 300_03-00-37_5002_Feeder_1.1 and _Feeder_2.1 | 28-Oct-2014 03:00:37 | Light | Dark |
| 301_02-21-39_5002_Feeder_1.1 and _Feeder_2.1 | 29-Oct-2014 02:21:39 | Light | Dark |
All ten are 02:21-03:19 UTC, which is 2.7 to 3.7 hours before lights-on. Every other clip of these days is labelled consistently (e.g. 299_08-18-00 Light/Light, 299_18-01-25 and 299_23-07-40 Dark/Dark). Evidence on which table is right:
- Schedule: 02-03 UTC is mid-dark-phase on a 06:00-18:00 lights-on schedule that the mission papers say was constant. A Light label at 02:37 followed by Dark at 18:01 the same day would be a 15-hour light period, not 12:12.
- Behaviour (c5): these 10 clips show eating in 98.8-100% of frames, circling in 69-100%, and "background" (no mouse) in 0-0.7% of frames; reference dark clips (n=121) average eating 0.71, circling 0.63, background 0.07; reference light clips (n=38) eating 0.14, circling 0.05, background 0.60. They are dark-phase behaviour.
- Not testable by pixels: none of these 10 clips is in the public pose package (their raw video is not public), so the white-light/IR check could not be run on them. Verdict rests on the schedule, the mission papers and behaviour. (A curator with access to the video can settle it in seconds: dark phase is infrared.)
So the sample metadata `Recording Light Cycle = Light` is wrong for these 10; the inference table is right.

### Group 2 - 8 clips stamped before 06:00 UTC, labelled Light in BOTH tables
| clip | stamp (UTC) | what the frames show (c11, one-minute bins, P(white light); n frames) |
|---|---|---|
| 272_05-54-27_1389_Feeder_1 / _Feeder_2 (30-Sep) | 05:54:27 | F1: 0.70 in minute 0 (n=30), then 1.00 to the end; F2 (7 frames) 1.00. White light from (almost) the start. |
| 278_05-56-58_5002_feeder_1 / _feeder_2 (06-Oct) | 05:56:58 | F2 (F1 not in the public package): 0.45, 0.42, 0.58 in minutes 0-2 (IR-like), 1.00 from minute 3 on. Lights switch on about 3 min into the clip, i.e. at ~06:00 as scheduled; clip starts in the dark phase and is mostly Light. |
| 279_05-43-25_5002_Feeder_1 / _Feeder_2 (07-Oct) | 05:43:25 | both 1.00 from the first frames: white light already at (or before) the stamp, ~17 minutes before 06:00. |
| 282_05-53-12_5002_Feeder_1 / _Feeder_2 (10-Oct) | 05:53:12 | F2 (F1 not in package): 0.03, 0.02, 0.05 in minutes 0-2, 0.98-1.00 from minute 3: lights on ~3-4 min after the stamp, i.e. ~05:56-05:57. |
Controls: the 06:00:00 to 06:00:13 clips (280, 281, 275, 277; Oct 3-9) are white light from the first frame (P 0.98-1.00), so lights are on by ~06:00:00 on those days. Seen with the schedule: the lights come on at about 06:00 UTC on the days checked (278 transitions at ~06:00:00), the clip stamps of 272, 279 and 282 are 0-17 minutes earlier than the true recording time or lights-on, and clips straddling the change are mixed.
Conclusion for group 2: the phase LABEL (Light) in the inference table, and in the metadata, matches what the video shows for most or all frames of every one of these clips (6 of 8 examined; the two Feeder_1 partners of 278 and 282 are the same recordings on the other camera and share the stamp). The claimed "contradiction" arises only if the stamp is taken as exact; it is a few minutes of timestamp imprecision (or a start-of-capture versus trimmed-clip offset: the depositors' files are "Trimmed Videos") rather than a wrong label. 278_05-56-58 contains a mix of dark and light frames; a single label for such a clip is a simplification.

## Innocent explanations considered
- Different time zone or daylight saving: all documents say GMT/UTC; the stamps are UTC in both ISA and file names; schedule did not change.
- Intentional re-labelling by the depositors from video content: that would explain group 2 (Light for clips that are lit) and is consistent with the inference table's folder names; it does not explain group 1 (nothing in the video-derived behaviour supports Light).
- How the metadata label may have been produced: in `s_OSD-952.txt` every one of the 177 clips stamped before 12:00 UTC (hours 02:21 to 11:37, including all 18 stamped before 06:00) is Light and every clip stamped after 12:00 (18:01 to 23:08) is Dark. That is a perfect split at noon, which is what a morning-equals-light rule would give and not what a 06:00-18:00 schedule gives. This is an observation (c2), not proof of how the field was filled. The inference table's phase is not a noon rule (it says Dark for the 10 group-1 clips), so it was set differently (the depositors' folder names `Light Cycle` / `Dark Cycle`).
- Sampling design: Ronca et al. describe an hourly around-the-clock set including night hours, which explains why night clips exist at 02-03 UTC; it makes a Light label for them less, not more, plausible.

## Verdict
CONFIRMED IN PART.
- "10 of 177 clips: metadata vs inference table disagree": CONFIRMED exactly (and the inference table is the correct one; metadata wrong). A record error in the sample metadata field `Recording Light Cycle`.
- "8 inference-table labels contradict the 06:00-18:00 lights-on period given the clip's timestamp": TRUE as arithmetic but NOT AN ERROR OF THE LABEL: video frames show white light for these clips (or the switch at ~06:00 within the clip). It reflects timestamp precision (or clip trimming), so no correction of the phase labels. A note on timestamp precision would be a courtesy.

## Who appears to be wrong
Group 1: NASA's sample metadata (`s_OSD-952.txt`, Recording Light Cycle) - ultimately whoever compiled the clip table (depositor or NASA curation). Group 2: nobody; timestamps are approximate.

## Correction to request
In `s_OSD-952.txt` (and the matching "Sample Collection" source in OSDR's sample table), set `Parameter Value[Recording Light Cycle]` from Light to Dark for the 10 samples listed in group 1. Optional: document that file-name times are the capture request/start times with a precision of minutes and that clips near 06:00 can straddle lights-on. Raise with the depositors (Space-SLEAP authors, talmolab) only if they hold the video: they can confirm group 1 by showing one frame of any of those clips.

## Five-minute check
Open `s_OSD-952.txt` in a spreadsheet, filter `Parameter Value[Recording Time (UTC)]` for 2:xx and 3:xx and `[Recording Light Cycle]` = Light: exactly 10 rows. In the inference CSV, filter `original_file` = 298_03-07-50_5002_Feeder_1.1 (or any of the others): `Light Cycle Phase` = Dark for every row. The habitat schedule (investigation file: "0600-1800 GMT light") says 03:07 UTC is dark.

## Confidence
High for the 10-clip metadata error (three independent lines: schedule, mission papers' constant 06:00-18:00, behaviour fingerprint) although the pixel check was not possible for them; medium-high for group 2 (frames, moderate classifier). Would be raised by one frame from any group-1 clip (from NASA's RR-1 payload video, on request).

## Scripts and outputs
checks/c1_load_tables.py, c2_compare_phase.py (+.out, c2_merged_clips.csv), c5_behaviour_fingerprint.py (+.out,.csv), c7_frame_colour.py, c8_phase_from_frames.py (first, colour-only classifier; superseded), c9_extract_selected.py, c10_frame_features.py, c11_classify_frames.py (+.out). Images and downloads: external/verification/v8_crew_file_video_qpcr/c/ (splits.zip, frames/, sel/), montage1.png, montage2.png.
