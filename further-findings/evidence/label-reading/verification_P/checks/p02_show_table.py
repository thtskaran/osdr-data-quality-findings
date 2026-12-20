"""Print selected columns of a side-by-side table (label-reading/tables/OSD-<n>.csv), one row per line.
python3 p02_show_table.py <table.csv> <col1> [col2 ...]   (column names exact; 'ALLNASA' = all NASA columns)"""
import csv, sys

path = sys.argv[1]
cols = sys.argv[2:]
with open(path, newline="") as fh:
    r = csv.DictReader(fh)
    header = r.fieldnames
    if cols == ["HEADER"]:
        print("\n".join(header))
        sys.exit()
    for row in r:
        print(" | ".join(f"{row.get(c, '')}" for c in cols))
