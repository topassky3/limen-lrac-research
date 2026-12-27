"""Audit the arithmetic of two published Track 2 score rows, not codec inference."""
import csv
from decimal import Decimal
from pathlib import Path

path = Path(__file__).with_name("results.csv")
with path.open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source))
by_team = {row["team"]: row for row in rows}
if len(rows) != 2 or set(by_team) != {"juan1orozco", "lrac-baseline"}:
    raise ValueError("Expected exactly the two documented teams")
entry = by_team["juan1orozco"]
baseline = by_team["lrac-baseline"]
if (entry["track"], baseline["track"]) != ("2", "2"):
    raise ValueError("Comparison must use Track 2")
if (int(entry["published_rank"]), int(baseline["published_rank"])) != (10, 11):
    raise ValueError("Unexpected transcribed ranks")
difference = Decimal(entry["final_score"]) - Decimal(baseline["final_score"])
if difference != Decimal("0.56"):
    raise ValueError("Score comparison does not match the documented result")
print(f"PASS: Track 2; score difference = {difference:+.2f} points")
print("Scope: arithmetic on published rows; not a rerun of the challenge.")
