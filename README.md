# E-commerce Data Engineering & Analytics Pipeline

Local, reproducible portfolio project using Python, Pandas, SQL (SQLite), PySpark and Docker. Included synthetic e-commerce data is validated, transformed, loaded into a small analytical warehouse and queried for business KPIs.

## Quick start (Python 3.10–3.11 recommended)
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/run_pipeline.py
```
Outputs appear in `output/`: curated CSV files, `ecommerce_warehouse.db`, and KPI CSVs.

Run SQL examples: `python src/run_sql_analytics.py`.
Optional Spark demo (requires Java 11/17): `pip install -r requirements-spark.txt` then `python src/spark_transform.py`.

Docker: `docker build -t ecommerce-analytics .` then `docker run --rm -v "${PWD}/output:/app/output" ecommerce-analytics`.

## Architecture
CSV sources → Pandas quality checks and enrichment → curated files → SQLite analytical warehouse → SQL KPI analysis. The optional PySpark job performs distributed-style category aggregation.

## Azure extension
This package runs locally and does not provision Azure resources. For a real Azure deployment, create ADLS Gen2, upload raw files to a bronze path, use Azure Data Factory/Airflow for orchestration, run transformations in Azure Databricks, and publish curated tables to Azure SQL or Synapse. Use managed identity/Key Vault; never commit credentials.

## Data and portfolio integrity
All included records are synthetic. Run the project, inspect the results, add your own findings/screenshots, and understand the code before publishing or listing it on a resume. Do not claim cloud deployment unless you deploy and test it.
