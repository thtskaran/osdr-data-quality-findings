"""B010: OSD-120 image rows. For each of the 90 rows of the image assay table compare
(a) Sample Name / Comment[Source] / raw image file with the curation workbook tab 'Final-Assay-Table' (same row order),
(b) the image file's own row in the workbook tab 'Images' (GSM, sample, day, PI's original file name),
(c) GEO GSE94983 sample record for the GSM in the Sample Name (genotype, light, flight/ground, replicate),
(d) presence of the image file on the live file list.
Test stated before running: a row disagrees if any of these identities differ (genotype, light, FLT/GC, rep, GSM, day)."""
import re
import json
import pandas as pd

ROOT = "."
Q = f"{ROOT}/blind-check/answers/plant/checks"
E = f"{ROOT}/downloads"
a = pd.read_csv(f"{ROOT}/data/OSD-120/OSD-120_metadata_OSD-120-ISA/a_OSD-120_image-analysis_photography_cara.txt",
                sep="\t", dtype=str).fillna("")
a = a.rename(columns={"Parameter Value[Raw image files]": "file", "Comment[Source]": "source",
                      "Parameter Value[Date Photo Taken YYYY-MM-DD]": "date"})
fat = pd.read_csv(f"{Q}/xlsx_osd120/OSD-120_sup_images_correlated-08-June-2023__sheet3.tsv", sep="\t", dtype=str,
                  header=0).fillna("")
img = pd.read_csv(f"{Q}/xlsx_osd120/OSD-120_sup_images_correlated-08-June-2023__sheet2.tsv", sep="\t", dtype=str,
                  header=0).fillna("")
files = json.load(open(f"{E}/osdr/files_120.json"))["studies"]["OSD-120"]["study_files"]
svc = {f["file_name"] for f in files}

# GEO
geo = {}
cur = None
for line in open(f"{E}/geo/GSE94983_gsm.txt", encoding="utf-8"):
    if line.startswith("^SAMPLE"):
        cur = line.split("=")[1].strip()
        geo[cur] = {}
    elif line.startswith("!Sample_title") and cur:
        geo[cur]["title"] = line.split("=", 1)[1].strip()


def geo_parse(title):
    m = re.match(r"(Light|Dark) grown, (Ground Control|Spaceflight), (Col-0|WS|PhyD) Rep(\d)", title)
    light = "Alight" if m.group(1) == "Light" else "dark"
    env = "GC" if m.group(2) == "Ground Control" else "FLT"
    gt = {"Col-0": "Col-0", "WS": "Ws", "PhyD": "Col-0-PhyD"}[m.group(3)]
    return gt, env, light, m.group(4)


def name_parse(s):
    m = re.match(r"(?:LSDS-33_morphometric-photography_?)?Atha_(Col-0-PhyD|Col-0|Ws)_root_(GC|FLT)_(Alight|dark)_Rep(\d)_(GSM\d+)(?:_(Day\d+))?", s)
    if not m:
        return None
    return dict(gt=m.group(1), env=m.group(2), light=m.group(3), rep=m.group(4), gsm=m.group(5), day=m.group(6))


img_by_lsds = {r["LSDS_name"]: r for _, r in img.iterrows()}
rows = []
for i, r in a.iterrows():
    sn = name_parse(r["Sample Name"])
    g = geo_parse(geo[sn["gsm"]]["title"])
    geo_ok = (sn["gt"], sn["env"], sn["light"], sn["rep"]) == g
    f = fat.iloc[i]
    fat_same = (f.iloc[0] == r["Sample Name"], f.iloc[16] == r["source"], f.iloc[17] == r["file"])
    fp = name_parse(r["file"]) if r["file"] else None
    file_ok = fp is not None and (fp["gsm"], fp["day"]) == (sn["gsm"], sn["day"])
    ir = img_by_lsds.get(r["file"])
    img_gsm = ir["GSM"] if ir is not None else ""
    img_orig = ir["File_Name"] if ir is not None else ""
    img_final = ir["In Final Assay Table"] if ir is not None else ""
    rows.append(dict(row=i + 1, sample_name=r["Sample Name"], geo_title=geo[sn["gsm"]]["title"], geo_agrees=geo_ok,
                     source=r["source"], file=r["file"], file_on_service=r["file"] in svc,
                     file_matches_sample=file_ok, wb_final_assay_same_name=fat_same[0],
                     wb_final_assay_same_source=fat_same[1], wb_final_assay_same_file=fat_same[2],
                     wb_images_gsm=img_gsm, wb_images_orig_name=img_orig, wb_images_in_final=img_final))
out = pd.DataFrame(rows)
out.to_csv(f"{Q}/b010_rows.csv", index=False)
print("rows", len(out))
for c in ["geo_agrees", "file_on_service", "file_matches_sample", "wb_final_assay_same_name",
          "wb_final_assay_same_source", "wb_final_assay_same_file"]:
    print(c, out[c].value_counts().to_dict())
bad = out[~(out.geo_agrees & out.file_on_service & out.file_matches_sample & out.wb_final_assay_same_name
            & out.wb_final_assay_same_source & out.wb_final_assay_same_file)]
print(bad.T.to_string())

# Images tab: which images for GSM2493794 Day13, GSM2493773 Day13, GSM2493761 Day13, GSM2493765 Day00
for key in ["GSM2493794_Day13", "GSM2493773_Day13", "GSM2493761_Day13", "GSM2493765_Day00"]:
    sub = img[img["Name_working_sheet"].str.contains(key) | img["LSDS_name"].str.contains(key)
              | img["Final File Name"].str.contains(key)]
    print("== Images tab rows for", key, len(sub))
    print(sub[["File_Name", "Name_working_sheet", "LSDS_name", "GSM", "Plate-Label", "image", "Day",
               "Final File Name", "In Final Assay Table"]].to_string())
# Images tab: GSM column vs GSM inside the LSDS name, for all 205 rows
mm = []
for _, r in img.iterrows():
    p = name_parse(r["LSDS_name"]) if r["LSDS_name"] else None
    q = name_parse(r["Final File Name"]) if r["Final File Name"] else None
    if p and r["GSM"] and p["gsm"] != r["GSM"]:
        mm.append(("GSM col vs LSDS_name", r["LSDS_name"], r["GSM"]))
    if p and q and (p["gsm"], p["day"]) != (q["gsm"], q["day"]):
        mm.append(("LSDS_name vs Final File Name", r["LSDS_name"], r["Final File Name"]))
    if p and not r["LSDS_name"].startswith("LSDS-33_morphometric-photography_Atha"):
        mm.append(("LSDS_name missing underscore", r["LSDS_name"], ""))
print("Images-tab internal mismatches", len(mm))
for m in mm:
    print(m)
print("Images rows with In Final Assay values:", img["In Final Assay Table"].value_counts().to_dict())
