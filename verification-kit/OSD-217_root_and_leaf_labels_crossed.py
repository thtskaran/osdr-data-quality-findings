# FINDING TP09 (finding A1 of the first report; already reported to NASA on 18 December 2026), study OSD-217 (Arabidopsis, root and leaf
# RNA-seq).
# In NASA's normalised count table the three columns named 'root_FLT' behave as leaves (photosynthesis genes high, root-hair genes low) and
# the three named 'leaf_GC' behave as roots: six labels are crossed (the depositors' GEO titles of GSM2516797 to GSM2516802 are crossed and
# NASA copied them). The correction is to exchange the labels of those six libraries.
# Test fixed before running: leaf markers RBCS1A AT1G67090, LHCB1.3 AT1G29920; root-hair markers PRP3 AT3G62680, EXPA7 AT1G12560, COBL9
# AT5G49270, LRX1 AT1G12040; score = mean log2(leaf markers + 1) minus mean log2(root markers + 1); threshold = midpoint of the unquestioned
# groups (root_GC, leaf_FLT). Reads one 4.8 MB NASA table.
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
import math
F = Finding("TP09", "OSD-217", "root and leaf labels of six libraries are crossed (first report, finding A1)")
LEAF = ["AT1G67090", "AT1G29920"]; ROOT = ["AT3G62680", "AT1G12560", "AT5G49270", "AT1G12040"]
name = osdr_find(217, r"rna_seq_Normalized_Counts\.csv$")[0]
cols, tot, kept = stream_counts(217, name, set(LEAF + ROOT))
sc = {c: sum(math.log2(kept[g][c] + 1) for g in LEAF) / len(LEAF) - sum(math.log2(kept[g][c] + 1) for g in ROOT) / len(ROOT) for c in cols}
grp = lambda key: [c for c in cols if key in c]
ctl_root, ctl_leaf = grp("root_GC"), grp("leaf_FLT")
thr = (sum(sc[c] for c in ctl_root) / 3 + sum(sc[c] for c in ctl_leaf) / 3) / 2
F.say("Markers found: %d of %d. Threshold (midpoint of root_GC and leaf_FLT means): %.2f" % (len(kept), len(LEAF + ROOT), thr))
rows = []
for c in cols:
    cls = "leaf-like" if sc[c] > thr else "root-like"
    named = "root" if "root" in c else "leaf"
    rows.append([c.replace("Atha_Ws_", ""), "%.2f" % sc[c], cls, "" if cls.startswith(named) else "LABEL CROSSED"])
F.rows(["NASA column", "leaf-minus-root score", "behaves as", ""], rows)
crossed = [r[0] for r in rows if r[3]]
F.say("\nColumns whose behaviour contradicts their label:", crossed)
F.verdict(sorted(crossed) == sorted(["root_FLT_Rep1", "root_FLT_Rep2", "root_FLT_Rep3", "leaf_GC_Rep1", "leaf_GC_Rep2", "leaf_GC_Rep3"]), "exactly the 3 root_FLT and 3 leaf_GC columns contradict their labels")
