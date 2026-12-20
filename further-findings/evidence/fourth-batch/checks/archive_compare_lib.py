import sys, os, re, csv, math, collections, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
import xml.etree.ElementTree as ET
GEO = ROOT + "/downloads"
SYN = {"flt":"flight","flight":"flight","spaceflight":"flight","fl":"flight","gc":"ground","ground":"ground","gnd":"ground","viv":"vivarium","vivarium":"vivarium","bsl":"baseline","baseline":"baseline",
       "ctrl":"control","control":"control","cont":"control","controls":"control","larva":"larva","larvae":"larva","instar":"larva","ug":"microgravity","microgravity":"microgravity","0g":"microgravity",
       "1g":"1g","wt":"wildtype","wild":"wildtype","ko":"knockout","knockout":"knockout","null":"knockout","male":"male","female":"female","m":"male","f":"female"}
STOP = {"rep","replicate","sample","samples","the","of","and","a","in","to","with","for","gsm","extract","group","not","applicable","na","nan","space","by","on","at","from","cell","cells","expression","data","rna","total","biological","tissue","whole"}
def toks(text):
    out = []
    text = re.sub(r"(?i)rep(licate)?[ _-]?\d+", " ", text)
    for t in re.split(r"[^A-Za-z0-9.]+", text.lower()):
        t = t.strip(".")
        if not t or t in STOP: continue
        if re.fullmatch(r"gsm\d+|sam\w+\d+|srr\d+|srx\d+|gse\d+|\d{5,}", t): continue
        out.append(SYN.get(t, t))
    return set(out)
def parse_geo(path):
    d = {}; cur = None
    for line in open(path, errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=")[1].strip(); d[cur] = []
        elif cur and line.startswith("!Sample_") and "=" in line:
            k, v = line[1:].split("=", 1)
            if k.strip() in ("Sample_title", "Sample_source_name_ch1", "Sample_characteristics_ch1", "Sample_description", "Sample_source_name_ch2", "Sample_characteristics_ch2"):
                d[cur].append(v.strip())
    return d
def parse_bs(path):
    d = {}
    try:
        root = ET.fromstring(open(path, "rb").read().decode("utf-8", "replace").replace("<?xml version=\"1.0\" encoding=\"UTF-8\" ?>", "").join(["<root>", "</root>"]))
    except Exception:
        txt = open(path, "rb").read().decode("utf-8", "replace")
        blocks = re.findall(r"<BioSample .*?</BioSample>", txt, flags=re.S)
        root = ET.fromstring("<root>" + "".join(blocks) + "</root>")
    for bs in root.iter("BioSample"):
        acc = bs.get("accession")
        vals = []
        t = bs.find(".//Title")
        if t is not None and t.text: vals.append(t.text)
        for a in bs.iter("Attribute"):
            if a.text: vals.append((a.get("attribute_name") or "") + ": " + a.text)
        d[acc] = vals
    return d
def cos(a, b, idf):
    if not a or not b: return 0.0
    num = sum(idf.get(t, 1.0) ** 2 for t in a & b)
    na = math.sqrt(sum(idf.get(t, 1.0) ** 2 for t in a)); nb = math.sqrt(sum(idf.get(t, 1.0) ** 2 for t in b))
    return num / (na * nb) if na and nb else 0.0
