# FINDING N04 (seriousness 1), study OSD-289 (MHU-1 and MHU-2 thymus; DDBJ project PRJDB8770, BioSamples SAMD00185xxx). The report leaves
# open which side is wrong.
# What the report says: two parts. First, the tag 'MHU2_F10' is the Source Name of two MHU-2 flight rows with different gravity groups.
# Second, the three MHU-2 flight samples that the depositors' sequence records call microgravity (titles MHU2_thymus_mg1 to mg3) are
# labelled '1G by centrifugation' in NASA's table, and the three that the deposit calls artificial gravity (ag1 to ag3) are labelled 'uG'.
# The duplicated tag is certain; the exchange of the six labels is supported in direction by the deposit titles and by expression, but is
# not uniquely proven. The depositors' animal-to-tube sheet would decide both questions.
# This script prints NASA's label and the deposit title of each MHU-2 flight row and the rows carrying the tag MHU2_F10; it does not say
# which record is right.
# Run with Python 3 (standard library only); needs internet access to the services named here. First written 19 December 2026; revised 20
# December 2026.

# Helpers copied into each script (only the ones that script uses; standard library only).
import csv, gzip, io, json, re, sys, time, zipfile


import urllib.error, urllib.parse, urllib.request


UA = "research-client/1.0"


DELAY = 0.4            # seconds between requests (polite: fewer than 3 per second)


OSDR = "https://osdr.nasa.gov"


_last = [0.0]


_bytes = [0]


T0 = time.time()


def fetch(url, binary=False, retries=3, timeout=180, maxbytes=None):
    """GET a URL with a polite delay; clear error message if it fails."""
    err = None
    for attempt in range(retries):
        wait = DELAY - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read() if maxbytes is None else r.read(maxbytes)
            _bytes[0] += len(data)
            return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            err = "HTTP %s" % e.code
            if e.code in (400, 404):
                break
        except Exception as e:  # network trouble
            err = repr(e)
        time.sleep(2 * (attempt + 1))
    raise SystemExit("REQUEST FAILED: %s\n  reason: %s\n  (the live service may be down or the address may have "
                     "moved; try again later)" % (url, err))


def osdr_files(n):
    """File list of study OSD-n from the live OSDR service."""
    d = json.loads(fetch("%s/osdr/data/osd/files/%d" % (OSDR, n)))
    return d["studies"]["OSD-%d" % n]["study_files"]


def osdr_url(n, name):
    return "%s/geode-py/ws/studies/OSD-%d/download?source=datamanager&file=%s" % (OSDR, n, urllib.parse.quote(name))


def osdr_find(n, pattern, files=None):
    """Names of files of study n matching a regular expression."""
    files = files if files is not None else osdr_files(n)
    return sorted(f["file_name"] for f in files if re.search(pattern, f["file_name"]))


def osdr_bytes(n, name):
    return fetch(osdr_url(n, name), binary=True)


def isa(n):
    """Dict file name -> text of the ISA archive of study OSD-n (sample table s_*, assay tables a_*)."""
    zs = osdr_find(n, r"ISA\.zip$")
    zname = ([z for z in zs if z.startswith("OSD-%d_metadata" % n)] or zs)[0]
    z = zipfile.ZipFile(io.BytesIO(osdr_bytes(n, zname)))
    return {i.filename.split("/")[-1]: z.read(i).decode("utf-8", "replace") for i in z.infolist()}


class Table:
    """A tab- or comma-separated table. Columns are found by name; duplicated names are kept in order."""

    def __init__(self, text, delim="\t"):
        rows = list(csv.reader(io.StringIO(text.lstrip("\ufeff")), delimiter=delim))
        rows = [r for r in rows if r]
        self.header = rows[0]
        self.rows = rows[1:]

    def idx(self, name, k=0):
        hits = [i for i, h in enumerate(self.header) if h == name]
        if not hits:
            hits = [i for i, h in enumerate(self.header) if name.lower() in h.lower()]
        if not hits:
            raise KeyError("column %r not found in %s" % (name, self.header[:12]))
        return hits[k]

    def col(self, name, k=0):
        i = self.idx(name, k)
        return [r[i] if i < len(r) else "" for r in self.rows]

    def dicts(self):
        return [{h: (r[i] if i < len(r) else "") for i, h in reversed(list(enumerate(self.header)))} for r in self.rows]


def isa_tables(n, which):
    """Return {name: Table} for ISA tables whose file name starts with s_ (sample) or a_ (assay)."""
    d = isa(n)
    return {k: Table(v) for k, v in d.items() if k.startswith(which)}


