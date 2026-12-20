# FINDING LB27 (seriousness 1), study OSD-192 (land snail Helix lucorum, 30-day flight, RNA-seq; ENA project PRJNA400816). The report leaves
# open which side is wrong. What the report says: 8 of the 12 samples have group labels that conflict with the archive. NASA's sample table
# records the four samples 'statocyst1 control 2015' to 'statocyst4 control 2015' as Spaceflight 'Naive' (group NV, no food or water
# deprivation), while the archive (ENA sample alias 'ST group', title 'starvation control group of snails') records their runs as the
# starvation group; and it records the four samples 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space' and 'st k7
# control space' as group ST, while the archive records their runs as 'PF group (control in space)'. NASA's own protocol text defines the
# Naive group as animals with food and water ad libitum, and the paper says two groups of 4 were sequenced, whereas NASA and the archive
# each hold three sets of four runs. Which set of four is the starvation group cannot be settled from the public records. This script
# prints, for both sets of four, NASA's group and the archive's group of each sample and counts the conflicts (expected 8 of 12). It does
# not say which record is right.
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
F = Finding("LB27", "OSD-192", "8 of 12 samples have group labels that conflict with the archive")
s = isa_sample(192)
nm = s.col("Sample Name"); sf = s.col("Factor Value[Spaceflight]"); fd = s.col("Factor Value[Food Deprivation]")
wd = s.col("Factor Value[Water Deprivation]"); ah = s.col("Factor Value[Animal Housing]"); grp = s.col("Parameter Value[Group]")
F.head("NASA's sample table")
F.rows(["sample", "Spaceflight", "Food dep.", "Water dep.", "Housing", "Group"], list(zip(nm, sf, fd, wd, ah, grp)))
runs = ena_runs("PRJNA400816")
F.head("Archive (ENA) sample aliases and titles")
F.rows(["run", "alias", "title", "experiment title"], [[r["run_accession"], r["sample_alias"], r["sample_title"][:40], r["experiment_title"][:60]] for r in runs], 20)
def arch_of(name):
    for r in runs:
        if name.lower() in r["experiment_title"].lower():
            return r
    return None
def arch_group(name):
    r = arch_of(name)
    if not r: return "?"
    a = r["sample_alias"].strip()
    return "ST" if a.startswith("ST") else "PF" if a.startswith("PF") else "?"
sets = [("statocyst", "the four 'statocyst control 2015' samples (NASA: Naive, group NV)"), ("control space", "the four 'control space' samples (NASA: group ST)")]
conflicts = []
for key, text in sets:
    F.head("Set of four: " + text)
    rows = []
    for n, sp, g in zip(nm, sf, grp):
        if key not in n.lower(): continue
        r = arch_of(n); ag = arch_group(n)
        bad = g.strip() != ag
        if bad: conflicts.append(n)
        rows.append([n, sp, g.strip(), r["run_accession"] if r else "?", r["sample_alias"] if r else "?", ag, "CONFLICT" if bad else "agree"])
    F.rows(["sample", "NASA Spaceflight", "NASA group", "archive run", "archive alias", "archive group", ""], rows)
naive = [n for n, sp, f in zip(nm, sf, fd) if sp.strip().lower() == "naive" and f.strip().lower() == "no"]
F.say("\nThe script does not decide which record is right: the public records cannot settle which set of four is the starvation group.")
F.check("samples in NASA's table", len(nm), 12)
F.check("samples recorded Naive with no deprivation", len(naive), 4)
F.check("  of these, runs the archive gives to the 'ST group'", sum(arch_group(n) == "ST" for n in naive), 4)
F.check("samples recorded group ST whose runs the archive gives to 'PF group (control in space)'", sum(g.strip() == "ST" and "control" in (arch_of(n) or {"sample_alias": ""})["sample_alias"].lower() and arch_group(n) == "PF" for n, g in zip(nm, grp)), 4)
F.check("samples whose NASA group conflicts with the archive's group", len(conflicts), 8)
F.verdict(len(nm) == 12 and len(conflicts) == 8, "8 of 12 samples have a NASA group that conflicts with the archive's group: the 4 recorded Naive (archive: ST group) and the 4 recorded ST (archive: PF group, control in space); the script does not decide which record is right")
