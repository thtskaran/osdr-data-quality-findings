# G2 (OSD-531) pre-registration, written before opening the array data

Written 2026-12-19, after reading NASA's ISA rows and GEO's channel records for GSM1410577-80, before
decompressing or reading any of NASA's four raw array files and before reading the paper's results.

## Design taken from GEO (to be tested)

| Array | GEO ch1 (Cy5) | GEO ch2 (Cy3) |
|---|---|---|
| GSM1410577 (10 min rep1) | Lower flank | Upper flank |
| GSM1410578 (10 min rep2, dye swap) | Upper flank | Lower flank |
| GSM1410579 (30 min rep1) | Lower flank | Upper flank |
| GSM1410580 (30 min rep2, dye swap) | Upper flank | Lower flank |

NASA's rows agree with GEO for channel 1 and give channel 2 the same flank as channel 1.

## Genes (Arabidopsis AGI), chosen from general knowledge of early auxin-responsive families

- Aux/IAA: IAA1 AT4G14560, IAA2 AT3G23030, IAA3/SHY2 AT1G04240, IAA5 AT1G15580, IAA19 AT3G15540,
  IAA29 AT4G32280
- SAUR: SAUR9 AT4G36110, SAUR15 (SAUR-AC1) AT4G38850, SAUR19 AT5G18010, SAUR20 AT5G18020, SAUR21 AT5G18030,
  SAUR22 AT5G18050, SAUR23 AT5G18060, SAUR24 AT5G18080
- GH3: GH3.1 AT2G14960, GH3.3 AT2G23170, GH3.5 AT4G27260, GH3.6 AT5G54510
- other early auxin genes: LBD16 AT2G42430, LBD29 AT3G58190, ACS4 AT2G22810

## Expected sign

After gravistimulation auxin accumulates in the lower flank, so these genes should be higher in the lower flank:
log2(lower/upper) > 0, clearer at 30 min than at 10 min (10 min may be near zero).

If GEO's channel records are right: log2(Cy5/Cy3) > 0 on GSM1410577 and GSM1410579, and < 0 on the
dye-swapped GSM1410578 and GSM1410580 (the sign flips with the dye swap).

If NASA's channel-2 labels were right (both channels the same flank on every array), there is no flank contrast
on any array and the auxin set should not differ from housekeeping genes in any consistent direction, let alone
flip with the dye swap.

## Negative controls (expected log2 ratio near 0 and no flip)

ACT2 AT3G18780, ACT8 AT1G49240, UBQ10 AT4G05320, GAPC1 AT3G04120, EF1A AT5G60390, PP2AA3 AT1G13320,
TUB4 AT5G44340, PEX4 AT5G25760.

## Statistic

Per array: log2(rProcessedSignal / gProcessedSignal) per probe (Agilent Feature Extraction columns; r = Cy5,
g = Cy3), centred on the array's median over all non-control probes; per gene the mean over its probes.
Summaries: median over the auxin set per array; the dye-swap-corrected flank effect per time point
= (ratio_rep1 - ratio_rep2) / 2, which removes gene-specific dye bias. Sign test over the auxin genes at 30 min.
A gene is used only if it is above background in both channels (gIsWellAboveBG and rIsWellAboveBG = 1, if
those columns are present), on at least one array.
