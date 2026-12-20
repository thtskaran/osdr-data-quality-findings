# FINDING LA08 (seriousness 3), study OSD-54 (human endothelial cells, two-colour arrays).
# What the report's one-line statement says: in OSD-54 the 12 rows whose own description is the 'Stratagene Universal Human Reference RNA'
# (the 'extract 1' rows, labelled Cy3) carry Factor Value[Spaceflight] 'Space Flight' (6 rows) or 'Ground Control' (6 rows) and a radiation
# dose in Parameter Value[absorbed radiation dose] (4.02 for the six 'Space Flight' rows, 0 for the six 'Ground Control' rows), as if the
# reference RNA had been flown and irradiated or kept as a ground control. 12 of 24 rows. In two-colour studies NASA records factors for the
# array, not the channel; OSD-396 does the opposite (its reference-RNA rows have 'Not Applicable'), so NASA is inconsistent with itself.
# The requested change is 'Not Applicable' and no radiation values on the 12 rows. NASA's sample table only.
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
F = Finding("LA08", "OSD-54", "12 reference-RNA channel rows are labelled Space Flight or Ground Control and given a radiation dose")
s = isa_sample(54)
desc = s.col("Comment [Sample_source_name]"); sf = s.col("Factor Value[Spaceflight]"); dose = s.col("Parameter Value[absorbed radiation dose]")
nm = s.col("Sample Name")
ref = [(n, f, d) for n, x, f, d in zip(nm, desc, sf, dose) if "reference rna" in x.lower()]
lab = [(n, f, d) for n, f, d in ref if f.strip().lower() in ("space flight", "ground control")]
F.say("Rows: %d; rows whose own description is a reference RNA: %d; of these labelled Space Flight or Ground Control: %d" % (len(nm), len(ref), len(lab)))
F.rows(["sample", "Spaceflight", "dose"], [list(x) for x in lab[:8]])
F.check("rows of the sample table", len(nm), 24)
F.check("reference-RNA rows labelled Space Flight", sum(f.strip().lower() == "space flight" for _, f, _ in lab), 6)
F.check("reference-RNA rows labelled Ground Control", sum(f.strip().lower() == "ground control" for _, f, _ in lab), 6)
F.check("doses on the Space Flight reference rows", sorted(set(d.strip() for _, f, d in lab if f.strip().lower() == "space flight")), ["4.02"])
F.check("doses on the Ground Control reference rows", sorted(set(d.strip() for _, f, d in lab if f.strip().lower() == "ground control")), ["0"])
F.verdict(len(nm) == 24 and len(ref) == 12 and len(lab) == 12, "all 12 reference-RNA rows (of 24) carry a flight or ground label")
