-- TEMPLATE: Create a Unity Catalog storage credential for Azure.
-- Replace placeholders to match your org.

-- Managed identity example
-- CREATE STORAGE CREDENTIAL <credential_name>
-- WITH AZURE_MANAGED_IDENTITY '<managed-identity-client-id>';

-- Service principal example
-- CREATE STORAGE CREDENTIAL <credential_name>
-- WITH AZURE_SERVICE_PRINCIPAL (
--   client_id = '<app-id>',
--   tenant_id = '<tenant-id>',
--   client_secret = '<secret>'
-- );
