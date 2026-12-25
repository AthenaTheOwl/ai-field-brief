"""Recount the displayed comparisons in Luyten et al., arXiv:2612.28759v1, Table 2."""

import csv
from pathlib import Path


TABLE = Path(__file__).resolve().parents[1] / "briefs/2026-W51/evidence/table-2.csv"


def main():
    with TABLE.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    print("Design | paired | missing | team above starting | team above tuned | interval above / spans zero / below")
    for label, subset in (
        ("survey", [r for r in rows if r["design"] == "survey"]),
        ("hand", [r for r in rows if r["design"] == "hand"]),
        ("combined", rows),
    ):
        paired = [r for r in subset if r["multi"]]
        above_start = sum(float(r["multi"]) > float(r["base_single"]) for r in paired)
        above_tuned = sum(float(r["multi"]) > float(r["tuned_single"]) for r in paired)
        positive = sum(float(r["interval_low"]) > 0 for r in paired)
        negative = sum(float(r["interval_high"]) < 0 for r in paired)
        spans_zero = len(paired) - positive - negative
        print(f"{label} | {len(paired)} | {len(subset) - len(paired)} | {above_start} | {above_tuned} | "
              f"{positive} / {spans_zero} / {negative}")


if __name__ == "__main__":
    main()
