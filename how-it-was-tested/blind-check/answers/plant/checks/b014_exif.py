"""B014: OSD-120 image rows. Compare Parameter Value[Date Photo Taken YYYY-MM-DD] of each of the 90 rows with the
photograph's own EXIF capture date (DateTimeOriginal, tag 0x9003; fall back to DateTime 0x0132 only if absent),
read from the first 128 KB of each served file, and with the curation workbook's ImageMetadata tab (Date Taken).
Test stated before running: a row agrees if the calendar date in the assay equals the EXIF capture date (any time
zone shift of a few hours could move a date by one day, so rows differing by exactly one day are listed separately).
Rows with no file or a file not served cannot be compared.
Also: test whether the assay dates are an arithmetic series (one day per row), which would indicate an autofill."""
import os
import io
import datetime as dt
import pandas as pd
from PIL import Image

ROOT = "."
Q = f"{ROOT}/blind-check/answers/plant/checks"
E = f"{ROOT}/downloads"
a = pd.read_csv(f"{ROOT}/data/OSD-120/OSD-120_metadata_OSD-120-ISA/a_OSD-120_image-analysis_photography_cara.txt",
                sep="\t", dtype=str).fillna("")
a = a.rename(columns={"Parameter Value[Raw image files]": "file",
                      "Parameter Value[Date Photo Taken YYYY-MM-DD]": "date",
                      "Parameter Value[Camera Make And Model]": "camera"})
img = pd.read_csv(f"{Q}/xlsx_osd120/OSD-120_sup_images_correlated-08-June-2023__sheet2.tsv", sep="\t", dtype=str).fillna("")
meta = pd.read_csv(f"{Q}/xlsx_osd120/OSD-120_sup_images_correlated-08-June-2023__sheet5.tsv", sep="\t", dtype=str).fillna("")
orig_by_final = dict(zip(img["Final File Name"], img["File_Name"]))
wbdate_by_orig = dict(zip(meta["Filename"], meta["Date Taken"]))
wbcam_by_orig = dict(zip(meta["Filename"], meta["Camera Model"]))


def exif_dates(path):
    with open(path, "rb") as fh:
        data = fh.read()
    im = Image.open(io.BytesIO(data))
    ex = im.getexif()
    dto = None
    try:
        sub = ex.get_ifd(0x8769)
        dto = sub.get(0x9003)
    except Exception:
        pass
    return dto, ex.get(0x0132), ex.get(0x0110)


rows = []
for i, r in a.iterrows():
    f = r["file"]
    p = os.path.join(E, f + ".head") if f else ""
    dto = dtm = model = None
    status = ""
    if not f:
        status = "no file in row"
    elif not os.path.exists(p) or os.path.getsize(p) < 1000:
        status = "file not fetched/not served"
    else:
        try:
            dto, dtm, model = exif_dates(p)
        except Exception as e:  # noqa
            status = f"exif read error {e}"
    exif_day = (dto or "")[:10].replace(":", "-") if dto else ""
    cmp = ""
    if exif_day:
        d1 = dt.date.fromisoformat(r["date"])
        d2 = dt.date.fromisoformat(exif_day)
        diff = (d1 - d2).days
        cmp = "agree" if diff == 0 else f"differ by {diff} d"
    orig = orig_by_final.get(f, "")
    rows.append(dict(row=i + 1, sample=r["Sample Name"], assay_date=r["date"], assay_camera=r["camera"], file=f,
                     exif_DateTimeOriginal=dto or "", exif_DateTime=dtm or "", exif_model=model or "",
                     wb_orig_name=orig, wb_date_taken=wbdate_by_orig.get(orig, ""),
                     wb_camera=wbcam_by_orig.get(orig, ""), comparison=cmp, status=status))
out = pd.DataFrame(rows)
out.to_csv(f"{Q}/b014_rows.csv", index=False)
print("rows", len(out))
print(out["comparison"].replace("", "not compared").map(lambda s: s if s in ("agree", "not compared") else "differ").value_counts().to_dict())
print(out["status"].value_counts().to_dict())
# EXIF vs workbook date agreement (validation of my reader against the curator's)
both = out[(out.exif_DateTimeOriginal != "") & (out.wb_date_taken != "")]
ok = sum(b.exif_DateTimeOriginal[:10].replace(":", "-") == b.wb_date_taken[:10] for _, b in both.iterrows())
print("EXIF reader vs workbook Date Taken, same calendar day:", ok, "of", len(both))
# arithmetic series test
ds = [dt.date.fromisoformat(x) for x in out.assay_date]
steps = pd.Series([(ds[k + 1] - ds[k]).days for k in range(len(ds) - 1)]).value_counts().to_dict()
print("assay date step between consecutive rows (days -> count):", steps)
print("assay date range", min(ds), max(ds))
ex = sorted({x[:10] for x in out.exif_DateTimeOriginal if x})
print("distinct EXIF capture dates:", ex)
print("rows per EXIF capture day:", out[out.exif_DateTimeOriginal != ""].exif_DateTimeOriginal.str[:10].value_counts().sort_index().to_dict())
print("differences (assay - exif) in days, summary:")
d = []
for _, b in out.iterrows():
    if b.exif_DateTimeOriginal:
        d.append((dt.date.fromisoformat(b.assay_date) - dt.date.fromisoformat(b.exif_DateTimeOriginal[:10].replace(":", "-"))).days)
print(pd.Series(d).describe().to_string())
print("agreeing rows:")
print(out[out.comparison == "agree"][["row", "sample", "assay_date", "exif_DateTimeOriginal"]].to_string())
print(out[["row", "assay_date", "exif_DateTimeOriginal", "exif_model", "assay_camera", "comparison", "status"]].to_string())
