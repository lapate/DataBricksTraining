# Lab 7 (Advanced) — Materialized Views + Expectations + Aggregations

Upload `datasets/advanced/*` to `raw/advanced/` and run advanced MV pipeline.

Validate: 
```sql
SELECT * FROM lakeflow_lab.gold.mv_daily_revenue ORDER BY order_date, country;
```

Rerun exercise: overwrite one source file and rerun pipeline; validate results reflect current source state.
Optional hard reset: `cleanup/reset_advanced.sql`.
