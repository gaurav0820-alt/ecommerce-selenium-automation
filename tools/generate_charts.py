"""Rebuilds docs/charts/*.png from the current test suite (nothing is executed).

    python tools/generate_charts.py
"""
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)

from chart_style import hbar  # noqa: E402
from collect_inventory import collect  # noqa: E402

items = collect()
out = ROOT / "docs" / "charts"
out.mkdir(parents=True, exist_ok=True)

by_feature = Counter(i["feature"] for i in items)
hbar(out / "tests_by_feature.png", list(by_feature), list(by_feature.values()),
     "Automated tests by feature", f"{len(items)} PyTest test cases in the suite")

names = {"smoke": "Smoke", "regression": "Regression", "e2e": "End-to-end", "api": "API"}
by_tag = Counter(m for i in items for m in i["markers"])
hbar(out / "tests_by_suite.png", [names[k] for k in by_tag], list(by_tag.values()),
     "Tests per suite tag", "Run a suite with: pytest -m <tag>  (a test can have more than one tag)")

json.dump({"total": len(items), "by_feature": by_feature, "by_tag": by_tag},
          open(out / "inventory.json", "w"), indent=2)
print(f"{len(items)} tests -> charts written to {out}")
