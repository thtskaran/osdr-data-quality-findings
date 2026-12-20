# FINDING LA03 (seriousness 1), study OSD-276 (ISS swabs, 16S; ENA project PRJNA376404). The report leaves open which side is wrong.
# What the report says: NASA's sample table gives SP7 the location 'STBD crew quarters air vent' and SP8 'lab aft air vent' (Sample Location
# is the study's only factor). The BioSample and ENA records of the same two samples (SAMN06392627 = SP7, SAMN06392628 = SP8) give the
# reverse; the other 13 of 15 samples agree with the archive, apart from spelling. The investigators' original sample sheet, which is not
# public, would settle it.
# This script prints each sample's location in NASA's table and in its BioSample record and lists those that differ; it does not say which
# record is right. The fuzzy match (0.85) tolerates NASA spelling slips such as pot/port in other rows.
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


def ena_runs(accession, fields="run_accession,sample_accession,secondary_sample_accession,sample_alias,sample_title,"
                              "experiment_accession,experiment_title,library_name,read_count"):
    """ENA read-run table for a project or run accession, as a list of dicts."""
    u = ("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=%s&result=read_run&fields=%s&format=tsv&limit=0"
         % (accession, fields))
    t = Table(fetch(u))
    return t.dicts()


def biosample(acc):
    """EBI BioSamples record (mirrors NCBI SAMN records): dict of characteristic -> first value, plus name."""
    d = json.loads(fetch("https://www.ebi.ac.uk/biosamples/samples/%s" % acc))
    ch = {k.lower(): v[0]["text"] for k, v in d.get("characteristics", {}).items() if v}
    ch["_name"] = d.get("name", "")
    return ch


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
F = Finding("LA03", "OSD-276", "locations of samples SP7 and SP8 differ between NASA and the archive (exchanged)")
s = isa_sample(276)
nasa = dict(zip([x.strip() for x in s.col("Sample Name")], [x.strip() for x in s.col("Factor Value[Sample Location]")]))
runs = ena_runs("PRJNA376404", "run_accession,sample_accession,sample_alias")
samn = {r["sample_alias"].strip(): r["sample_accession"] for r in runs}
import difflib
def loc(samn_acc):
    return biosample(samn_acc).get("description", "?")
def same(a, b):  # tolerate NASA/archive spelling slips such as 'pot' for 'port'
    return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() >= 0.85
rows = []; bad = []
for name, l in sorted(nasa.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0)):
    if name in samn:
        a = loc(samn[name]); w = not same(a, l)
        if w: bad.append(name)
        rows.append([name, samn[name], l, a, "DISAGREES" if w else "ok"])
F.rows(["sample", "BioSample", "NASA location", "BioSample location", ""], rows)
F.say("\nCount: %d of %d samples disagree: %s" % (len(bad), len(rows), bad))
F.verdict(sorted(bad) == ["SP7", "SP8"] and len(rows) == 15, "exactly SP7 and SP8 of 15 samples have a location different from their BioSample record")
