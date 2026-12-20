# FINDING A09 (seriousness 2), study OSD-391 (63 bacterial isolates, sequencing runs; ENA project PRJNA728748).
# What the report says: in 46 of the 63 rows the run named in NASA's assay table belongs, per ENA, to a different isolate of the same
# species. NASA's BioSample accession for each isolate agrees with the isolate name; only the run is off. The other 17 rows have the correct
# run.
# The requested change is the run that ENA links to each isolate's BioSample. Independent source: ENA read-run records of the project of the
# listed runs.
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
F = Finding("A09", "OSD-391", "46 of 63 isolates carry a run that ENA gives to another isolate")
asy = list(isa_tables(391, "a_").values())[0]
smp = isa_sample(391)
srr = {}
for r in asy.rows:
    m = re.findall(r"SRR\d+", " ".join(r))
    if m: srr[r[0].strip()] = m[0]
F.say("Isolates with a run in NASA's assay table:", len(srr))
first = sorted(srr.values())[0]
proj = Table(fetch("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=%s&result=read_run&fields=study_accession&format=tsv" % first)).col("study_accession")[0]
runs = ena_runs(proj)
alias = {r["run_accession"]: r["sample_alias"].strip() for r in runs}
sam_of_alias = {r["sample_alias"].strip(): r["run_accession"] for r in runs}
norm = lambda x: re.sub(r"\s+", " ", x.strip()).lower()
rows = []; bad = 0
for name, run in srr.items():
    arch = alias.get(run, "?")
    w = norm(arch) != norm(name); bad += w
    if w: rows.append([name, run, arch, sam_of_alias.get(name, "?")])
F.say("ENA project %s lists %d runs." % (proj, len(runs)))
F.rows(["isolate (NASA)", "run NASA lists", "isolate ENA says owns that run", "run ENA gives this isolate"], rows, 12)
F.say("\nCount: %d of %d isolates have a run that ENA gives to another isolate." % (bad, len(srr)))
F.check("isolates with a run in NASA's assay table", len(srr), 63)
F.check("isolates whose listed run belongs to another isolate", bad, 46)
F.check("isolates whose listed run belongs to that isolate", len(srr) - bad, 17)
F.check("ENA project", proj, "PRJNA728748")
F.verdict(len(srr) == 63 and bad == 46, "46 of 63 listed runs have an ENA sample alias different from the isolate they are listed for")
