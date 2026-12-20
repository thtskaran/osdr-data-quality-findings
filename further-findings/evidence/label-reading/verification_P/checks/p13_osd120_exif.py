"""OSD-120: read the camera date (EXIF DateTimeOriginal / DateTime, ASCII 'YYYY:MM:DD HH:MM:SS') and camera model
from the first 64 KB of NASA's image files, fetched with an HTTP range request. Bytes are only searched for
date-shaped ASCII strings and a few camera names; nothing is decoded or executed.
python3 p13_osd120_exif.py <dir with *.head files>"""
import sys, os, re

d = sys.argv[1]
for f in sorted(os.listdir(d)):
    if not f.endswith(".head"):
        continue
    b = open(os.path.join(d, f), "rb").read()
    dates = sorted(set(m.decode() for m in re.findall(rb"20\d\d:\d\d:\d\d \d\d:\d\d:\d\d", b)))
    cams = sorted(set(m.decode() for m in re.findall(rb"(NIKON D3S|DMC-ZS3|Panasonic|NIKON CORPORATION)", b)))
    print(f"{f.replace('.head','')}: bytes {len(b)}; date strings {dates}; camera strings {cams}")
