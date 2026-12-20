# FINDING T12 (seriousness 2), study OSD-247 (RR-6 mouse colon). The report's judgement: the sample as collected, not an error of NASA's
# curation.
# What the report says: OSD-247 describes all 54 samples as descending colon and carries no flag. In NASA's RSEM count table 12 pancreatic
# digestive-enzyme genes make up 11.9% of the counted reads of sample F10, 6.3% of B8 and 2.8% of B9, against a median of 0.019% over the 54
# samples; three further samples (B7, B2, B10) carry 0.19% to 0.36%. F10, B8 and B9 are the short names of 'LAR' columns; the table also
# holds 'ISS-T' columns with the same short names, whose shares are below 0.04%. The shares depend on the gene list (the 12-gene list
# includes Cela1, which the other colon samples also express).
# Test fixed before running: pancreas set = Try4, Try5, Prss2, Ctrb1, Cela1, Cela2a, Cela3b, Cpa1, Cpa2, Pnlip, Reg1, Cpb1 (12 genes); a
# sample is flagged if its share is above 1% of counted reads. Reads one NASA count table once (size printed).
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
SET = {"Try4": "ENSMUSG00000054106", "Try5": "ENSMUSG00000036938", "Prss2": "ENSMUSG00000057163", "Ctrb1": "ENSMUSG00000031957",
       "Cela1": "ENSMUSG00000023031", "Cela2a": "ENSMUSG00000058579", "Cela3b": "ENSMUSG00000023433", "Cpa1": "ENSMUSG00000054446",
       "Cpa2": "ENSMUSG00000071553", "Pnlip": "ENSMUSG00000046008", "Reg1": "ENSMUSG00000059654", "Cpb1": "ENSMUSG00000011463"}
F = Finding("T12", "OSD-247", "three of 54 colon samples contain 2.8% to 11.9% pancreatic enzyme transcripts")
name = osdr_find(247, r"RSEM_Unnormalized_Counts_GLbulkRNAseq\.csv$")[0]
F.say("NASA table:", name, "(%.1f MB), read once." % (osdr_size(247, name) / 1e6))
cols, tot, kept = stream_counts(247, name, set(SET.values()))
share = {c: 100 * sum(kept[g][c] for g in kept) / tot[c] for c in cols}
med = median(share.values())
F.say("Samples: %d; marker genes found: %d of %d; median share %.4f %%" % (len(cols), len(kept), len(SET), med))
top = sorted(share.items(), key=lambda kv: -kv[1])[:6]
F.rows(["sample column", "pancreas share of counted reads %"], [[k, "%.2f" % v] for k, v in top])
flag = sorted(k.split("_")[-1] for k, v in share.items() if v > 1.0)
F.say("\nSamples above 1%%: %s" % flag)
lar = lambda short: [v for k, v in share.items() if "_LAR_" in k and k.endswith("_" + short)]
F.check("samples (columns)", len(cols), 54)
F.check("F10 (LAR column) share of counted reads (%, 1 decimal)", round(lar("F10")[0], 1), 11.9)
F.check("B8 (LAR column) share (%, 1 decimal)", round(lar("B8")[0], 1), 6.3)
F.check("B9 (LAR column) share (%, 1 decimal)", round(lar("B9")[0], 1), 2.8)
F.check("median share (%, 3 decimals)", round(med, 3), 0.019)
F.check("shares of the ISS-T columns with the short names F10, B8, B9: all below 0.04%", all(v < 0.04 for k, v in share.items() if "_ISS-T_" in k and k.split("_")[-1] in ("F10", "B8", "B9")), True)
F.verdict(flag == ["B8", "B9", "F10"], "exactly B8, B9 and F10 exceed 1% of counted reads (all others below)")
