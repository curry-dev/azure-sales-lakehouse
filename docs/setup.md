# Setup

1. Create ADLS Gen2 containers `source`, `bronze`, `silver`, `gold` and a Databricks workspace with Unity Catalog.
2. Create an Azure Databricks access connector, grant its managed identity Storage Blob Data Contributor on the required containers, and configure storage credentials and external locations. Grant only the required catalog privileges.
3. Create `sales_catalog` and its `bronze`, `silver` and `gold` schemas.
4. Upload the first Parquet files to their matching entity folders in `source`. Run the parameter notebook and a For Each job task invoking the Bronze notebook with `file_name` and `storage_account`. Run Silver after all Bronze tasks finish, then the customer dimension notebook.
5. Upload the second files to the same source folders with distinct filenames and rerun. Keep checkpoints intact. Silver is a full rebuild, not an incremental merge; resolve repeated business keys using a reliable source sequence before building dimensions.
6. Product history and fact loading are described in [scd2.md](scd2.md). Power BI is a planned reporting destination.

Use job compute that supports Auto Loader and Unity Catalog. No account keys are needed in notebooks.
