import csv
import re
import sys
from collections import defaultdict

FIELDS = ["event_id", "asset", "service", "severity", "event_type", "decision"]
src = sys.argv[1]
dst = sys.argv[2]

# PART 1: read the file
with open(src, newline="") as f:
    reader = csv.DictReader(f)
    header = reader.fieldnames
    rows = list(reader)

if header != FIELDS:
    print("INPUT REJECTED: unexpected header", header)
    sys.exit(1)
if len(rows) == 0:
    print("INPUT REJECTED: No data rows in input")
    sys.exit(1)

# PART 2: validate
errors = []
seen = set()
for n, row in enumerate(rows, start=2):
    for field in FIELDS:
        if not (row[field] or "").strip():
            errors.append(f"line {n}: empty '{field}'")
    if row["event_id"] in seen:
        errors.append(f"line {n}: duplicate event_id {row['event_id']}")
    seen.add(row["event_id"])
    if (row["asset"] or "").strip() and not re.match(r"^LAB-\d{2}$", row["asset"]):
        errors.append(f"line {n}: asset '{row['asset']}' not in LAB-NN format")

if errors:
    print("VALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

# PART 3: group events by asset
groups = defaultdict(list)
for row in rows:
    groups[row["asset"]].append(row)

# PART 4: write the register
with open(dst, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["asset_id", "owner", "event_count"])
    for asset in sorted(groups):
        w.writerow([asset, "NOT_SUPPLIED", len(groups[asset])])

print(f"OK: {len(rows)} events -> {len(groups)} assets written to {dst}")
