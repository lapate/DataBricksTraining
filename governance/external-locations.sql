CREATE EXTERNAL LOCATION IF NOT EXISTS adls_raw
URL 'abfss://raw@<storage-account>.dfs.core.windows.net/'
WITH (STORAGE CREDENTIAL <credential_name>);

GRANT READ FILES, WRITE FILES ON EXTERNAL LOCATION adls_raw TO `account users`;
