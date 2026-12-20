# FINDING T01 (seriousness 1), study OSD-3 (Drosophila, STS-121; GEO series GSE23880).
# What the report says: in NASA's assay table the 18 array files are listed under the sample names in the reverse order of NASA's own sample
# table, so each sample is linked to the array of the sample at the mirror position; the run sheet and the processed tables inherit this.
# All 18 samples are linked to an array of the other flight or ground group, and 12 of 18 to an array of the other developmental stage
# (larva or adult). NASA's own sample table and the GEO sample records agree with each other and not with the assay table.
# The requested change is to link each sample name to the array of its own GEO record (GSM588931 to GSM588948 in the order of the Source
# Name column). This script reads NASA's run sheet (which carries the same pairing) and GEO's sample records; needs no arguments.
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
OSD = 3
F = Finding("T01", "OSD-3", "all 18 arrays are listed under the sample at the mirror position")
rs, rsname = runsheet(OSD)
F.say("NASA file used:", rsname)
src = rs.col("Source Name"); fil = rs.col("Array Data File Name"); fac = rs.col("Factor Value[Spaceflight]")
sname = rs.col("Sample Name")
gsm_s = [re.search(r"GSM\d+", s).group(0) for s in src]
gsm_f = [re.search(r"GSM\d+", s).group(0) for s in fil]
geo = geo_series("GSE23880")
F.say("GEO series GSE23880: %d sample records read." % len(geo))

def geo_group(g):
    r = geo[g]
    grp = " ".join(r["chars"].get("environmental treatment group", []) + [r["source"]]).lower()
    flt = "control" not in grp
    stage = " ".join(r["chars"].get("developmental stage", [])).lower()
    return ("flight" if flt else "ground"), ("adult" if "adult" in stage else "larva")

F.head("What NASA's record says, and what the archive says about the array NASA attached")
rows = []; mism = 0; grp_wrong = 0; stage_wrong = 0
for sn, fa, so, ff, fv in zip(sname, fil, gsm_s, gsm_f, fac):
    nasa_grp = "flight" if "Flight" in fv else "ground"
    nasa_stage = "adult" if "Adult" in sn else "larva"
    g_own = geo_group(so); g_att = geo_group(ff)
    differ = so != ff
    mism += differ
    gw = g_att[0] != nasa_grp; sw = g_att[1] != nasa_stage
    grp_wrong += gw; stage_wrong += sw
    rows.append([sn.split("wo_")[-1], so, ff, "%s/%s" % (nasa_grp, nasa_stage), "%s/%s" % g_att, "WRONG" if (gw or sw) else "ok"])
F.rows(["sample name", "own GSM", "attached GSM", "NASA says", "GEO says of attached", ""], rows)
F.say("\nRows where the array attached is not the sample's own array: %d of %d" % (mism, len(rows)))
F.say("Rows where the attached array is of the other flight/ground group: %d of %d" % (grp_wrong, len(rows)))
F.say("Rows where the attached array is of the other developmental stage: %d of %d" % (stage_wrong, len(rows)))
F.say("Sum of own and attached GSM numbers (constant 1177879 if the order is exactly reversed): %s"
      % sorted(set(int(a[3:]) + int(b[3:]) for a, b in zip(gsm_s, gsm_f))))
F.check("rows where the array attached is not the sample's own array", mism, 18)
F.check("rows where the attached array is of the other flight/ground group", grp_wrong, 18)
F.check("rows where the attached array is of the other developmental stage", stage_wrong, 12)
ok = mism == len(rows) == 18 and grp_wrong == 18 and stage_wrong == 12
F.verdict(ok, "all 18 rows have different own/attached GSM, all 18 cross the flight/ground group and 12 of 18 cross the developmental stage, by GEO's own labels")
