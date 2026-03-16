GRANT USE CATALOG ON CATALOG lakeflow_lab TO data_engineers;
GRANT USE SCHEMA ON SCHEMA lakeflow_lab.bronze TO data_engineers;
GRANT USE SCHEMA ON SCHEMA lakeflow_lab.silver TO data_engineers;
GRANT USE SCHEMA ON SCHEMA lakeflow_lab.gold TO data_engineers;

GRANT USE CATALOG ON CATALOG lakeflow_lab TO data_analysts;
GRANT USE SCHEMA ON SCHEMA lakeflow_lab.gold TO data_analysts;

-- Run after tables exist
GRANT SELECT ON TABLE lakeflow_lab.gold.daily_revenue_gold TO data_analysts;
GRANT SELECT ON TABLE lakeflow_lab.gold.mv_daily_revenue TO data_analysts;
GRANT SELECT ON TABLE lakeflow_lab.gold.cdc_employees_scd1 TO data_analysts;
GRANT SELECT ON TABLE lakeflow_lab.gold.cdc_employees_scd2 TO data_analysts;
