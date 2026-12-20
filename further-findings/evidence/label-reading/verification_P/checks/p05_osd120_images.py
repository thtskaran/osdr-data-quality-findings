"""OSD-120: which image file does NASA's image-analysis assay table attach to each Day13 sample, and what does
NASA's own supplementary sheet (OSD-120_sup_images_correlated-08-June-2023.xlsx) say for the two samples involved?
Reads the xlsx with openpyxl (data only) and prints every row that mentions GSM2493794 or GSM2493773.
python3 p05_osd120_images.py <xlsx> <image assay table>"""
import sys, csv
import openpyxl

xlsx, assay = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
for ws in wb.worksheets:
    print(f"== sheet {ws.title!r}")
    n = 0
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        cells = ["" if c is None else str(c) for c in row]
        if i == 0:
            print("header:", " | ".join(cells))
        n += 1
        if any(("GSM2493794" in c or "GSM2493773" in c) for c in cells):
            print(f"row {i+1}:", " | ".join(cells))
    print("rows:", n)

print("\n== image assay table: rows whose image file names another sample")
with open(assay, newline="") as fh:
    r = csv.reader(fh, delimiter="\t")
    h = next(r)
    ci = h.index("Parameter Value[Raw image files]")
    bad = 0; total = 0
    for row in r:
        total += 1
        sample = row[0]
        files = [f for f in row[ci].split(",") if f.strip()]
        for f in files:
            if sample not in f:
                bad += 1
                print(f"{sample} -> {f}")
    print(f"rows {total}; image links naming another sample: {bad}")
