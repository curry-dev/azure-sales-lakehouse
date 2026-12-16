# Product history (SCD Type 2 design)

I planned to use Delta Live Tables (now Lakeflow Spark Declarative Pipelines) to track product changes. The source needs a reliable change sequence, such as a source modification timestamp or ordered batch ID. Product ID is the business key, not a change sequence. The Silver overwrite in this version is not an append-only CDC feed. Before enabling AUTO CDC, I would publish ordered change events or use snapshot CDC, validate product IDs and names, and test historical fact joins against the effective intervals. The original DLT sketch is not deployable as written.

For the order fact, I would join orders to customer and product dimensions and merge at the validated order grain. A Type 2 product join must use the order timestamp and the dimension validity interval. I would also validate missing dimension keys and duplicate order keys before merging. This part is a design, not a tested implementation.
