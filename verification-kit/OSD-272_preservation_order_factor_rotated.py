# FINDING A15 (seriousness 2), study OSD-272 (mouse spleen; 'Factor Value[Order of Preservation]'). What the report says: in NASA's sample
# table 15 of 58 samples carry the 'Order of Preservation' value of the next group in the sequence (First set, Second set, Third set, Fourth
# set, Dry Ice Control Set, Liquid Nitrogen Control Set, each shifted by one position; the last carries the value of the first). NASA's run
# sheet and SampleTable use the unshifted values for the same 15 samples. In all 15 the set written in the sample name is the set the run
# sheet gives; the set in the sample name equals the run-sheet value in 58 of 58 rows. The report asks the depositing laboratory to confirm
# the set of the 15 samples (the sample names could in principle themselves carry the wrong set); the requested change, once confirmed, is
# the run-sheet value. This script parses all six set names from the sample names and compares them with the sample table and the run sheet.
# NASA's files only.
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


def runsheet(n):
    name = osdr_find(n, r"runsheet\.csv$")
    if not name:
        raise SystemExit("no run sheet listed for OSD-%d" % n)
    return Table(osdr_text(n, name[0]), ","), name[0]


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
F = Finding("A15", "OSD-272", "'Factor Value[Order of Preservation]' differs from NASA's run sheet in 15 of 58 samples")
s = isa_sample(272)
rs, rsname = runsheet(272)
F.say("Comparing the ISA sample table with NASA's run sheet", rsname, "and with the set written in each sample name.")
rcol = [h for h in rs.header if "Order of Preservation" in h][0]
run = dict(zip(rs.col("Sample Name"), rs.col(rcol)))
SETS = [("FirstSet", "First set of animals processed in a day of operations"),
        ("SecondSet", "Second set of animals processed in a day of operations"),
        ("ThirdSet", "Third set of animals processed in a day of operations"),
        ("FourthSet", "Fourth set of animals processed in a day of operations"),
        ("LN2_CTRLSet", "Liquid Nitrogen Control Set"),
        ("DI_CTRLSet", "Dry Ice Control Set")]
def set_in_name(n):
    for token, full in SETS:
        if "_" + token + "_" in n: return token, full
    return None, None
rows = []; name_eq_run = 0; name_eq_isa = 0; unparsed = 0; compared = 0
for n, v in zip(s.col("Sample Name"), s.col("Factor Value[Order of Preservation]")):
    if n not in run: continue
    compared += 1
    tok, full = set_in_name(n)
    if tok is None: unparsed += 1
    name_eq_run += full == run[n].strip()
    name_eq_isa += full == v.strip()
    if run[n].strip() != v.strip():
        rows.append([n.split("SPL_")[-1], v[:30], run[n][:30], tok or "-", "yes" if full == run[n].strip() else "no", "yes" if full == v.strip() else "no"])
F.head("Rows where the ISA sample table and the run sheet differ")
F.rows(["sample", "ISA sample table", "run sheet / processed groups", "set in sample name", "name = run sheet", "name = sample table"], rows)
F.say("\nSets parsed from the sample names: %s; names with no set parsed: %d" % ([t for t, _ in SETS], unparsed))
F.check("samples in the sample table and the run sheet", compared, 58)
F.check("rows where the sample table differs from the run sheet", len(rows), 15)
F.check("rows where the set written in the sample name equals the run-sheet value", name_eq_run, 58)
F.check("rows where the set written in the sample name differs from the sample-table value", compared - name_eq_isa, 15)
F.check("names with no set parsed", unparsed, 0)
F.verdict(len(rows) == 15, "15 of 58 rows have an Order of Preservation value in the ISA sample table that differs from the run sheet, which agrees with the set written in the sample name in 58 of 58 rows")
