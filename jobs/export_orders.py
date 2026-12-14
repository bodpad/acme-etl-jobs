"""Exports one day's orders to out/orders-<date>.csv."""
import argparse
import csv
import os

import requests

from jobs.config import ORDERS_API, OUT_DIR, PAGE_SIZE

FIELDS = ["id", "customer_id", "country", "total_cents", "created_at"]


def fetch_orders(day):
    page = 1
    while True:
        r = requests.get(f"{ORDERS_API}/orders", params={"date": day, "page": page, "size": PAGE_SIZE}, timeout=30)
        r.raise_for_status()
        rows = r.json()["orders"]
        if not rows:
            return
        yield from rows
        page += 1


def export(day):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, f"orders-{day}.csv")
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for row in fetch_orders(day):
            w.writerow(row)
    return path


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--date", required=True)
    print(export(p.parse_args().date))
