#!/usr/bin/env python3
"""Summary of a room's runs: for each condition, the mean and the range of every
measure, its ratio to the first condition, and the price of each kind of token
fitted (least squares) to what the runs cost.

    python3 tools/summarise.py rooms/reading/experiment/runs.csv

The csv has a `condition` column, `cost_usd`, `right`, `asked`, and the token
columns below. Standard library only.
"""
import csv
import sys
from statistics import mean

TOKENS = ["written_1h", "written_5m", "read", "output"]


def fit(rows, kinds):
    """Prices p with sum(tokens * p) closest to the costs."""
    n = len(kinds)
    a = [[sum(r[i] * r[j] for r in rows) for j in kinds] + [sum(r[i] * r["cost_usd"] for r in rows)] for i in kinds]
    for i in range(n):
        pivot = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[pivot] = a[pivot], a[i]
        for k in range(n):
            if k != i:
                times = a[k][i] / a[i][i]
                a[k] = [x - times * y for x, y in zip(a[k], a[i])]
    return {kind: a[i][n] / a[i][i] for i, kind in enumerate(kinds)}


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = [{k: v if k in ("run", "condition") else float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    conditions = list(dict.fromkeys(r["condition"] for r in rows))
    of = {c: [r for r in rows if r["condition"] == c] for c in conditions}
    measures = [k for k in rows[0] if k not in ("run", "condition", "right", "asked")]
    print("| measure | " + " | ".join(f"{c} ({len(of[c])} runs)" for c in conditions) + " |")
    print("|---" * (len(conditions) + 1) + "|")
    for m in measures:
        digits = 4 if m == "cost_usd" else 1 if m in ("turns", "seconds") else 0
        cells, first = [], mean(r[m] for r in of[conditions[0]])
        for c in conditions:
            v = [r[m] for r in of[c]]
            ratio = f", x{mean(v) / first:.2f}" if first else ""
            cells.append(f"{mean(v):,.{digits}f} ({min(v):,.{digits}f} to {max(v):,.{digits}f}){ratio}")
        print(f"| {m} | " + " | ".join(cells) + " |")
    print("| right answers | " + " | ".join(
        f"{sum(r['right'] for r in of[c]):.0f} of {sum(r['asked'] for r in of[c]):.0f}" for c in conditions) + " |")
    kinds = [k for k in TOKENS if any(r.get(k) for r in rows)]
    price = fit(rows, kinds)
    off = max(abs(sum(r[k] * price[k] for k in kinds) - r["cost_usd"]) for r in rows)
    print("\nFitted prices, US$ per million tokens: " + ", ".join(f"{k} {price[k] * 1e6:.2f}" for k in kinds)
          + f". The worst run is off by US$ {off:.5f}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
