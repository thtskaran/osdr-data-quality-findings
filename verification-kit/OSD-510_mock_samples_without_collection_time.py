# FINDING TP03 (seriousness 1), study OSD-510 (gamma-irradiation time course, Arabidopsis).
# What the report says: each of the 24 mock-treated samples was collected at a stated time after the mock treatment, 20 minutes to 24 hours,
# two samples per time and genotype, as GEO and NASA's own Source Names record. NASA's sample table s_OSD-510.txt leaves the time factor of
# these 24 rows empty (with 'Not Applicable' in its Unit column), its run sheet gives them 'Not Applicable', and its group table therefore
# puts all 12 mocks of each genotype into one group. Every irradiated time point is then compared with mocks collected at all six times, not
# with the mocks collected at the same time.
# The requested change is to give each mock its time (20, 90, 180, 360, 720, 1440 minutes; four mocks per time). This script reads the
# sample table, the run sheet, the group table and GEO; the recomputed contrasts are not scripted here.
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


def osdr_text(n, name):
    return fetch(osdr_url(n, name))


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


def runsheet(n):
    name = osdr_find(n, r"runsheet\.csv$")
    if not name:
        raise SystemExit("no run sheet listed for OSD-%d" % n)
    return Table(osdr_text(n, name[0]), ","), name[0]


def csv_table(n, pattern, delim=","):
    name = osdr_find(n, pattern)
    if not name:
        raise SystemExit("no file matching %r listed for OSD-%d" % (pattern, n))
    return Table(osdr_text(n, name[0]), delim), name[0]


def geo_parse(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"\^SAMPLE = (GSM\d+)", line)
        if m:
            cur = out.setdefault(m.group(1), {"chars": {}, "raw": {}})
            continue
        if cur is None or not line.startswith("!"):
            continue
        k, _, v = line[1:].partition(" = ")
        cur["raw"].setdefault(k, []).append(v)
        if k.startswith("Sample_characteristics"):
            a, _, b = v.partition(": ")
            cur["chars"].setdefault(a.strip().lower(), []).append(b.strip())
    for g, r in out.items():
        raw = r["raw"]
        r["title"] = (raw.get("Sample_title") or [""])[0]
        r["source"] = " | ".join(raw.get("Sample_source_name_ch1", []) + raw.get("Sample_source_name_ch2", []))
        r["desc"] = " | ".join(raw.get("Sample_description", []))
        r["treat"] = " | ".join(raw.get("Sample_treatment_protocol_ch1", []))
        r["series"] = raw.get("Sample_series_id", [""])
    return out


def geo_series(gse):
    """All sample records of a GEO series in one request (GEO text view)."""
    return geo_parse(fetch("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=%s&targ=gsm&form=text&view=brief" % gse))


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
F = Finding("TP03", "OSD-510", "all 24 mock samples lack their collection time, so contrasts pool mocks from six time points")
s, rsname = runsheet(510)
F.say("NASA file used (the run sheet; in NASA's sample table s_OSD-510.txt the time of these rows is empty with 'Not Applicable' in the Unit column, which this script does not read):", rsname)
nm = s.col("Source Name"); sm = s.col("Sample Name"); tm = s.col("Factor Value[Time of Sample Collection After Treatment]")
mock = [(a, b, t) for a, b, t in zip(nm, sm, tm) if a.strip().endswith("-y")]
F.say("Rows: %d; mock rows (Source Name ends '-y'): %d; of these with time 'Not Applicable': %d" % (len(nm), len(mock), sum("applicable" in t.lower() for _, _, t in mock)))
def minutes(tok):
    m = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)min)?", tok)
    return int(m.group(1) or 0) * 60 + int(m.group(2) or 0) if m and tok else None
tok_min = {}
for a, b, t in mock:
    m = re.search(r"_((?:\d+h)?(?:\d+min)?)_-y", a)
    tok_min[b] = minutes(m.group(1)) if m else None
# find the GEO series from NASA's own files
gse = None
for t in isa(510).values():
    m = re.search(r"GSE\d{5,}", t)
    if m: gse = m.group(0); break
geo = geo_series(gse); F.say("GEO series (found in NASA's ISA files):", gse)
agree = 0; rows = []
for a, b, t in mock:
    gt = " ".join(geo[b.strip()]["chars"].get("time after ir", []))
    gm = minutes(gt.replace(" ", ""))
    agree += (gm is not None and gm == tok_min[b])
    rows.append([b, a[-24:], t, tok_min[b], gt])
F.rows(["mock sample", "source name (end)", "NASA time", "minutes in NASA's name", "GEO 'time after ir'"], rows, 8)
st, _ = csv_table(510, r"SampleTable_GLbulkRNAseq\.csv$")
grp = {}
for r in st.rows: grp.setdefault(r[1], []).append(r[0])
mockgrp = {k: len(v) for k, v in grp.items() if "mock" in k.lower() or "Not.Applicable" in k or "sham" in k.lower() or "control" in k.lower()}
F.say("\nNASA SampleTable groups that look like mock groups: %s" % mockgrp)
F.say("Mock rows whose name-time equals GEO's time: %d of %d" % (agree, len(mock)))
ss = isa_sample(510)
ti = ss.idx("Factor Value[Time of Sample Collection After Treatment]")
mock_names = {b.strip() for _, b, _ in mock}
empty_na = [r for r in ss.rows if r[1].strip() in mock_names and not r[ti].strip() and "applicable" in (r[ti + 1] if ti + 1 < len(r) else "").lower()]
F.say("Sample table s_OSD-510.txt: mock rows with an empty time value and 'Not Applicable' in the Unit column: %d" % len(empty_na))
F.check("mock rows in the run sheet", len(mock), 24)
F.check("mock rows with time 'Not Applicable' in the run sheet", sum("applicable" in t.lower() for _, _, t in mock), 24)
F.check("mock rows with an empty time in the sample table (Unit 'Not Applicable')", len(empty_na), 24)
F.check("mock rows whose time in the name equals GEO's", agree, 24)
F.verdict(len(mock) == 24 and sum("applicable" in t.lower() for _, _, t in mock) == 24 and agree == 24, "24 of 24 mocks have time 'Not Applicable' in NASA's factor but a time in their names that equals GEO's")
