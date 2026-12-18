"""Compare local copy (downloaded 17 Dec 2026) with the live OSDR file list: size and date_updated for the count and DE tables of each study; also the metadata JSON tissue label."""
import json, glob, os, time, datetime, urllib.request
UA={"User-Agent":"research-client research@example.org"}
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=90))
print("checked (UTC):",datetime.datetime.now(datetime.UTC).isoformat())
for n in (248,379,245,236,274,580,759,244,515,576):
    d=get(f"https://osdr.nasa.gov/osdr/data/osd/files/{n}")["studies"][f"OSD-{n}"]["study_files"]; time.sleep(1)
    for x in d:
        fn=x["file_name"]
        if (("Unnormalized_Counts" in fn and "RSEM" in fn) or "differential_expression" in fn or "SampleTable" in fn) and "rRNArm" not in fn and "ERCC" not in fn:
            loc=glob.glob(f"<project>/data/OSD-{n}/{fn}")
            ls=os.path.getsize(loc[0]) if loc else None
            print(f"OSD-{n} {fn} live_size={x['file_size']} local_size={ls} same={x['file_size']==ls} date_updated={datetime.datetime.fromtimestamp(x['date_updated'],datetime.UTC).strftime('%Y-%m-%d')}")
