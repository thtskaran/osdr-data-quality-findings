# FINDING T11 (seriousness 1), study OSD-426 (mouse C2C12 muscle cells, SpaceX-17, nanoceria). The report leaves open what material library
# EU190 is and how it came to carry this sample name. What the report says: NASA labels all 18 libraries 'Mus musculus', but for library
# EU190 NASA's quality table gives 0.89% of reads uniquely mapped and 98.69% 'too short' (the other 17 libraries have 37.14% to 65.03%
# uniquely mapped), and the report found human repeat sequences and none of the mouse B1 repeat that it searched for in its reads; a large
# 'too short' share does not by itself mean a non-mouse library. EU190 is nevertheless a column of NASA's count tables (column total 24,763
# against 3,429,955 to 14,587,446 for the others) and one of the three samples of the group 'Space Flight & 1G by centrifugation & with
# nanoceria'. The report asks first for a quality note on EU190. This script reads NASA's quality table and the column totals of NASA's RSEM
# count table (size printed). The read-level evidence (alignment, repeat search) is not repeated here.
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


def csv_table(n, pattern, delim=","):
    name = osdr_find(n, pattern)
    if not name:
        raise SystemExit("no file matching %r listed for OSD-%d" % (pattern, n))
    return Table(osdr_text(n, name[0]), delim), name[0]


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


def stream_counts(n, name, genes):
    """Stream one NASA count table once. Returns (sample columns, column totals, {gene id: {column: count}}, MB read).
    Only the rows named in `genes` are kept; column totals are summed over all rows."""
    url = osdr_url(n, name)
    wait = DELAY - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = urllib.request.urlopen(req, timeout=300)
        raw = io.TextIOWrapper(r, encoding="utf-8", errors="replace", newline="")
        rdr = csv.reader(raw)
        header = next(rdr)
        cols = header[1:]
        tot = [0.0] * len(cols)
        kept = {}
        for row in rdr:
            vals = row[1:]
            try:
                fv = [float(x) if x else 0.0 for x in vals]
            except ValueError:
                continue
            for i, v in enumerate(fv):
                tot[i] += v
            if row[0] in genes:
                kept[row[0]] = dict(zip(cols, fv))
        r.close()
    except Exception as e:
        raise SystemExit("REQUEST FAILED: %s\n  reason: %r" % (url, e))
    _bytes[0] += int(osdr_size(n, name) or 0)
    return cols, dict(zip(cols, tot)), kept


# ---- the finding ----
F = Finding("T11", "OSD-426", "OSD-426 library EU190: 0.89% uniquely mapped reads, in a processed group of three")
qc, qname = csv_table(426, r"qc_metrics_GLbulkRNAseq\.csv$")
F.say("NASA QC table:", qname, "| columns:", [h for h in qc.header if re.search("unique|short|sample|depth", h, re.I)])
ucol = [h for h in qc.header if "uniquely_mapped_percent" in h][0]
scol = [h for h in qc.header if "too_short" in h or "unmapped_too" in h or "short" in h][0]
names = qc.col("sample"); u = [float(x) for x in qc.col(ucol)]; sh = [float(x) for x in qc.col(scol)]
F.head("Uniquely mapped and 'too short' percent per library (NASA QC table), lowest three")
order = sorted(range(len(names)), key=lambda i: u[i])
F.rows(["library", "uniquely mapped %", "unmapped too short %"], [[names[i], u[i], sh[i]] for i in order[:3]])
others = [u[i] for i in range(len(names)) if "EU190" not in names[i]]
F.say("Range of uniquely mapped %% in the other %d libraries: %.1f to %.1f" % (len(others), min(others), max(others)))
cname = osdr_find(426, r"RSEM_Unnormalized_Counts_GLbulkRNAseq\.csv$")[0]
F.say("Reading column totals of", cname, "(%.1f MB)" % (osdr_size(426, cname) / 1e6))
cols, tot, _ = stream_counts(426, cname, set())
F.head("RSEM count column totals (million), lowest three")
srt = sorted(tot.items(), key=lambda kv: kv[1])
F.rows(["column", "total counts (millions)"], [[k, "%.3f" % (v / 1e6)] for k, v in srt[:3]])
eu = [k for k in tot if "EU190" in k][0]
ok = ("EU190" in names[order[0]] and u[order[0]] < 2 and min(others) > 30 and srt[0][0] == eu and srt[0][1] < 1e5 and srt[1][1] > 3e6)
i190 = [i for i in range(len(names)) if "EU190" in names[i]][0]
F.check("libraries in the quality table", len(names), 18)
F.check("EU190 uniquely mapped %", u[i190], 0.89)
F.check("EU190 unmapped too short %", sh[i190], 98.69)
F.check("lowest uniquely mapped % of the other libraries", min(others), 37.14)
F.check("highest uniquely mapped % of the other libraries", max(others), 65.03)
F.check("EU190 column total of the RSEM count table (rounded)", round(tot[eu]), 24763)
F.check("lowest column total of the other libraries (rounded)", round(min(v for k, v in tot.items() if k != eu)), 3429955)
F.check("highest column total (rounded)", round(max(tot.values())), 14587446)
F.verdict(ok, "EU190 is the lowest library in uniquely-mapped percent (<2% against >30% for all others) and in count total (<0.1 million against >3 million)")
