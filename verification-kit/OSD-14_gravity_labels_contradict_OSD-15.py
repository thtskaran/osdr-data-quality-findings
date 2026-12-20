# FINDING LA02 (seriousness 1), study OSD-14 (Pseudomonas aeruginosa PAO1 in a rotating wall vessel; GEO series GSE16970). What the report
# says: NASA's OSD-14 labels the three arrays grown in the horizontal rotating wall vessel 'uG by RWV' and the two arrays grown in the
# vertical vessel '1G by RWV' (5 of 8 labels). The protocol text in NASA's own OSD-14 investigation file says the reverse (vertical position
# = LSMMG, low-shear modelled microgravity; horizontal position = NG, normal gravity), GEO's records agree with that text, and NASA's OSD-15
# labels the same two vertical arrays as simulated microgravity. The finding is only that NASA's records contradict each other; it does not
# show which label matches the hardware, because 'vertical' and 'horizontal' may describe the vessel or its axis of rotation, and this
# script does not decide it. This script prints NASA's OSD-14 label, NASA's OSD-15 label and the depositors' GEO record for each array, and
# the protocol sentence of NASA's investigation file.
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
F = Finding("LA02", "OSD-14", "gravity labels of five of eight arrays contradict NASA's own protocol text and OSD-15")
s14 = isa_sample(14); s15 = isa_sample(15)
def labels(t):
    out = {}
    col = [h for h in t.header if h.startswith("Factor Value[Microgravity Simulation")][0]
    for src, v in zip(t.col("Source Name"), t.col(col)):
        m = re.search(r"GSM\d+", src)
        if m: out[m.group(0)] = v
    return out
l14 = labels(s14); l15 = labels(s15)
geo = geo_series("GSE16970")
def geo_gravity(r):
    txt = (r["title"] + " " + r["source"] + " " + " ".join(sum(r["chars"].values(), []))).lower()
    if "normal gravity" in txt or "(ng)" in txt: return "1G by RWV"
    if "lsmmg" in txt: return "uG by RWV"
    if "rpm" in txt or "random positioning" in txt: return "uG by random positioning machine"
    return "?"
F.head("NASA OSD-14 label, NASA OSD-15 label (same array) and the depositors' GEO record")
rows = []; wrong = 0
for g in sorted(l14):
    gg = geo_gravity(geo[g]); bad = gg != l14[g]; wrong += bad
    rows.append([g, geo[g]["title"], l14[g], l15.get(g, "(not in OSD-15)"), gg, "DISAGREES" if bad else "ok"])
F.rows(["array", "GEO title", "NASA OSD-14", "NASA OSD-15", "GEO says", ""], rows)
F.say("\nArrays whose NASA OSD-14 label contradicts the depositors' record: %d of %d" % (wrong, len(rows)))
F.say("Arrays labelled differently in NASA's OSD-14 and OSD-15:", sum(1 for g in l14 if g in l15 and l14[g].split()[0] != l15[g].split()[0]))
files14 = isa(14)
inv = [k for k in files14 if k.startswith("i_")]
prot = re.findall(r"[^.]*RWV device in vertical position \(LSMMG\)[^\t]*", files14[inv[0]]) if inv else []
F.say("\nProtocol sentence in NASA's investigation file %s: %s" % (inv[0] if inv else "(none listed)", prot[0].strip()[:300] if prot else "(not found)"))
F.check("arrays whose OSD-14 label differs from the depositors' GEO record", wrong, 5)
F.check("arrays of OSD-14", len(rows), 8)
F.check("arrays labelled differently in OSD-14 and OSD-15", sum(1 for g in l14 if g in l15 and l14[g].split()[0] != l15[g].split()[0]), 2)
F.check("protocol sentence (vertical = LSMMG, horizontal = NG) found in NASA's investigation file", bool(prot) and "horizontal position (NG)" in prot[0], True)
F.verdict(wrong == 5 and len(rows) == 8, "5 of 8 OSD-14 labels differ from GEO's record and from NASA's protocol text, and 2 arrays are labelled differently in OSD-14 and OSD-15; the script does not decide which label matches the hardware")
