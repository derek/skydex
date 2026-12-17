"""Recount the audit's headline numbers from candidate_status.csv (standard library only)."""
import csv, collections, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "candidate_status.csv"))))
cand = [r for r in rows if r["role"] == "candidate"]
print("published candidates audited:", len(cand))
for k, v in sorted(collections.Counter(r["status"] for r in cand).items()):
    print(f"  {k}: {v}")
for r in cand:
    if r["status"] in ("ruled out", "weakened", "still standing"):
        print(f"{r['name']:24s} {r['status']:15s} {r['notes'] or r['proper_motion']}")
