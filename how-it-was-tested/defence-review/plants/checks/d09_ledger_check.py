"""D3 check 09: ledger.csv parses, one row per claim, seven fields each; verdict counts."""
import csv, collections
rows = list(csv.reader(open("how-it-was-tested/defence-review/plants/ledger.csv")))
print("header:", rows[0]); print("rows:", len(rows) - 1, "field counts:", collections.Counter(len(r) for r in rows))
c = collections.Counter(r[5].split(" (")[0] for r in rows[1:])
print(dict(c))
