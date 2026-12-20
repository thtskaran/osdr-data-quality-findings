# FINDING A06 (seriousness 1), study OSD-825 (mouse heart, diet and radiation; NASA's processed files are named GLDS-701; the same GEO
# series GSE272168 as OSD-720).
# What the report says: for 11 of 40 samples NASA's run sheet and assay table name the sequencing files (by SRA sample accession, an SRS
# number) of another animal's run, and NASA's own quality table gives for each of them the read count of that other run. Eight of the 11 are
# four pairs of animals exchanged inside one diet group; three (GSM8394936, GSM8394971, GSM8394972) hold a run of an animal of the other
# diet. The archive's assignment of runs to samples is the reference, and no line independent of it was available, so the archive could in
# principle itself be in error.
# The requested change is the SRS that the archive (ENA, sample alias = GSM) gives each GSM, in the file names of the run sheet and assay
# table. This script compares NASA's run sheet with ENA's run table.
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


def runsheet(n):
    name = osdr_find(n, r"runsheet\.csv$")
    if not name:
        raise SystemExit("no run sheet listed for OSD-%d" % n)
    return Table(osdr_text(n, name[0]), ","), name[0]


def geo_parse(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"\^SAMPLE = (GSM\d+)", line)
        if m:
            cur = out.setdefault(m.group(1), {"chars": {}, "raw": {}})
            continue
        if cur is None or not line.startswith("!"):
            continue
        k, _, v = line[1:].partition(" = ")
        cur["raw"].setdefault(k, []).append(v)
        if k.startswith("Sample_characteristics"):
            a, _, b = v.partition(": ")
            cur["chars"].setdefault(a.strip().lower(), []).append(b.strip())
    for g, r in out.items():
        raw = r["raw"]
        r["title"] = (raw.get("Sample_title") or [""])[0]
        r["source"] = " | ".join(raw.get("Sample_source_name_ch1", []) + raw.get("Sample_source_name_ch2", []))
        r["desc"] = " | ".join(raw.get("Sample_description", []))
        r["treat"] = " | ".join(raw.get("Sample_treatment_protocol_ch1", []))
        r["series"] = raw.get("Sample_series_id", [""])
    return out


def geo_series(gse):
    """All sample records of a GEO series in one request (GEO text view)."""
    return geo_parse(fetch("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=%s&targ=gsm&form=text&view=brief" % gse))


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


def geo_bioproject(gse):
    t = fetch("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=%s&targ=self&form=text&view=brief" % gse)
    m = re.search(r"BioProject: https://www.ncbi.nlm.nih.gov/bioproject/(PRJ\w+)", t)
    if not m:
        raise SystemExit("could not find the BioProject of %s in GEO" % gse)
    return m.group(1)


def srs_check(osd, gse, F, label_cols):
    """Run-sheet rows whose archive sample (SRS in the file name) differs from the sample the archive
    gives that GSM (ENA: sample_alias = GSM)."""
    rs, rsname = runsheet(osd)
    F.say("NASA file used:", rsname)
    proj = geo_bioproject(gse)
    runs = ena_runs(proj)
    F.say("Archive: GEO %s -> BioProject %s; ENA lists %d runs." % (gse, proj, len(runs)))
    srs_of_gsm, gsm_of_srs, reads_of_srs = {}, {}, {}
    for r in runs:
        srs_of_gsm[r["sample_alias"]] = r["secondary_sample_accession"]
        gsm_of_srs[r["secondary_sample_accession"]] = r["sample_alias"]
    names = rs.col("Sample Name")
    r1 = rs.col("read1_path")
    labs = [rs.col(c) for c in label_cols]
    out = []
    for i, (g, p) in enumerate(zip(names, r1)):
        m = re.search(r"SRS\d+", p)
        nasa_srs = m.group(0) if m else "?"
        own = srs_of_gsm.get(g, "?")
        if nasa_srs != own:
            out.append([g, nasa_srs, own, gsm_of_srs.get(nasa_srs, "(not in project)"), "; ".join(l[i] for l in labs)])
    return len(names), out


# ---- the finding ----
F = Finding("A06", "OSD-825", "11 of 40 samples are linked to another animal's sequencing run")
n, bad = srs_check(825, "GSE272168", F, ["Source Name"])
F.head("Rows where NASA's run is not the run the archive gives the sample")
F.rows(["GSM (sample)", "SRS NASA links", "SRS archive gives", "archive says NASA's SRS is GSM", "animal"], bad)
F.say("\nCount: %d of %d samples are linked to another sample's run." % (len(bad), n))
geo = geo_series("GSE272168")
diet = lambda g: " ".join(geo[g]["chars"].get("diet", [])) if g in geo else "?"
same_diet = [b[0] for b in bad if diet(b[0]) == diet(b[3])]
other_diet = [b[0] for b in bad if diet(b[0]) != diet(b[3])]
F.say("Rows whose attached run belongs to an animal of the same diet (GEO 'diet'):", same_diet)
F.say("Rows whose attached run belongs to an animal of the other diet:", other_diet)
F.check("run-sheet rows", n, 40)
F.check("rows linked to another sample's run", len(bad), 11)
F.check("  of these, rows whose attached run is of an animal of the same diet (four exchanged pairs)", len(same_diet), 8)
F.check("  of these, rows whose attached run is of an animal of the other diet", sorted(other_diet), ["GSM8394936", "GSM8394971", "GSM8394972"])
F.verdict(len(bad) == 11 and n == 40, "exactly 11 of the 40 run-sheet rows have an SRS different from the one ENA gives that GSM")
