"""TP06-TP08: publication links in OSDR's live metadata (fetched 19 Dec 2026) for the studies concerned,
and which of the three papers (PMC7064724, PMC10800490, PMC7076552) each study lists."""
import json
import os

L = "downloads/"
papers = {"PMC7064724 (Califar 2020)": ("32194611", "10.3389/fpls.2020.00239"),
          "PMC10800490 (Land 2023)": ("38259952", "10.3389/fpls.2023.1308713"),
          "PMC7076552 (TOAST 2020)": ("32265943", "10.3389/fpls.2020.00147"),
          "PMC5491145 (Paul 2017, CARA)": ("28662188", "10.1371/journal.pone.0180186")}
for n in [8, 17, 37, 38, 44, 120, 144, 147, 193, 205, 208, 218, 219, 223, 281, 437]:
    p = L + "meta_%d.json" % n
    if not os.path.exists(p):
        print("OSD-%d: not fetched" % n)
        continue
    st = json.load(open(p))["study"]["OSD-%d" % n]["studies"][0]
    pubs = st.get("publications", [])
    listed = [k for k, (pm, doi) in papers.items()
              if any(x.get("pubMedID", "") == pm or (x.get("doi", "") or "").lower() == doi for x in pubs)]
    print("OSD-%-4d publications: %-60s | lists: %s" % (
        n, "; ".join("PMID %s DOI %s" % (x.get("pubMedID", "") or "-", x.get("doi", "") or "-") for x in pubs) or "none",
        ", ".join(listed) or "none of the four"))
