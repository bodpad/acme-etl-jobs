"""Sums order totals per country from an exported CSV."""
import csv
from collections import defaultdict


def rollup(csv_path):
    totals = defaultdict(int)
    with open(csv_path, newline="") as f:
        for row in csv.DictReader(f):
            totals[row["country"]] += int(row["total_cents"])
    return dict(totals)
