"""Make nasa_value / archive_value cells verbatim single-cell copies where a finding first summarised several rows.
Usage: fix.py <answers_dir>
"""
import csv
import os
import sys

adir = sys.argv[1]
path = os.path.join(adir, "RP.csv")
rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
cols = list(rows[0].keys())
FIX = {
    ("OSD-8", "GSM738242 1 / GSM738242 2 (and likewise for each GSM)"): {"nasa_value": "GSM738242 1"},
    ("OSD-45", "GSM973427 1 / GSM973427 2 (and likewise for each GSM)"): {"nasa_value": "GSM973427 1"},
    ("OSD-144", "GSM1480712 1 / GSM1480712 2 (and likewise for each GSM)"): {"nasa_value": "GSM1480712 2"},
    ("OSD-144", "Atha_MM2D_cells_Asyn_1G_Rep1; Atha_MM2D_cells_Asyn_1G_Rep2"): {
        "nasa_value": "Atha_MM2D_cells_Asyn_1G_Rep2",
        "archive_value": "557245A02 - 14hr-Gravity_BR1 vs 14hr-Control_BR1",
        "archive_field": "geo_title"},
    ("OSD-120", "Space Flight; Col-0 PhyD"): {"nasa_value": "Space Flight"},
    ("OSD-120", "Atha_Col-0_root_GC_Alight_Rep1_GSM2493759_Day03 / _Day06 / _Day09 / _Day13"): {
        "nasa_value": "Atha_Col-0_root_GC_Alight_Rep1_GSM2493759_Day03"},
    ("OSD-301", "Eves_Miller_Seeds_FLT_noCAAT_Rep1 / Eves_Miller_Seeds_GC_noCAAT_Rep1 / Eves_Miller_Seeds_CTRL_noCAAT_Rep1"): {
        "nasa_value": "Eves_Miller_Seeds_FLT_noCAAT_Rep1"},
}
n = 0
for r in rows:
    k = (r["study"], r["nasa_value"])
    if k in FIX:
        r.update(FIX[k])
        n += 1
with open(path, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print("fixed", n, "of", len(FIX))
