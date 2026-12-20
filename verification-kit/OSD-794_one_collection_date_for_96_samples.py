# FINDING LB13 (seriousness 2), study OSD-794 (96 spacesuit swab samples; ENA project PRJNA545796).
# What the report says: s_OSD-794.txt gives Comment[Collection Date] '06-Feb-2017' for all 96 samples. Table 1 of the paper that describes
# these samples (Danko et al. 2021, Front Microbiol 12:608478) gives the sampling date of each of the 96 sample IDs: 11 different days
# between 12/14/2016 and 6/26/2017, and 2/6/2017 only for the 10 samples of SET-3. NASA's date therefore differs from the paper's for 86 of
# 96 samples. The BioSample records (read through ENA) give 13 different dates and equal the paper's for 78 of 96 samples. Of the 86 rows,
# 68 are those where the paper's table and the archive agree and 18 those where they disagree.
# The requested change is the date of Table 1 and the BioSample for the 68 rows, and the depositors' confirmation for the 18. The paper's
# Table 1 is not machine-readable metadata: the dates are transcribed into this script (PAPER below) from the published table.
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
PAPER = dict(x.split() for x in "JC-001 2016-12-28;JC-002 2016-12-14;JC-003 2017-02-06;JC-004 2017-03-15;JC-005 2017-05-16;JC-006 2017-05-30;JC-007 2017-05-30;JC-008 2017-06-08;JC-009 2017-06-08;JC-010 2017-06-12;JC-011 2017-06-12;JC-012 2017-06-26;JC-013 2016-12-28;JC-014 2017-02-06;JC-015 2017-03-15;JC-016 2017-05-30;JC-017 2017-06-26;JC-018 2016-12-28;JC-019 2016-12-14;JC-020 2017-02-06;JC-021 2017-03-15;JC-022 2017-05-30;JC-023 2016-12-28;JC-024 2016-12-14;JC-025 2017-02-06;JC-026 2017-03-15;JC-027 2017-05-16;JC-028 2017-05-30;JC-029 2017-05-30;JC-030 2017-06-08;JC-031 2017-06-12;JC-032 2017-06-12;JC-033 2017-06-26;JC-034 2016-12-28;JC-035 2017-03-15;JC-036 2017-05-30;JC-037 2017-06-26;JC-038 2016-12-28;JC-039 2016-12-14;JC-040 2017-03-15;JC-041 2017-05-30;JC-042 2017-06-14;JC-043 2017-06-26;JC-044 2016-12-28;JC-045 2016-12-14;JC-046 2017-02-06;JC-047 2017-03-15;JC-048 2017-03-16;JC-049 2016-12-28;JC-050 2016-12-14;JC-051 2017-02-06;JC-052 2017-03-15;JC-053 2017-05-16;JC-054 2017-05-30;JC-055 2017-05-30;JC-056 2017-06-08;JC-057 2017-06-08;JC-058 2017-06-12;JC-059 2017-06-12;JC-060 2017-06-26;JC-061 2016-12-28;JC-062 2017-02-06;JC-063 2017-03-15;JC-064 2017-05-30;JC-065 2017-06-26;JC-066 2016-12-28;JC-067 2016-12-14;JC-068 2017-02-06;JC-069 2017-03-15;JC-070 2017-05-30;JC-071 2016-12-28;JC-072 2016-12-14;JC-073 2017-02-06;JC-074 2017-03-15;JC-075 2017-05-16;JC-076 2017-05-30;JC-077 2017-05-30;JC-078 2017-06-08;JC-079 2017-06-12;JC-080 2017-06-12;JC-081 2017-06-26;JC-082 2016-12-28;JC-083 2017-03-15;JC-084 2017-05-30;JC-085 2017-06-26;JC-086 2016-12-28;JC-087 2016-12-14;JC-088 2017-03-15;JC-089 2017-05-30;JC-090 2017-06-14;JC-091 2017-06-26;JC-092 2016-12-28;JC-093 2016-12-14;JC-094 2017-02-06;JC-095 2017-03-15;JC-096 2017-03-16".split(";"))   # sample ID -> sampling date in Table 1 of the paper (ISO format), transcribed
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
nasa_fmt = lambda iso: "%s-%s-%s" % (iso[8:10], MONTHS[int(iso[5:7]) - 1], iso[:4])
F = Finding("LB13", "OSD-794", "one collection date, 06-Feb-2017, for all 96 samples; the paper gives 11 dates")
s = isa_sample(794)
nd = s.col("Comment[Collection Date]"); src = [x.strip() for x in s.col("Source Name")]
F.say("NASA: %d samples; distinct collection dates: %s" % (len(nd), sorted(set(nd))))
runs = ena_runs("PRJNA545796", "run_accession,sample_alias,experiment_accession,collection_date")
dates = {}
for r in runs: dates[r["collection_date"]] = dates.get(r["collection_date"], 0) + 1
ena = {r["sample_alias"].strip(): r["collection_date"].strip() for r in runs}
F.say("ENA PRJNA545796: %d runs; distinct collection dates: %d" % (len(runs), len([k for k in dates if k])))
F.rows(["collection date (ENA)", "runs"], [[k or "(blank)", v] for k, v in sorted(dates.items())])
nasa = dict(zip(src, [x.strip() for x in nd]))
differ = [k for k in sorted(PAPER) if nasa.get(k) != nasa_fmt(PAPER[k])]
agree_arch = [k for k in differ if ena.get(k) == PAPER[k]]
disagree_arch = [k for k in differ if ena.get(k) != PAPER[k]]
F.head("The %d rows where NASA's date differs from the paper's Table 1: %d where the paper and the archive agree, %d where they do not" % (len(differ), len(agree_arch), len(disagree_arch)))
F.say("Rows where paper and archive disagree (sample, NASA, paper's Table 1, archive):")
F.rows(["sample", "NASA", "paper Table 1", "archive (ENA)"], [[k, nasa[k], PAPER[k], ena.get(k, "?")] for k in disagree_arch])
F.say("Rows where paper and archive agree: %s" % ", ".join(agree_arch))
F.check("samples in NASA's table", len(nd), 96)
F.check("distinct collection dates in NASA's table", len(set(nd)), 1)
F.check("samples in the paper's Table 1 (as transcribed)", len(PAPER), 96)
F.check("distinct sampling dates in the paper's Table 1", len(set(PAPER.values())), 11)
F.check("distinct collection dates in ENA", len([k for k in dates if k]), 13)
F.check("rows where NASA's date differs from the paper's", len(differ), 86)
F.check("  of these, the archive agrees with the paper", len(agree_arch), 68)
F.check("  of these, the archive disagrees with the paper", len(disagree_arch), 18)
F.check("samples (of 96) where the archive's date equals the paper's", sum(ena.get(k) == PAPER[k] for k in PAPER), 78)
F.check("SET-3 samples where NASA's date equals the paper's", len(PAPER) - len(differ), 10)
F.check("the 18 rows where paper and archive disagree", disagree_arch, ["JC-001", "JC-002", "JC-005", "JC-006", "JC-013", "JC-018", "JC-019", "JC-023", "JC-024", "JC-027", "JC-028", "JC-034", "JC-035", "JC-038", "JC-039", "JC-043", "JC-044", "JC-045"])
F.verdict(len(nd) == 96 and len(set(nd)) == 1 and len([k for k in dates if k]) >= 10, "NASA gives one date to all 96 samples while ENA records 13 distinct dates and the paper's Table 1 gives 11; the 86 rows that differ from the paper split 68 and 18 against the archive")
