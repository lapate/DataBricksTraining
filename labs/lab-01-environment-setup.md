# Lab 1 — Environment Setup

Create RG, ADLS Gen2 (HNS enabled), Databricks Premium workspace, assign UC metastore, then create: 

```sql
CREATE CATALOG IF NOT EXISTS lakeflow_lab;
CREATE SCHEMA IF NOT EXISTS lakeflow_lab.bronze;
CREATE SCHEMA IF NOT EXISTS lakeflow_lab.silver;
CREATE SCHEMA IF NOT EXISTS lakeflow_lab.gold;
```
