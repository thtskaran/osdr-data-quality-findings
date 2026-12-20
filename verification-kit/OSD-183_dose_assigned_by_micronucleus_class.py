# FINDING LA46 (seriousness 2), study OSD-183 (human cells, alpha-particle direct and bystander irradiation, 50 samples).
# What the report says: in NASA's sample table the absorbed radiation dose follows the micronucleus class, which is a result, not a
# treatment: 'greater than 20' groups carry 0 gray and 'less than 3' groups carry 1 gray, among the directly irradiated cells and among the
# bystander cells. 20 of 50 rows contradict their treatment whichever dose is taken for the bystander cells: the 10 directly irradiated
# 'greater than 20' rows (0 gray, 1 gray required) under both readings, plus 10 bystander rows: the 'less than 3' rows if bystander cells
# absorbed 0 gray, or the 'greater than 20' rows if the dish dose of 1 gray applies.
# This script prints the five groups of NASA's table and counts the rows under both readings of the bystander dose.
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
F = Finding("LA46", "OSD-183", "absorbed dose follows the micronucleus class: 20 of 50 rows contradict their treatment")
s = isa_sample(183)
ir = s.col("Factor Value[Ionizing Radiation]"); dist = s.col("Factor Value[Radiation Distance]")
mn = s.col("Factor Value[Micronucleus Index]"); dose = s.col("Parameter Value[absorbed radiation dose]")
tally = {}
wrong = {0: [], 1: []}      # reading 0: bystander cells absorbed 0 gray; reading 1: bystander dish carries 1 gray
for i, (a, b, c, d) in enumerate(zip(ir, dist, mn, dose)):
    kind = "direct" if "direct" in b.lower() else "bystander" if "bystander" in b.lower() else b.strip()
    key = (a.strip(), kind, c.strip() or "-", d.strip())
    tally[key] = tally.get(key, 0) + 1
    if "alpha" in a.lower():
        for reading, bystander_dose in ((0, "0"), (1, "1")):
            exp = "1" if kind == "direct" else bystander_dose
            if d.strip() != exp: wrong[reading].append((kind, c.strip()))
F.head("NASA's table: the five groups of 10 rows")
F.rows(["radiation", "dish", "micronucleus class", "NASA dose (Gy)", "rows"], [list(k) + [v] for k, v in sorted(tally.items())])
def split(lst):
    out = {}
    for k in lst: out[k] = out.get(k, 0) + 1
    return out
for reading, text in ((0, "direct = 1 gray, bystander = 0 gray"), (1, "direct = 1 gray, bystander = 1 gray")):
    F.say("\nReading with the rule %s: %d of %d rows carry a dose that contradicts the treatment; by group: %s" % (text, len(wrong[reading]), len(ir), split(wrong[reading])))
F.head("Counts compared with the report (under each reading, 20 of 50 rows)")
F.check("rows in the table", len(ir), 50)
F.check("bystander 0 gray: wrong rows", len(wrong[0]), 20)
F.check("bystander 0 gray: direct 'greater than 20' rows wrong", split(wrong[0]).get(("direct", "greater than 20"), 0), 10)
F.check("bystander 0 gray: bystander 'less than 3' rows wrong", split(wrong[0]).get(("bystander", "less than 3"), 0), 10)
F.check("bystander 1 gray: wrong rows", len(wrong[1]), 20)
F.check("bystander 1 gray: direct 'greater than 20' rows wrong", split(wrong[1]).get(("direct", "greater than 20"), 0), 10)
F.check("bystander 1 gray: bystander 'greater than 20' rows wrong", split(wrong[1]).get(("bystander", "greater than 20"), 0), 10)
F.verdict(len(ir) == 50 and len(wrong[0]) == 20 and len(wrong[1]) == 20, "20 of 50 rows carry a dose that contradicts their treatment with the rule direct 1 gray and bystander 0 gray, and 20 of 50 with the rule direct 1 gray and bystander 1 gray; the 10 direct 'greater than 20' rows are wrong under both")
