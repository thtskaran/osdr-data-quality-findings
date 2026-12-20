# FINDING LA04 (seriousness 1), study OSD-128 (human cells, ionizing radiation and modelled microgravity; GEO series GSE20120).
# What the report says: in NASA's sample table, sample GSM502123 (Source Name 24h-1g-A) has 'Factor Value[Time]' 4 and GSM502332 (4h-mmg-A)
# has 24, so the two Time values are exchanged. 48 rows have a Time value; 47 of them have a Source Name that carries an 'Nh-' time token
# (the 48th, '4g-mmg-G', has a misspelled Source Name and a description that says 4 h). Of the 47, exactly these two disagree with their
# Source Name.
# The requested change is to exchange the two Time values. NASA's sample table against GEO's sample titles.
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
F = Finding("LA04", "OSD-128", "the Time values of two samples, GSM502123 and GSM502332, are exchanged")
s = isa_sample(128)
src = s.col("Source Name"); smp = s.col("Sample Name"); tm = s.col("Factor Value[Time]")
geo = geo_series("GSE20120")
rows = []; checked = 0; timed = 0; notoken = []
for a, g, t in zip(src, smp, tm):
    if not t.strip(): continue
    timed += 1
    m = re.match(r"(\d+)h-", a.strip())
    if not m:
        notoken.append("%s (Time %s)" % (a.strip(), t.strip()))
        continue
    checked += 1
    tv = re.search(r"\d+", t).group(0)
    if tv != m.group(1):
        gg = geo.get(g.strip(), {})
        rows.append([g, a, t, gg.get("title", "?")])
F.say("Rows with a Time value: %d. Of these, rows whose NASA Source Name carries a time token ('Nh-'): %d. Timed row(s) without the token: %s" % (timed, checked, notoken))
F.check("rows with a Time value", timed, 48)
F.check("timed rows whose Source Name carries a time token", checked, 47)
F.check("timed row(s) whose Source Name has no time token", notoken, ["4g-mmg-G (Time 4)"])
desc = s.col("Comment[Sample Description]")
dtime = []
for t_, d_ in zip(tm, desc):
    if not t_.strip(): continue
    m_ = re.search(r"for (\d+) ?h", d_)
    dtime.append((re.search(r"\d+", t_).group(0), m_.group(1) if m_ else None))
F.check("timed rows whose Time agrees with the time in their sample description", sum(a == b for a, b in dtime), 46)
F.check("timed rows whose Time differs from the time in their sample description", sum(a != b for a, b in dtime), 2)
F.head("Rows where NASA's Time factor differs from the time in NASA's own Source Name")
F.rows(["sample", "NASA source name", "NASA Time", "GEO title"], rows)
F.check("rows that disagree with their Source Name", len(rows), 2)
F.verdict(len(rows) == 2 and {r[0].strip() for r in rows} == {"GSM502123", "GSM502332"} and all(r[1].strip() == r[3].strip() for r in rows), "exactly GSM502123 and GSM502332 of the 47 rows whose Source Name carries a time disagree with it (their GEO titles equal the Source Names)")
