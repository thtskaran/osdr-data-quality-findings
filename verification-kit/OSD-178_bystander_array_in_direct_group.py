# FINDING LB05 (seriousness 1), study OSD-178 (human IMR90 cells, alpha-particle bystander time course; GEO series GSE21059, ArrayExpress
# E-GEOD-21059).
# What the report says: in NASA's sample table array GSM526647 (4 h) is recorded as 'directly irradiated (outer dish)'; the depositors' GEO
# record and the ArrayExpress record of the same array say bystander (title 'IMR90 4 h bystander rep2'). 1 of 72 rows: NASA's 4-hour groups
# hold 5 directly irradiated and 3 bystander arrays instead of 4 and 4. In NASA's row two further fields also carry the directly irradiated
# values ('Parameter Value[ionizing radiation categorized by source]' and 'Comment [Sample_description]').
# The requested change is 'bystander (inner dish)' in Factor Value[Radiation Distance], and the matching values in the other two fields.
# NASA's sample table against GEO.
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
F = Finding("LB05", "OSD-178", "bystander array GSM526647 is recorded as directly irradiated, giving groups of 5 and 3")
s = isa_sample(178)
dist = [h for h in s.header if h.startswith("Factor Value[Radiation Distance")][0]
tim = [h for h in s.header if h.startswith("Factor Value[Time of Sample")][0]
geo = geo_series("GSE21059")
def cls(txt):
    t = txt.lower()
    return "bystander" if "bystander" in t else ("direct" if ("direct" in t or "alpha" in t) else "control")
rows = []; bad = []
for sm, d, tm in zip(s.col("Sample Name"), s.col(dist), s.col(tim)):
    g = geo.get(sm.strip())
    if not g: continue
    n, a = cls(d), cls(g["title"] + " " + g["source"])
    rows.append((sm, n, a))
    if n != a: bad.append([sm, d, tm + " h", g["title"], a])
F.say("Rows compared (NASA sample table against GEO record): %d" % len(rows))
F.head("Rows where NASA's group disagrees with GEO's title/source")
F.rows(["sample", "NASA distance", "time", "GEO title", "GEO says"], bad)
F.say("\nCount: %d of %d rows disagree." % (len(bad), len(rows)))
t4 = [(d, sm) for sm, d, tm in zip(s.col("Sample Name"), s.col(dist), s.col(tim)) if tm.strip() in ("4", "4.0")]
F.say("NASA's 4 h arrays per group: direct %d, bystander %d (GEO: 4 and 4)." % (sum("direct" in d for d, _ in t4), sum("bystander" in d for d, _ in t4)))
src_col = [h for h in s.header if "ionizing radiation categorized by source" in h][0]
desc_col = [h for h in s.header if h.replace(" ", "") == "Comment[Sample_description]"][0]
F.head("The 4 h bystander rows of NASA's table: the three fields that carry the group")
F.rows(["sample", "Radiation Distance", "radiation source", "sample description"],
       [[sm, d, a, b] for sm, d, tm, a, b in zip(s.col("Sample Name"), s.col(dist), s.col(tim), s.col(src_col), s.col(desc_col)) if tm.strip() in ("4", "4.0") and ("bystander" in d or sm.strip() == "GSM526647")], 12)
F.check("rows compared (NASA against GEO)", len(rows), 72)
F.check("rows where NASA's group disagrees with GEO", len(bad), 1)
F.check("NASA's 4 h arrays recorded directly irradiated", sum("direct" in d for d, _ in t4), 5)
F.check("NASA's 4 h arrays recorded bystander", sum("bystander" in d for d, _ in t4), 3)
F.verdict(len(bad) == 1 and bad[0][0].startswith("GSM526647") and len(rows) == 72, "exactly one of 72 rows (GSM526647) differs, NASA 'direct', GEO 'bystander'")
