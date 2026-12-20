# FINDING TP11 (seriousness 2), study OSD-147 (Arabidopsis hypocotyl, BRIC-17; GEO series GSE81442).
# What the report says: on all 10 wild-type rows of NASA's sample table, Canister and Position is 'A1', the source description is that of
# the first flown wild-type row ('space_flown ... Dragon,ISS; BRIC-A PDFU-1', also on the five ground controls) and the sample description
# names the ARG1 knockout line. Counted against the 10 wild-type rows: canister contradicted by the row's own Original Submitted Sample Name
# on 6 of 10 (FA2, FB1, FB2, GCA2, GCB1, GCB2); source description different from GEO's source name on 8 of 10; sample description naming
# the ARG1 knockout on 10 of 10. The 8 ARG1-knockout rows are right in all three columns (0 of 8).
# This script prints those counts. NASA's table against GEO; it shows the contradiction, the corrected canisters come from NASA's own
# Original Submitted Sample Names.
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
F = Finding("TP11", "OSD-147", "wild-type rows: canister and position wrong on 6 of 10, source description on 8, sample description on 10")
s = isa_sample(147)
geo = geo_series("GSE81442")
gt = s.col("Factor Value[Genotype]"); sf = s.col("Factor Value[Spaceflight]")
can = s.col("Parameter Value[Canister and Position]"); src = s.col("Comment[Source description]")
sd = s.col("Comment[Sample description]"); osn = s.col("Comment[Original Submitted Sample Name]")
nm = s.col("Sample Name"); sn = s.col("Source Name")
# GEO record of each row: the sample whose title equals the row's Original Submitted Sample Name
norm = lambda x: re.sub(r"\s+", " ", x.strip()).lower()
by_title = {norm(r["title"]): g for g, r in geo.items()}
def canister_from_name(t):
    m = re.search(r"BRIC ([AB]) PDFU-(\d)", t)
    return m.group(1) + m.group(2) if m else "?"
rows = {"Wild Type": [], "other": []}
for i in range(len(nm)):
    k = "Wild Type" if gt[i].strip() == "Wild Type" else "other"
    g = by_title.get(norm(osn[i]))
    gsrc = geo[g]["source"] if g else "(no GEO record with this title)"
    can_bad = canister_from_name(osn[i]) != can[i].strip()
    src_bad = src[i].strip() != gsrc.strip()
    gtis = " ".join(geo[g]["chars"].get("tissue source", [])) if g else ""
    tis_bad = ("ARG1" in sd[i]) != ("ARG1" in gtis or "knockout" in gtis.lower())
    rows[k].append([sn[i], sf[i], can[i], canister_from_name(osn[i]), can_bad, src_bad, tis_bad, sd[i][:34]])
wt, ko = rows["Wild Type"], rows["other"]
F.say("Rows: %d (%d wild type, %d other genotype); every wild-type row has canister: %s" % (len(nm), len(wt), len(ko), sorted(set(r[2] for r in wt))))
F.rows(["source name", "spaceflight", "NASA canister", "canister in own name", "canister wrong", "source text differs from GEO", "sample text differs from GEO", "NASA sample description"],
       [[r[0], r[1], r[2], r[3], "YES" if r[4] else "", "YES" if r[5] else "", "YES" if r[6] else "", r[7]] for r in wt])
gc_flown = [r[0] for r in wt if r[1] == "Ground Control" and "space_flown" in src[sn.index(r[0])]]
F.head("Counts against the 10 wild-type rows and the 8 other (ARG1-knockout) rows")
F.check("wild-type rows", len(wt), 10)
F.check("wild-type rows with canister and position contradicted by the row's own Original Submitted Sample Name", sum(r[4] for r in wt), 6)
F.check("wild-type rows whose source description differs from GEO's source name", sum(r[5] for r in wt), 8)
F.check("wild-type rows whose sample description names the ARG1 knockout line (GEO: wild-type hypocotyls)", sum("ARG1" in sd[sn.index(r[0])] for r in wt), 10)
F.check("wild-type ground-control rows whose source description says 'space_flown'", len(gc_flown), 5)
F.check("other (knockout) rows", len(ko), 8)
F.check("knockout rows wrong in any of the three columns", sum(r[4] or r[5] or r[6] for r in ko), 0)
F.verdict(len(wt) == 10 and sorted(r[0] for r in wt if r[4]) == ["FA2", "FB1", "FB2", "GCA2", "GCB1", "GCB2"] and sum(r[5] for r in wt) == 8 and sum(r[6] for r in wt) == 10 and sum(r[4] or r[5] or r[6] for r in ko) == 0,
          "6 of the 10 wild-type rows have a canister contradicted by their own sample name, 8 a source description that differs from GEO, 10 a sample description naming the ARG1 knockout, and 0 of the 8 knockout rows are wrong")
