# Databricks notebook source
dbutils.widgets.text("storage_account", "")
dbutils.widgets.text("catalog", "sales_catalog")
account = dbutils.widgets.get("storage_account")
catalog = dbutils.widgets.get("catalog")
assert account

def path(layer, entity):
    return f"abfss://{layer}@{account}.dfs.core.windows.net/{entity}"
from pyspark.sql import functions as F
from delta.tables import DeltaTable
name = f"{catalog}.gold.dimcustomers"
df = spark.table(f"{catalog}.silver.customers_silver")
# Fail rather than choose an arbitrary version of a customer.
assert not df.groupBy("customer_id").count().filter("count > 1 OR customer_id IS NULL").take(1), "Resolve customer versions first"
df = df.withColumn("DimCustomerKey", F.sha2(F.col("customer_id").cast("string"), 256)).withColumn("create_date", F.current_timestamp()).withColumn("update_date", F.current_timestamp())
if spark.catalog.tableExists(name):
    updates = {c: f"src.`{c}`" for c in df.columns if c not in ("DimCustomerKey", "create_date")}
    DeltaTable.forName(spark, name).alias("trg").merge(df.alias("src"), "trg.customer_id = src.customer_id").whenMatchedUpdate(set=updates).whenNotMatchedInsertAll().execute()
else:
    df.write.format("delta").option("path", path("gold", "dimcustomers")).saveAsTable(name)
