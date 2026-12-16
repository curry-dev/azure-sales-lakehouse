# Databricks notebook source
dbutils.jobs.taskValues.set("output_datasets", [{"file_name": x} for x in ["orders", "customers", "products", "regions"]])
