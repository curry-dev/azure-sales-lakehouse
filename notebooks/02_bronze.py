# Databricks notebook source
dbutils.widgets.text("storage_account", "")
dbutils.widgets.text("catalog", "sales_catalog")
account = dbutils.widgets.get("storage_account")
catalog = dbutils.widgets.get("catalog")
assert account

def path(layer, entity):
    return f"abfss://{layer}@{account}.dfs.core.windows.net/{entity}"
dbutils.widgets.text("file_name", "orders")
entity = dbutils.widgets.get("file_name")
assert entity in ("orders", "customers", "products", "regions")
checkpoint = path("bronze", f"_checkpoints/{entity}")
query = (spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "parquet")
    .option("cloudFiles.schemaLocation", checkpoint + "/schema")
    .load(path("source", entity))
    .writeStream.format("parquet").outputMode("append")
    .option("checkpointLocation", checkpoint + "/stream")
    .trigger(availableNow=True).start(path("bronze", entity)))
query.awaitTermination()
