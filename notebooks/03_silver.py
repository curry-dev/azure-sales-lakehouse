# Databricks notebook source
dbutils.widgets.text("storage_account", "")
dbutils.widgets.text("catalog", "sales_catalog")
account = dbutils.widgets.get("storage_account")
catalog = dbutils.widgets.get("catalog")
assert account

def path(layer, entity):
    return f"abfss://{layer}@{account}.dfs.core.windows.net/{entity}"
from pyspark.sql import functions as F, Window
for entity in ("orders", "customers", "products", "regions"):
    df = spark.read.parquet(path("bronze", entity)).drop("_rescued_data")
    if entity == "orders":
        df = df.withColumn("order_date", F.to_timestamp("order_date")).withColumn("year", F.year("order_date"))
        w = Window.partitionBy("year").orderBy(F.desc("total_amount"))
        df = df.withColumn("flag", F.dense_rank().over(w)).withColumn("rank_flag", F.rank().over(w)).withColumn("row_flag", F.row_number().over(w))
    elif entity == "customers":
        df = df.withColumn("domains", F.split("email", "@").getItem(1)).withColumn("full_name", F.concat_ws(" ", "first_name", "last_name")).drop("first_name", "last_name")
    elif entity == "products":
        df = df.withColumn("discounted_price", F.col("price") * 0.9).withColumn("brand_upper", F.upper("brand"))
    df.write.format("delta").mode("overwrite").option("overwriteSchema", "true").save(path("silver", entity))
    spark.sql(f"CREATE TABLE IF NOT EXISTS {catalog}.silver.{entity}_silver USING DELTA LOCATION '{path('silver', entity)}'")
