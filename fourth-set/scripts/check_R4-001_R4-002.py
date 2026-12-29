"""Repeats the two read-file checks of the fourth set against NASA's live service.

R4-001: do three pairs of 10x libraries of OSD-927 and OSD-929 share their cell barcodes?
R4-002: does each raw read file of OSD-481 begin with the same reads as a file of OSD-483?

Needs only Python 3 (standard library) and a network connection. It downloads the first 30 MB of nine
files for R4-001 (about 270 MB in all) and the first 256 KB of 48 files for R4-002 (about 12 MB).
Run:  python3 check_R4-001_R4-002.py          (both)      or      python3 check_R4-001_R4-002.py R4-002
"""
import collections, hashlib, itertools, json, sys, urllib.parse, urllib.request, zlib

BASE = "https://osdr.nasa.gov"


def fetch(study, name, nbytes):
    """The first nbytes of a file of a study, from NASA's service (follows the redirect, resumes if cut)."""
    url = "%s/geode-py/ws/studies/OSD-%s/download?source=datamanager&file=%s" % (BASE, study, urllib.parse.quote(name))
    data = b""
    for _ in range(8):
        if len(data) >= nbytes:
            break
        req = urllib.request.Request(url, headers={"Range": "bytes=%d-%d" % (len(data), nbytes - 1), "User-Agent": "record-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                data += r.read()
        except Exception as e:  # a dropped connection: ask again from where it stopped
            print("   (retrying %s: %s)" % (name, e))
    return data[:nbytes]


def reads(gz):
    """The read sequences and the first read name of a gzip file that was cut short."""
    z = zlib.decompressobj(31)
    parts = []
    while gz:
        try:
            parts.append(z.decompress(gz))
        except zlib.error:
            break
        gz = z.unused_data
        if z.eof and gz:
            z = zlib.decompressobj(31)
        else:
            break
    lines = b"".join(parts).split(b"\n")
    return lines[1:len(lines) - 3:4], lines[0].decode("ascii", "replace")


def file_list(study):
    with urllib.request.urlopen(urllib.request.Request("%s/osdr/data/osd/files/%s" % (BASE, study), headers={"User-Agent": "record-check/1.0"}), timeout=120) as r:
        return json.load(r)["studies"]["OSD-%s" % study]["study_files"]


def r4_001():
    files = [("927", "GLDS-755_scRNA-Seq_SRX28491902_R1_raw.fastq.gz", "OSD-927 GSM8947894 ground HC_LAR_19, myeloid cerebellum"),
             ("927", "GLDS-755_scRNA-Seq_SRX28491903_R1_raw.fastq.gz", "OSD-927 GSM8947895 ground HC_LAR_10, myeloid cerebellum"),
             ("927", "GLDS-755_scRNA-Seq_SRX28491904_R1_raw.fastq.gz", "OSD-927 GSM8947896 ground HC_LAR_20, myeloid cerebellum"),
             ("927", "GLDS-755_scRNA-Seq_SRX28491905_R1_raw.fastq.gz", "OSD-927 GSM8947897 flown FL_LAR_09, myeloid cerebellum"),
             ("929", "GLDS-757_scRNA-Seq_SRX28491814_R1_raw.fastq.gz", "OSD-929 GSM8947909 ground HC_LAR_09, myeloid hippocampus"),
             ("929", "GLDS-757_scRNA-Seq_SRX28491815_R1_raw.fastq.gz", "OSD-929 GSM8947910 ground HC_LAR_19, myeloid hippocampus"),
             ("929", "GLDS-757_scRNA-Seq_SRX28491816_R1_raw.fastq.gz", "OSD-929 GSM8947911 ground HC_LAR_10, myeloid hippocampus"),
             ("929", "GLDS-757_scRNA-Seq_SRX28491849_R1_raw.fastq.gz", "OSD-929 GSM8947912 ground HC_LAR_20, myeloid hippocampus"),
             ("929", "GLDS-757_scRNA-Seq_SRX28491850_R1_raw.fastq.gz", "OSD-929 GSM8947913 flown FL_LAR_09, myeloid hippocampus")]
    top = {}
    for study, name, label in files:
        seqs, first = reads(fetch(study, name, 30 * 1024 * 1024))
        count = collections.Counter(s[:16] for s in seqs if len(s) >= 26)
        top[label] = {b for b, _ in count.most_common(2000)}
        print("R4-001  %-58s %8d reads; first read %s" % (label, len(seqs), first[:44]))
    print("R4-001  cell barcodes shared among the 2,000 most frequent of each file:")
    pairs = sorted(((len(top[a] & top[b]), a, b) for a, b in itertools.combinations(top, 2)), reverse=True)
    for n, a, b in pairs[:5]:
        print("R4-001    %5d   %s  |  %s" % (n, a, b))
    print("R4-001  pairs above 1,000: %d of %d; largest of the others: %d" % (sum(n > 1000 for n, _, _ in pairs), len(pairs), max(n for n, _, _ in pairs if n <= 1000)))


def r4_002():
    head = {}
    for study in ("481", "483"):
        for f in file_list(study):
            name = f["file_name"]
            if name.endswith("fastq.gz"):
                seqs, first = reads(fetch(study, name, 256 * 1024))
                head[(study, name)] = (hashlib.sha1(b"|".join(seqs[:400])).hexdigest(), first.split()[1] if len(first.split()) > 1 else first, f["file_size"], seqs)
    groups = collections.defaultdict(list)
    for key, value in head.items():
        groups[value[0]].append((key, value))
    print("R4-002  files read: OSD-481 %d, OSD-483 %d" % (sum(k[0] == "481" for k in head), sum(k[0] == "483" for k in head)))
    pairs_found = 0
    for members in groups.values():
        if {k[0] for k, _ in members} == {"481", "483"}:
            pairs_found += 1
            (ka, va), (kb, vb) = sorted(members)[:2]
            n = min(len(va[3]), len(vb[3]))
            same = sum(x == y for x, y in zip(va[3][:n], vb[3][:n]))
            print("R4-002  %d of the first %d reads identical: " % (same, n) + "  ==  ".join("OSD-%s %s (%d bytes, first read at %s)" % (k[0], k[1], v[2], v[1]) for k, v in sorted(members)))
    alone = [k[1] for members in groups.values() if len(members) == 1 for k, _ in members if k[0] == "481"]
    print("R4-002  pairs found: %d; files of OSD-481 without a counterpart in OSD-483: %s" % (pairs_found, alone or "none"))


if __name__ == "__main__":
    which = sys.argv[1:] or ["R4-001", "R4-002"]
    if "R4-002" in which:
        r4_002()
    if "R4-001" in which:
        r4_001()
