import csv, os, re, glob, sys
ROOT = "."
DATA = ROOT + "/data"
csv.field_size_limit(10**8)
ACC = re.compile(r"\b(GSM\d{4,}|SAMN\d{5,}|SAMD\d{5,}|SAMEA\d{5,}|ERS\d{5,}|SRS\d{5,}|SRR\d{5,}|ERR\d{5,}|DRR\d{5,}|DRS\d{5,}|SRX\d{5,}|ERX\d{5,})\b")
ACC2 = re.compile(r"(GSM\d{4,}|SAMN\d{5,}|SAMD\d{5,}|SAMEA\d{5,}|ERS\d{5,}|SRS\d{5,}|SRR\d{5,}|ERR\d{5,}|DRR\d{5,}|DRS\d{5,}|SRX\d{5,}|ERX\d{5,})")

def studies():
    out = []
    for d in os.listdir(DATA):
        m = re.fullmatch(r"OSD-(\d+)", d)
        if m: out.append(int(m.group(1)))
    return sorted(out)

def read_tab(path):
    """Return (header, rows) of an ISA tab file; header de-duplicated by position, rows lists."""
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        rd = csv.reader(f, delimiter="\t", quotechar='"')
        rows = [r for r in rd]
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows: return [], []
    h = [c.strip() for c in rows[0]]
    body = []
    for r in rows[1:]:
        r = [c.strip() for c in r]
        r += [""] * (len(h) - len(r))
        body.append(r[:len(h)])
    return h, body

def isa_files(n):
    base = f"{DATA}/OSD-{n}"
    dirs = [d for d in glob.glob(base + "/*ISA*") if os.path.isdir(d)]
    s, a, i = [], [], []
    for d in dirs:
        s += sorted(glob.glob(d + "/s_*.txt"))
        a += sorted(glob.glob(d + "/a_*.txt"))
        i += sorted(glob.glob(d + "/i_*.txt"))
    return s, a, i

def col(h, name):
    return [k for k, c in enumerate(h) if c == name]

def runsheets(n):
    return sorted(glob.glob(f"{DATA}/OSD-{n}/*runsheet*.csv"))

def read_csv(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        rows = list(csv.reader(f))
    return (rows[0], rows[1:]) if rows else ([], [])

def natkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]

SKIP_PREFIX = ("Term Source", "Term Accession", "Protocol REF", "Unit", "Parameter Value")
FILE_COLS = ("Raw Data File", "Array Data File", "Raw Spectral Data File", "Derived Array Data File",
             "Derived Data File", "Derived Spectral Data File", "Image File", "Array Data Matrix File")
RAW_COLS = ("Raw Data File", "Array Data File", "Raw Spectral Data File", "Derived Array Data File", "Image File")
ID_COLS = ("Extract Name", "Labeled Extract Name", "Assay Name", "Hybridization Assay Name", "MS Assay Name",
           "Scan Name", "Library Name") + FILE_COLS

def ident_cells(h, r, mode):
    """Cells of a row that carry identity (not parameters/terms)."""
    out = []
    for k, c in enumerate(h):
        v = r[k]
        if not v: continue
        if c.startswith(SKIP_PREFIX): continue
        if mode == "assay":
            if c == "Sample Name": continue
            if c in ID_COLS or c.startswith("Comment") or c.endswith("Name"):
                out.append((c, v))
        else:
            if c.startswith("Factor Value") : continue
            out.append((c, v))
    return out

def load_study(n):
    s, a, i = isa_files(n)
    S = []   # list of (file, header, rows)
    for p in s:
        h, b = read_tab(p); S.append((os.path.basename(p), h, b))
    A = []
    for p in a:
        h, b = read_tab(p); A.append((os.path.basename(p), h, b))
    return S, A

def sample_index(S):
    """Sample Name -> list of (file, header, row)"""
    idx = {}
    for f, h, b in S:
        sc = col(h, "Sample Name")
        if not sc: continue
        for r in b:
            idx.setdefault(r[sc[0]], []).append((f, h, r))
    return idx

def norm(x):
    return re.sub(r"[^a-z0-9]", "", x.lower())

def accs(text):
    return ACC2.findall(text)

def acc_type(a):
    return re.match(r"[A-Z]+", a).group(0)

def acc_num(a):
    return int(re.search(r"\d+", a).group(0))
