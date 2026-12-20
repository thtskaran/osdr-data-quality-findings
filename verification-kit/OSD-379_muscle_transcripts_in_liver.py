# FINDING V1 (seriousness 2), study OSD-379 (RR-8 mouse liver, 141 samples). The report's judgement: the sample as collected, not an error
# of NASA's curation.
# What the report says: OSD-379 describes all 141 samples as 'Left Lobe of the Liver' and carries no flag. In NASA's RSEM count table 12
# skeletal-muscle genes make up 1.0% to 5.2% of the counted reads of six samples (GL5, FI17, VL1, VI14, FI16, VI16) and 0.5% to 0.9% of two
# more (BI16, BL16), against a median below 0.001%. How many samples count as affected depends on the measure and the cut-off: the report's
# counts table gives, for the 12 genes (Acta1, Ckm, Myh1, Myh2, Myh4, Myl1, Mylpf, Tnnt3, Tnni2, Tnnc2, Actn3, Atp2a1), 6 of 141 samples at
# 1% of counted reads or more, 8 at 0.5% and 19 at 0.1%, and 17 of 141 with a raw Acta1 count above 10,000. (The report's rows for the
# estimated muscle fraction are our own estimate and are not computed here.)
# This script prints those counts, and also the counts for the smaller 8-gene set it was first written with (Acta1, Ckm, Myh1, Myh2, Myh4,
# Tnnt3, Tnni2, Mylpf): flagged if the share is above 0.1% of counted reads and above 10 times the median. Reads one NASA count table once
# (size printed).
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
SET12 = dict(SET, Myl1="ENSMUSG00000061816", Tnnc2="ENSMUSG00000017300", Actn3="ENSMUSG00000006457", Atp2a1="ENSMUSG00000030730")
F = Finding("V1", "OSD-379", "at least eight of 141 liver samples contain skeletal-muscle transcripts; six exceed 1% of counted reads")
name = osdr_find(379, r"RSEM_Unnormalized_Counts_GLbulkRNAseq\.csv$")[0]
F.say("NASA table:", name, "(%.1f MB), read once." % (osdr_size(379, name) / 1e6))
cols, tot, kept = stream_counts(379, name, set(SET12.values()))
share = {c: 100 * sum(kept[g][c] for g in SET.values()) / tot[c] for c in cols}
share12 = {c: 100 * sum(kept[g][c] for g in SET12.values()) / tot[c] for c in cols}
acta1 = {c: kept[SET["Acta1"]][c] for c in cols}
med = median(share.values())
flag = [k for k, v in share.items() if v > 0.1 and v > 10 * med]
F.say("Samples: %d; median muscle share %.5f %%; flagged (>0.1%% and >10x median): %d" % (len(cols), med, len(flag)))
top = sorted(share.items(), key=lambda kv: -kv[1])[:8]
F.rows(["sample column", "muscle share %"], [[k.split("_", 3)[-1], "%.3f" % v] for k, v in top])
F.say("Above 0.5%%: %d; above 1%%: %d; maximum %.2f %%." % (sum(v > 0.5 for v in share.values()), sum(v > 1 for v in share.values()), top[0][1]))
short = lambda c: c.split("_")[-1]
at = lambda th: sorted((short(c) for c, v in share12.items() if v >= th), key=lambda x: x)
F.head("12 muscle genes (Acta1, Ckm, Myh1, Myh2, Myh4, Myl1, Mylpf, Tnnt3, Tnni2, Tnnc2, Actn3, Atp2a1): share of counted reads")
top12 = sorted(share12.items(), key=lambda kv: -kv[1])[:8]
F.rows(["sample column", "12-gene share of counted reads %"], [[short(k), "%.2f" % v] for k, v in top12])
F.say("Median 12-gene share: %.5f %%" % median(share12.values()))
F.check("samples (columns)", len(cols), 141)
F.check("samples with a 12-gene share of 1% or more", len(at(1.0)), 6)
F.check("  their names", at(1.0), sorted(["GL5", "FI17", "VL1", "VI14", "FI16", "VI16"]))
F.check("samples with a 12-gene share of 0.5% or more", len(at(0.5)), 8)
F.check("  their names", at(0.5), sorted(["GL5", "FI17", "VL1", "VI14", "FI16", "VI16", "BI16", "BL16"]))
F.check("samples with a 12-gene share of 0.1% or more", len(at(0.1)), 19)
F.check("samples with a raw Acta1 count above 10,000", sum(v > 10000 for v in acta1.values()), 17)
F.check("median 12-gene share below 0.001%", median(share12.values()) < 0.001, True)
F.verdict(len(cols) == 141 and 15 <= len(flag) <= 25 and top[0][1] > 3, "between 15 and 25 of the 141 samples are flagged and the maximum share is above 3%")
