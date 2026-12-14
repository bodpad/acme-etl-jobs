# acme-etl-jobs

Nightly batch jobs for Acme Widgets.

* `jobs/export_orders.py` — exports yesterday's orders from the orders API to a CSV in the reports bucket.
* `jobs/revenue_rollup.py` — daily revenue per country.

```
pip install -r requirements.txt
python -m jobs.export_orders --date 2026-12-01
pytest
```