def isa_sample(n):
    t = isa_tables(n, "s_")
    for k, v in t.items():
        if k.lower().startswith("s_osd-%d." % n):
            return v
    return list(t.values())[0]


def biosample(acc):
    """EBI BioSamples record (mirrors NCBI SAMN records): dict of characteristic -> first value, plus name."""
    d = json.loads(fetch("https://www.ebi.ac.uk/biosamples/samples/%s" % acc))
    ch = {k.lower(): v[0]["text"] for k, v in d.get("characteristics", {}).items() if v}
    ch["_name"] = d.get("name", "")
    return ch


class Finding:
    """Prints a plain-words report and a final decided line.

    check(label, got, expected) prints a value next to the number the report states for it and records
    whether they agree; the final line is FINDING NOT REPRODUCED if any recorded check differs."""

    def __init__(self, fid, study, title):
        self.fid, self.study, self.title = fid, study, title
        self.checks = []
        print("=" * 100)
        print("%s  %s  --  %s" % (fid, study, title))
        print("script run:", time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
        print("=" * 100)

    def say(self, *a):
        print(*a)

    def head(self, s):
        print("\n--- " + s)

    def check(self, label, got, expected):
        ok = got == expected
        self.checks.append((label, got, expected, ok))
        print("  %s: %s   [the report states: %s]  %s" % (label, got, expected, "agrees" if ok else "DIFFERS FROM THE REPORT"))
        return ok

    def rows(self, header, rows, limit=60):
        w = [max(len(str(x)) for x in col) for col in zip(header, *rows)] if rows else [len(h) for h in header]
        fmt = "  ".join("%%-%ds" % min(x, 46) for x in w)
        print("  " + fmt % tuple(header))
        for r in rows[:limit]:
            print("  " + fmt % tuple(str(x)[:46] for x in r))
        if len(rows) > limit:
            print("  ... (%d more rows)" % (len(rows) - limit))

    def verdict(self, reproduced, reason):
        print("\nTest applied: %s" % reason)
        bad = [c for c in self.checks if not c[3]]
        if self.checks:
            print("Counts compared with the report: %d of %d agree." % (len(self.checks) - len(bad), len(self.checks)))
            for label, got, expected, _ in bad:
                print("  DIFFERS: %s: live record %s, report states %s" % (label, got, expected))
        reproduced = bool(reproduced) and not bad
        print("(downloaded %.2f MB in %.0f s from live services)" % (_bytes[0] / 1e6, time.time() - T0))
        print("Meaning of the last line: FINDING REPRODUCED = the discrepancy described above is still present in the live record "
              "(it does not say which side is wrong); FINDING NOT REPRODUCED = it is not, or a count differs from the report.")
        print("FINDING REPRODUCED" if reproduced else "FINDING NOT REPRODUCED (record may have been corrected)")
        sys.exit(0 if reproduced else 1)


# ---- the finding ----
F = Finding("N04", "OSD-289", "tag MHU2_F10 is on two rows; six MHU-2 flight gravity labels contradict the deposit titles")
s = isa_sample(289)
src = s.col("Source Name"); acc = s.col("Comment[Original Submitted Sample Name]"); ag = s.col("Factor Value[Altered Gravity]")
mission = s.col("Factor Value[Space Mission]"); sf = s.col("Factor Value[Spaceflight]")
F.head("MHU-2 flight rows: NASA's label against the depositors' BioSample title")
rows = []; bad = 0
for a, c, g, m, f in zip(src, acc, ag, mission, sf):
    if m != "MHU-2" or f != "Space Flight": continue
    b = biosample(c.strip())
    title = b.get("title", b["_name"])
    arch = "uG" if re.search(r"(^|[^a-z])mg([^a-z]|$)", title.lower()) else "1G by centrifugation" if re.search(r"(^|[^a-z])ag([^a-z]|$)", title.lower()) else "?"
    w = arch != g; bad += w
    rows.append([a, c, g, title[:30], arch, "DISAGREES" if w else "ok"])
F.rows(["NASA source name", "sample id", "NASA Altered Gravity", "BioSample title", "title implies", ""], rows)
f10 = [(c, g) for a, c, g in zip(src, acc, ag) if a == "MHU2_F10"]
F.say("\nRows carrying the tag MHU2_F10: %d, with gravity groups %s" % (len(f10), sorted(set(g for _, g in f10))))
F.say("Count: %d of %d MHU-2 flight rows disagree with the depositors' titles." % (bad, len(rows)))
F.verdict(bad == 6 and len(rows) == 6 and len(f10) == 2, "all 6 MHU-2 flight rows have the opposite gravity group to the BioSample title, and MHU2_F10 appears twice")
