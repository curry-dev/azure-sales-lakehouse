# Azure Sales Lakehouse

![Azure](https://img.shields.io/badge/Azure-0078D4) ![Databricks](https://img.shields.io/badge/Databricks-FF3621?logo=databricks&logoColor=white) ![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white) ![Delta Lake](https://img.shields.io/badge/Delta_Lake-00ADD8)

I wanted to explore how a sales warehouse handles new files and changes to customer and product records. I used Parquet files for orders, customers, products and regions, with separate initial and follow-up files for three of those entities.

## Architecture

```mermaid
flowchart TD
 A[Source Parquet] --> B[Auto Loader / Bronze Parquet]
 B --> C[PySpark / Silver Delta]
 C --> D[Customer dimension / SCD 1]
 C -.-> E[Product history / SCD 2 design]
 D -.-> F[Order fact design]
 E -.-> F
 F -.-> G[Power BI reporting design]
```

I use a parameterized ingestion notebook so each entity has its own checkpoint. In Silver, I convert order dates, compare ranking functions, derive customer email domains and names, and calculate product discounts. The customer dimension example uses a deterministic surrogate key and Delta MERGE to keep the current customer record. I chose a full Silver rebuild for simplicity; resolving multiple versions of a business key requires an explicit ordering rule.

## Run the project

See [setup](docs/setup.md) for storage, Unity Catalog and job configuration. The seven original Parquet files are in `data/`. The notebooks are a reconstructed implementation and have not been executed on a live workspace. Product SCD Type 2, the order fact and reporting are [design components](docs/scd2.md), not completed deployments.

## Tutorial

[Azure sales project walkthrough](https://www.youtube.com/watch?v=4uKRzDf0zIc)
