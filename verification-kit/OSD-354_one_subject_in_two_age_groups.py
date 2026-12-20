# FINDING LA35 (seriousness 2), study OSD-354 (human muscle biopsies, training study; GEO series GSE155933).
# What the report says: the two samples of subject A584, taken before and after training, are placed in different age groups by NASA's
# sample table: 'Young Adult' and '18-39' for the post-training sample (GSM4716101), 'Middle Adult' and '40-60' for the pre-training sample
# (GSM4716231); the sample taken later (day 56) is in the younger group. The original deposit of the pre-training sample (GSM2793249) gives
# 'middle aged adult'; GEO's record of GSM4716101 says 'young adult'. Which sample carries the wrong group is not settled. A smaller fault
# in the same table: for subject C600 the developmental stage says 'Middle Adult' while the age factor says '18-39' (1 of 230 rows).
# This script lists subjects recorded in more than one age group, the rows whose developmental stage contradicts the age factor, and the GEO
# records.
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


def geo_sample(gsm):
    return geo_parse(fetch("https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=%s&targ=self&form=text&view=brief" % gsm)).get(gsm)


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
F = Finding("LA35", "OSD-354", "subject A584 is in two age groups, '18-39' and '40-60'")
s = isa_sample(354)
subj = s.col("Characteristics[Study Subject]"); age = s.col("Factor Value[Age]"); gsm = s.col("Sample Name")
by = {}
for a, b, g in zip(subj, age, gsm): by.setdefault(a.strip(), set()).add(b.strip())
bad = {k: sorted(v) for k, v in by.items() if len(v) > 1}
F.say("Subjects: %d; subjects recorded in more than one Age group: %s" % (len(by), bad))
g = geo_sample("GSM4716101")
F.say("GEO record GSM4716101:", g["title"], "|", "; ".join(sum(g["chars"].values(), [])))
stage = s.col("Characteristics[developmental stage]")
amap = {"18-39": "young adult", "40-60": "middle adult"}
odd = [(a.strip(), b.strip(), st.strip(), g.strip()) for a, b, st, g in zip(subj, age, stage, gsm) if amap.get(b.strip()) and st.strip().lower() != amap[b.strip()]]
F.say("Rows whose developmental stage contradicts the age factor: %s" % odd)
g2 = geo_sample("GSM2793249")
F.say("GEO record GSM2793249 (original deposit of the pre-training sample):", g2["title"] if g2 else "(not found)", "|", "; ".join(sum(g2["chars"].values(), [])) if g2 else "")
F.check("subjects recorded in more than one age group", sorted(bad), ["A584"])
F.check("rows in the sample table", len(gsm), 230)
F.check("rows whose developmental stage contradicts the age factor (subject C600)", [(o[0], o[2]) for o in odd], [("C600", "Middle Adult")])
g3 = geo_sample("GSM2793622")
F.say("GEO record GSM2793622 (original deposit of C600's sample):", g3["title"] if g3 else "(not found)", "|", "; ".join(sum(g3["chars"].values(), [])) if g3 else "")
F.check("developmental stage in the original deposit GSM2793249 (A584 pre-training)", " ".join(g2["chars"].get("developmental stage", [])).lower() if g2 else "?", "middle aged adult")
F.check("developmental stage in the original deposit GSM2793622 (C600)", " ".join(g3["chars"].get("developmental stage", [])).lower() if g3 else "?", "young adult")
F.verdict(list(bad) == ["A584"] and "young adult" in " ".join(g["chars"].get("age group", [])).lower(), "A584 is the only subject in two age groups and GEO's record of the post sample says young adult")
