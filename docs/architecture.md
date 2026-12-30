# Architecture
1. Source: synthetic CSV exports for orders, customers, products and payments.
2. Pandas: key checks, duplicate removal, date/quantity validation, joins and derived measures.
3. Curated: fact and dimension CSV outputs.
4. Warehouse: SQLite tables provide a zero-setup local analytical warehouse.
5. SQL: monthly revenue, category profitability and top-customer analyses.
6. Spark: optional local PySpark category aggregation.
7. Azure production extension: ADLS Gen2 + Data Factory/Airflow + Databricks + Azure SQL/Synapse. Cloud resources are not provisioned by this local project.
