# Lab 8 — CDC Fundamentals (AUTO CDC, SCD Type 1)

Upload `datasets/cdc/employees_cdc.csv` to `raw/cdc/`.

Create pipeline from `pipelines/cdc/pipeline_scd1.json` and run.

Validate: 
```sql
SELECT * FROM lakeflow_lab.gold.cdc_employees_scd1 ORDER BY employee_id;
```
Expect latest state per key (SCD1) and deletes applied.
