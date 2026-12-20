# FINDING LA07 (seriousness 2), study OSD-303 (ISS Bacillus isolates, whole-genome sequencing). What the report says: NASA's sample table
# names the organism of the isolate of run SRR11948415 'Thermus amyloliquefaciens', while the archive (ENA) records it as Bacillus
# amyloliquefaciens, as NASA's table does for the 8 other amyloliquefaciens rows. A taxon named 'Thermus amyloliquefaciens' exists in NCBI
# Taxonomy (taxon identifier 1449080), so the fault is that it is the wrong organism for this isolate, not that the name is invalid. A
# second, smaller fault: the Source Name 'WGS of  ISS Bacillus : IIF7SW-P1' is used by two rows, SRR11948398 and SRR11948426, although ENA
# gives SRR11948398 the strain IIF7SG-B4. The report asks the depositors to confirm that run SRR11948398 is strain IIF7SG-B4; the matter is
# not treated as settled. The requested changes, once confirmed, are Bacillus amyloliquefaciens for SRR11948415 and the Source Name 'WGS of
# ISS Bacillus : IIF7SG-B4' for SRR11948398.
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
F = Finding("LA07", "OSD-303", "row SRR11948415 is named 'Thermus amyloliquefaciens'; the archive gives Bacillus amyloliquefaciens; one Source Name is used twice")
s = isa_sample(303)
org = s.col("Characteristics[Organism]"); src = s.col("Source Name"); smp = s.col("Sample Name")
bad_org = [(a, b) for a, b in zip(smp, org) if "thermus amyloliquefaciens" in b.lower()]
F.say("Rows with organism 'Thermus amyloliquefaciens':", bad_org)
def tax(name):
    d = json.loads(fetch("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=taxonomy&retmode=json&term=%s" % urllib.parse.quote('"%s"[Scientific Name]' % name)))
    return int(d["esearchresult"]["count"])
F.say("NCBI Taxonomy hits: 'Thermus amyloliquefaciens' = %d; 'Bacillus amyloliquefaciens' = %d" % (tax("Thermus amyloliquefaciens"), tax("Bacillus amyloliquefaciens")))
dup = {k: [m for m, x in zip(smp, src) if x == k] for k in set(src) if src.count(k) > 1}
F.say("Source Names used by more than one sample:", dup)
e = Table(fetch("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRR11948398&result=read_run&fields=run_accession,strain&format=tsv")).dicts()[0]
F.say("ENA strain of SRR11948398:", e["strain"])
o = Table(fetch("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRR11948415&result=read_run&fields=run_accession,scientific_name&format=tsv")).dicts()[0]
F.say("ENA scientific name of SRR11948415:", o["scientific_name"], "| NASA organism:", bad_org[0][1] if bad_org else "?")
ok = len(bad_org) == 1 and o["scientific_name"] == "Bacillus amyloliquefaciens" and len(dup) == 1 and "IIF7SG-B4" in e["strain"]
F.say("Note: the NCBI Taxonomy lookup above shows that 'Thermus amyloliquefaciens' exists as a taxon; the discrepancy is that NASA's organism differs from the one the archive gives for the isolate, not that the name is invalid.")
F.check("isolates in NASA's sample table", len(smp), 30)
F.check("rows with organism 'Thermus amyloliquefaciens'", len(bad_org), 1)
F.check("other rows with organism 'Bacillus amyloliquefaciens'", sum("bacillus amyloliquefaciens" in b.lower() for b in org), 8)
F.check("ENA scientific name of SRR11948415", o["scientific_name"], "Bacillus amyloliquefaciens")
F.check("Source Names used by more than one row", len(dup), 1)
F.check("ENA strain of SRR11948398", e["strain"], "IIF7SG-B4")
F.verdict(ok, "one NASA row says Thermus amyloliquefaciens where ENA says Bacillus amyloliquefaciens, exactly one Source Name is duplicated, and ENA names the duplicated row's strain IIF7SG-B4")
