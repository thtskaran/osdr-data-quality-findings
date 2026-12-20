# Re-test of the first report (19 December 2026 (UTC))

After the report was sent to NASA on 18 December 2026, every one of its 42 findings was re-derived from scratch from NASA's current files, by a run of the tool that first worked without reading the earlier scripts. The live service was compared with our copy of 17 December on 19 December.
Where the re-test's number differed from the report's, a third derivation, with its settings written before it ran, traced the difference to its cause. The corrections that follow are in [../CORRECTIONS.md](../CORRECTIONS.md).

Totals: 32 stand exactly as written; 9 needed a number or phrase corrected; 1 (first report B2) named five samples where at least eight are affected; none falls; NASA had corrected none.

| Folder | What it holds |
|---|---|
| [`retest/`](retest) | The re-derivation of all 42 findings: `RESULT.md`, the table of verdicts (`ledger.csv`, one row per finding), scripts with saved outputs, and the live comparison of file lists and ISA archives (`live/`) |
| [`adjudication-numbers/`](adjudication-numbers) | The third derivation of twelve numbers in first report findings A3, A4, A5, A8, A9, A10, B2, B3 and C1; `stated-before-running.md` holds the settings written down before it ran |
| [`adjudication-plants/`](adjudication-plants) | The third derivation of four differences in first report findings A1 (OSD-217) and D3 (OSD-218/OSD-281); `stated-before-running.md` as above |

The scripts read NASA's downloaded files and will not run without them; the saved outputs are what the numbers were read from. Any script can be run with Python 3 once the files it reads are in place.

## What is not included

Working notes and logs; the draft corrections that each adjudication ended with (the corrections are in [../CORRECTIONS.md](../CORRECTIONS.md)); copies of NASA's or the archives' records; files larger than 500 KB; and scripts that need analysis code that is not in this repository (their saved outputs are included).
