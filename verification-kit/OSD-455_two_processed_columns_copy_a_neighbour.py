# FINDING A04 (seriousness 1), study OSD-455 (mouse blood, Agilent arrays; GEO series GSE124612, 248 samples).
# What the report says: NASA lists the same array file for two pairs of samples (GSM3537692 and GSM3537693; GSM3537707 and GSM3537708) in
# its run sheet and assay table (2 of 248 samples: GSM3537693 and GSM3537708), and in NASA's normalized expression table the column of the
# second sample of each pair is identical to the column of the first in every row (confirmed on 44,397 of 44,397 rows when the table was
# read to the end). GEO gives each of the four samples its own file. GSM3537708 belongs to a different time group (3 day) than the sample
# whose profile it carries (2 day).
# The requested change is to attach their own raw files (on NASA's file list and unused). This script reads the run sheet and streams the
# 204 MB table once, keeping four columns; it stops reading after 150 s and then says how many rows it read.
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


def runsheet(n):
    name = osdr_find(n, r"runsheet\.csv$")
    if not name:
        raise SystemExit("no run sheet listed for OSD-%d" % n)
    return Table(osdr_text(n, name[0]), ","), name[0]


def streamed_csv_columns(n, name, wanted_cols, key_col=0, wanted_rows=None, budget=None):
    """Stream one NASA processed table and keep only the named columns (and optionally only some rows).
    Returns (header, list of kept rows (all rows if wanted_rows is None), bytes downloaded; -1 if stopped early by the time budget)."""
    url = osdr_url(n, name)
    wait = DELAY - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    nbytes = 0
    kept = []      # one dict per row read (probe names repeat in this table, so rows are not keyed)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = io.TextIOWrapper(r, encoding="utf-8", errors="replace", newline="")
            rdr = csv.reader(raw)
            header = next(rdr)
            want = [i for i, h in enumerate(header) if h in wanted_cols or i == key_col]
            t_start = time.time()
            for row in rdr:
                if wanted_rows is None or row[key_col] in wanted_rows:
                    kept.append({header[i]: row[i] for i in want if i < len(row)})
                if budget and len(kept) % 500 == 0 and time.time() - t_start > budget:
                    nbytes = -1   # stopped early: time budget used up
                    break
            else:
                nbytes = r.length or 0
    except Exception as e:
        raise SystemExit("REQUEST FAILED: %s\n  reason: %r" % (url, e))
    return header, kept, nbytes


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


def osdr_size(n, name, files=None):
    files = files if files is not None else osdr_files(n)
    for f in files:
        if f["file_name"] == name:
            return f["file_size"]
    return None


# ---- the finding ----
F = Finding("A04", "OSD-455", "two samples carry a neighbour's array file; their processed columns are exact copies")
rs, name = runsheet(455)
fil = rs.col("Array Data File Name"); sm = rs.col("Sample Name")
dup = {f for f in fil if fil.count(f) > 1}
F.say("Run sheet rows: %d; file names used twice: %d" % (len(sm), len(dup)))
rows = [[s, f[:70]] for s, f in zip(sm, fil) if f in dup]
F.rows(["sample", "file named in run sheet"], rows)
wrong = [s for s, f in zip(sm, fil) if s not in f]
F.say("Rows whose sample accession is absent from their own file name:", wrong)
tname = osdr_find(455, r"normalized_expression_GLmicroarray\.csv$")[0]
F.say("\nStreaming", tname, "(%.0f MB), keeping 4 columns; time budget 150 s..." % (osdr_size(455, tname) / 1e6))
cols = {"GSM3537692", "GSM3537693", "GSM3537707", "GSM3537708"}
header, kept, nb = streamed_csv_columns(455, tname, cols, 0, None, 150)
def pick(g): return [h for h in header if g in h][0]
n_rows = len(kept)
def same(a, b):
    a, b = pick(a), pick(b)
    return sum(1 for r in kept if r.get(a) == r.get(b)), n_rows
s1 = same("GSM3537693", "GSM3537692"); s2 = same("GSM3537708", "GSM3537707")
complete = nb != -1
F.say("Processed table: %d rows read in the time allowed (150 s) -- %s." % (n_rows, "the table was read to its end" if complete else "the table was read only in part; the time budget was used up"))
if complete: F.check("rows of the processed table, read to the end", n_rows, 44397)
F.say("Rows where column GSM3537693 equals GSM3537692: %d of %d" % s1)
F.say("Rows where column GSM3537708 equals GSM3537707: %d of %d" % s2)
meta = sorted(wrong) == ["GSM3537693", "GSM3537708"] and len(dup) == 2
proc = s1[0] == s1[1] and s2[0] == s2[1] and n_rows > 1000
F.check("file names used twice among the 248 run-sheet rows", len(dup), 2)
F.check("run-sheet rows", len(sm), 248)
F.verdict(meta and proc, "the run sheet names the neighbour's file for exactly GSM3537693 and GSM3537708 (two file names used twice), and in the rows of the processed table that were read both columns equal their neighbour's in every row")
