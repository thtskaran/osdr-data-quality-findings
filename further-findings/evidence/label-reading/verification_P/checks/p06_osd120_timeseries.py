"""OSD-120: growth time at harvest. Prints NASA's supplementary sheet tab 'TimeSeries' (image file, photo date and
NASA's age per time point for every plate) and, from tab 'Images', the camera timestamp of every photo with its
Day label, so the days between the first (Day00) and the harvest (Day13) photograph can be counted per plate.
Also compares the 'Date Photo Taken' of NASA's image assay table with the camera timestamps in the 'Images' tab.
python3 p06_osd120_timeseries.py <xlsx> <image assay table>"""
import sys, csv, datetime as dt
from collections import defaultdict
import openpyxl

xlsx, assay = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)

print("== TimeSeries tab (sample | tp1 date, age | tp2 | tp3 | tp4)")
ws = wb["TimeSeries"]
for i, row in enumerate(ws.iter_rows(values_only=True)):
    if i == 0:
        continue
    c = ["" if x is None else str(x) for x in row]
    print(f"{c[0]} | {c[4]} ({c[5]}) | {c[8]} ({c[9]}) | {c[12]} ({c[13]}) | {c[16]} ({c[17]})")

print("\n== Images tab: camera timestamps per plate and Day label")
ws = wb["Images"]
hdr = None
per = defaultdict(dict)
exif_by_file = {}
for i, row in enumerate(ws.iter_rows(values_only=True)):
    c = ["" if x is None else x for x in row]
    if i == 0:
        hdr = [str(x) for x in c]
        continue
    rec = dict(zip(hdr, c))
    name = str(rec.get("Correlated_array", ""))
    day = str(rec.get("Day", ""))
    when = rec.get("Date The Photo Was Taken", "")
    if isinstance(when, str):
        try:
            when = dt.datetime.fromisoformat(when)
        except Exception:
            pass
    exif_by_file[str(rec.get("New Name", ""))] = when
    if isinstance(when, dt.datetime):
        per[name].setdefault(day, []).append(when)
spans = []
for name in sorted(per):
    d = per[name]
    line = "; ".join(f"{k}: {min(v).date()}" for k, v in sorted(d.items()))
    if "Day00" in d and "Day13" in d:
        span = (min(d["Day13"]).date() - min(d["Day00"]).date()).days
        spans.append(span)
        line += f"  -> Day00 to Day13 = {span} days"
    print(f"{name}: {line}")
if spans:
    print(f"plates with both Day00 and Day13 photos: {len(spans)}; spans (days): {sorted(spans)}")

print("\n== image assay table 'Date Photo Taken' against the camera timestamp of the file it links")
with open(assay, newline="") as fh:
    r = csv.reader(fh, delimiter="\t")
    h = next(r)
    di = h.index("Parameter Value[Date Photo Taken YYYY-MM-DD]")
    fi = h.index("Parameter Value[Raw image files]")
    agree = differ = unknown = 0
    for row in r:
        f = row[fi].split(",")[0].replace("LSDS-33_morphometric-photography_", "").strip()
        ex = exif_by_file.get(f)
        if not f or not isinstance(ex, dt.datetime):
            unknown += 1
            continue
        if row[di] == str(ex.date()):
            agree += 1
        else:
            differ += 1
    print(f"rows agreeing: {agree}; differing: {differ}; no file or no timestamp: {unknown}")
