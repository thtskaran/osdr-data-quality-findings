# FINDING T10 (a quality observation of the second report, not counted among its 100 findings), study OSD-245 (RR-6 mouse liver). The
# report's judgement: the sample as collected, not an error of NASA's curation. The script checks the share of counted reads in the marker
# genes for sample B8. What the report says: in NASA's table of unnormalised counts the baseline carcass liver sample
# Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8 has 0.86% of its counted reads in eight skeletal-muscle genes; the median of the 59 samples is 0.00005%
# and the next highest sample has 0.089%. NASA's comparisons against the group that contains B8 disagree with the group means of NASA's own
# normalised counts and agree again when B8 is left out. The share depends on the gene set (1.12% with a set of 14 muscle genes). The tissue
# of the extra reads is inferred from the gene names. The report asks for a quality note, not for a changed value. Test fixed before
# running: muscle set = Acta1, Ckm, Myh1, Myh2, Myh4, Tnnt3, Tnni2, Mylpf (8 genes). Reads one NASA count table once (size printed) and
# keeps only these 8 rows and the column totals.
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


def median(xs):
    xs = sorted(xs)
    m = len(xs) // 2
    return xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2


# ---- the finding ----
SET = {"Acta1": "ENSMUSG00000031972", "Ckm": "ENSMUSG00000030399", "Myh1": "ENSMUSG00000056328", "Myh2": "ENSMUSG00000033196",
       "Myh4": "ENSMUSG00000057003", "Tnnt3": "ENSMUSG00000061723", "Tnni2": "ENSMUSG00000031097", "Mylpf": "ENSMUSG00000030672"}
F = Finding("T10", "OSD-245", "baseline carcass liver sample B8 carries skeletal-muscle transcripts at 0.86% of counted reads")
name = osdr_find(245, r"RSEM_Unnormalized_Counts_GLbulkRNAseq\.csv$")[0]
F.say("NASA table:", name, "(%.1f MB), read once." % (osdr_size(245, name) / 1e6))
cols, tot, kept = stream_counts(245, name, set(SET.values()))
F.say("Samples (columns): %d; marker genes found: %d of %d" % (len(cols), len(kept), len(SET)))
share = {c: 100 * sum(kept[g][c] for g in kept) / tot[c] for c in cols}
med = median(share.values())
F.say("Median share of reads from the muscle set across samples: %.5f %%" % med)
top = sorted(share.items(), key=lambda kv: -kv[1])[:5]
F.head("Highest five samples")
F.rows(["sample column", "muscle share of counted reads %", "times the median"], [[k, "%.3f" % v, "%.0f" % (v / med if med else 0)] for k, v in top])
b8 = [c for c in cols if c.endswith("_B8") and "BSL_ISS-T" in c][0]
others_max = max(v for k, v in share.items() if k != b8)
F.say("\nB8 share %.3f %%; highest other sample %.3f %%." % (share[b8], others_max))
F.check("samples (columns)", len(cols), 59)
F.check("B8 share of counted reads in the 8 genes (%, 2 decimals)", round(share[b8], 2), 0.86)
F.check("highest other sample (%, 3 decimals)", round(others_max, 3), 0.089)
F.check("median share (%, 5 decimals)", round(med, 5), 0.00005)
F.verdict(share[b8] > 0.5 and share[b8] > 100 * med and others_max < share[b8] / 2, "B8 is above 0.5% of reads, above 100 times the median, and at least twice any other sample")
