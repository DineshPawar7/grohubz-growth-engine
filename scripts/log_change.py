#!/usr/bin/env python3
"""Append a structured entry to memory/optimization-log.md (never rewrites history).
Usage: python scripts/log_change.py --page /pricing --problem "..." --change "..." --reason "..." --expected "..." --validation "lint ok, build ok" [--risk Low] [--verify-on 2027-01-05]
"""
import argparse, datetime, os
ap=argparse.ArgumentParser()
for k in ["page","problem","change","reason","expected","validation"]: ap.add_argument("--"+k,required=True)
ap.add_argument("--risk",default="Low"); ap.add_argument("--verify-on",default="")
a=ap.parse_args()
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path=os.path.join(root,"memory","optimization-log.md")
v=a.verify_on or (datetime.date.today()+datetime.timedelta(days=21)).isoformat()
entry=f"""
## {datetime.date.today().isoformat()} — {a.page}
- **Problem identified:** {a.problem}
- **Change made:** {a.change}
- **Reason:** {a.reason}
- **Expected outcome:** {a.expected}
- **Validation status:** {a.validation}
- **Risk / approval:** {a.risk}
- **Verify in GSC on:** {v} — **Outcome (verified):** pending
"""
with open(path,"a",encoding="utf-8") as f: f.write(entry)
print("Logged to",path)
