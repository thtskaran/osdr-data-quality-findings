"""Check that the answer files parse with 9 columns per row and tally verdicts."""
import csv

Q = "blind-check/answers/plant"
for b in ["P1", "P2"]:
    with open(f"{Q}/answers_{b}.csv", newline="") as fh:
        rows = list(csv.reader(fh))
    hdr, body = rows[0], rows[1:]
    bad = [r[0] for r in body if len(r) != len(hdr)]
    print(b, "rows", len(body), "bad column counts", bad)
    tally = {}
    for r in body:
        tally[r[1]] = tally.get(r[1], 0) + 1
        if r[1] == "DISCREPANCY":
            print(f"  {r[0]} tier={r[5]} side={r[3]} conf={r[6]}")
        else:
            print(f"  {r[0]} {r[1]} conf={r[6]}")
    print(" ", tally)
    ids = [r[0] for r in body]
    print("  ids:", ids, "dupes:", len(ids) - len(set(ids)))
