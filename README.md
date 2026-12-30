# E-Commerce Data Engineering Pipeline & Power BI Dashboard

An end-to-end e-commerce data engineering project that processes raw business data, transforms it into analytics-ready datasets, stores structured data in a SQLite warehouse, and presents business insights through an interactive Power BI dashboard.

## Project Overview

This project demonstrates a local data engineering workflow, from raw data ingestion to data transformation, SQL analytics, and business intelligence reporting.

The pipeline processes synthetic e-commerce data containing customer, product, order, and payment information.

### Key Features

- Raw data ingestion using Python and Pandas.
- Data cleaning and transformation.
- Fact and dimension table creation.
- SQL-based business analytics.
- SQLite data warehouse.
- PySpark-based category transformations.
- Interactive Power BI dashboard.
- Docker configuration for containerized execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data cleaning and transformation |
| PySpark | Distributed data processing |
| SQL | Business analytics |
| SQLite | Analytical data warehouse |
| Power BI | Interactive dashboard |
| Docker | Containerization |
| Git & GitHub | Version control |

## Architecture

```text
          RAW DATA
              |
              v
     Python Data Pipeline
              |
              v
    Data Cleaning & Validation
              |
              v
     Transformation Layer
              |
              v
      Fact & Dimension Tables
              |
              v
       SQLite Data Warehouse
              |
        +-----+------+
        |            |
        v            v
    SQL Analytics  PySpark
        |            |
        +-----+------+
              |
              v
       Power BI Dashboard
              |
              v
       Business Insights
```

## Project Structure

```text
01_ecommerce_data_engineering_pipeline/
│
├── data/
│   └── raw/
│       ├── customers.csv
│       ├── orders.csv
│       ├── payments.csv
│       └── products.csv
│
├── docs/
│   └── architecture.md
│
├── output/
│   ├── fact_orders.csv
│   ├── dim_customers.csv
│   ├── dim_products.csv
│   ├── payments_clean.csv
│   ├── monthly_kpis.csv
│   ├── category_kpis.csv
│   ├── top_customers.csv
│   └── ecommerce_warehouse.db
│
├── sql/
│   └── analytics.sql
│
├── src/
│   ├── run_pipeline.py
│   ├── run_sql_analytics.py
│   └── spark_transform.py
│
├── Ecommerce_Sales_Analytics_Dashboard.pbix
├── Dockerfile
├── requirements.txt
├── requirements-spark.txt
├── .gitignore
└── README.md
```

## Pipeline Execution

### 1. Clone the repository

```bash
git clone https://github.com/aryan4505/ecommerce-data-engineering-powerbi.git
cd ecommerce-data-engineering-powerbi
```

### 2. Create a virtual environment

```bash
py -3.11 -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the data engineering pipeline

```bash
python src/run_pipeline.py
```

The pipeline generates cleaned datasets, analytical outputs, and a SQLite warehouse.

### 5. Run SQL analytics

```bash
python src/run_sql_analytics.py
```

### 6. Run PySpark transformations (optional)

Install the Spark dependencies:

```bash
python -m pip install -r requirements-spark.txt
```

Configure a compatible Java environment, then run:

```bash
python src/spark_transform.py
```

## Power BI Dashboard

The project includes an interactive Power BI dashboard for exploring e-commerce performance.

### Dashboard Preview

![E-Commerce Sales Analytics Dashboard](screenshots/ecommerce_dashboard.png)

### Dashboard Features

- Total Revenue
- Total Orders
- Total Profit
- Average Order Value
- Monthly Revenue Trend
- Revenue by Product Category
- Revenue vs Profit by Category
- Top 10 Customers by Revenue
- Revenue by City

### Interactive Filters

- Product Category
- Month
- City

Open `Ecommerce_Sales_Analytics_Dashboard.pbix` using Power BI Desktop.

## Business Insights

The dashboard enables analysis of:

- Monthly revenue trends and fluctuations.
- Revenue contribution by product category.
- Category-level profitability.
- Highest-revenue customers.
- Geographic revenue distribution.

The synthetic dataset also illustrates how a category can generate revenue while producing negative profit, highlighting the importance of profitability analysis.

## Data & Scope

- The project uses synthetic data created for demonstration and learning.
- It is designed to run locally on Windows.
- The current implementation includes Python, SQL, SQLite, PySpark transformations and Power BI reporting.
- Azure cloud deployment is not included in the current implementation.

## Future Enhancements

- Integrate Azure Data Lake Storage Gen2.
- Build cloud-based data ingestion using Azure Data Factory.
- Implement Delta Lake Bronze, Silver and Gold layers.
- Add automated pipeline scheduling using Apache Airflow.
- Integrate real-time ingestion using Apache Kafka.
- Deploy analytics workloads using Azure Databricks.

## Author

**Aryan Diwan**

GitHub: https://github.com/aryan4505

---

*This project was developed as a practical demonstration of data engineering, analytics engineering, SQL and business intelligence concepts.*