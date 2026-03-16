# Lab 9 — CDC with History (SCD Type 2)

Use same CDC feed; create pipeline from `pipelines/cdc/pipeline_scd2.json`.

Validate: 
```sql
SELECT employee_id, country, __START_AT, __END_AT
FROM lakeflow_lab.gold.cdc_employees_scd2
ORDER BY employee_id, __START_AT;
```
Expect multiple versions per key.
