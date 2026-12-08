# Turns the results file of a run into a short table.
#
#   python summary.py reports/results.xml
#
# The pipeline adds the output to the run's summary page.

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

results = Path(sys.argv[1])
if not results.exists():
    print("No results file: the tests did not run.")
    sys.exit(0)

cases = list(ET.parse(results).getroot().iter("testcase"))
failed = [c for c in cases if c.find("failure") is not None or c.find("error") is not None]
skipped = [c for c in cases if c.find("skipped") is not None]
passed = len(cases) - len(failed) - len(skipped)

print("## Test results")
print()
print("| Passed | Failed | Skipped or expected to fail |")
print("|---|---|---|")
print(f"| {passed} | {len(failed)} | {len(skipped)} |")

for title, group, tags in (("Failed", failed, ("failure", "error")),
                           ("Skipped or expected to fail", skipped, ("skipped",))):
    if not group:
        continue
    print()
    print(f"### {title}")
    print()
    for case in group:
        node = next(case.find(tag) for tag in tags if case.find(tag) is not None)
        message = (node.get("message") or "").strip().splitlines()
        first = message[0][:150].replace("<", "&lt;") if message else ""
        print(f"- `{case.get('name')}`: {first}")
