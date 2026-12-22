# Walmart End-to-End Retail Data Engineering & BI Analytics

![Snowflake](https://img.shields.io/badge/Snowflake-Data_Warehouse-29B5E8)
![dbt](https://img.shields.io/badge/dbt-Transformation-FF694B)
![Python](https://img.shields.io/badge/Python-Analytics-3776AB)
![SQL](https://img.shields.io/badge/SQL-Data_Modeling-blue)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)

## Project Overview

An end-to-end retail data engineering and business
intelligence project that transforms raw Walmart retail
data into structured, analytics-ready dimensional models
and interactive business intelligence reports.

The pipeline integrates Snowflake, dbt, SQL, Python,
Pandas, and Plotly to implement data ingestion,
transformation, dimensional modeling, historical data
tracking, data quality validation, and visualization.

## Key Project Metrics

| Metric | Result |
|---|---:|
| Current fact records | 421,570 |
| dbt source tables | 3 |
| dbt transformation models | 7 |
| dbt data tests defined | 21 |
| dbt snapshots | 1 |
| SCD Type 1 dimensions | 2 |
| SCD Type 2 fact models | 1 |
| Interactive BI reports | 10 |
| Invalid current-version counts in SCD test | 0 |

## Business Objectives

- Analyze weekly and monthly retail sales performance.
- Identify top-performing stores and departments.
- Evaluate holiday and non-holiday sales patterns.
- Compare sales performance across store types.
- Explore relationships between sales and economic factors.
- Preserve historical changes in retail fact records.
- Ensure data quality and consistency.

## End-to-End Architecture

The platform follows a cloud-based ELT architecture built on Snowflake and dbt, integrating retail data ingestion, modular transformations, dimensional modeling, historical change tracking, automated data quality testing, and interactive business intelligence.

```mermaid
flowchart TD
    A["CSV Source Files"]
    B["Snowflake - RAW Layer"]
    C["dbt - Staging Models"]
    D["Intermediate Transformation"]
    E["Date Dimension - SCD Type 1"]
    F["Store Dimension - SCD Type 1"]
    G["dbt Snapshot - SCD Type 2"]
    H["Walmart Fact Table"]
    I["Python & Pandas Analytics"]
    J["Plotly Visualization"]
    K["10 Interactive HTML Reports"]
    Q["dbt Data Quality Tests"]

    A --> B --> C --> D
    D --> E
    D --> F
    D --> G
    G --> H
    E --> I
    F --> I
    H --> I
    I --> J --> K
    H -.-> Q

    classDef source fill:#4285F4,color:#fff,stroke:#174EA6
    classDef warehouse fill:#29B5E8,color:#000,stroke:#0078A8
    classDef transformation fill:#FF694B,color:#000,stroke:#CC4422
    classDef dimension fill:#8C4FFF,color:#fff,stroke:#6030B5
    classDef history fill:#FF9900,color:#000,stroke:#D97706
    classDef fact fill:#3F8624,color:#fff,stroke:#276419
    classDef analytics fill:#4053D6,color:#fff,stroke:#283A9E
    classDef dashboard fill:#FFD700,color:#000,stroke:#D4A900
    classDef quality fill:#00897B,color:#fff,stroke:#00695C

    class A source
    class B warehouse
    class C,D transformation
    class E,F dimension
    class G history
    class H fact
    class I,J analytics
    class K dashboard
    class Q quality
```

### Architectural Design

- **Data Ingestion:** Snowflake provides centralized storage for retail sales, store attributes, and economic indicators.
- **Data Transformation:** Modular dbt models standardize, integrate, and transform source datasets.
- **Dimensional Modeling:** Fact and dimension tables support multidimensional retail sales analysis.
- **Historical Tracking:** dbt snapshots preserve historical versions of sales records using SCD Type 2.
- **Data Quality:** Automated dbt tests validate data integrity and analytical models.
- **Analytics:** Python and Pandas support data aggregation and analytical processing.
- **Business Intelligence:** Plotly delivers ten interactive HTML reports for retail performance analysis.

For additional details, see the
[Architecture Documentation](docs/architecture.md).

## Technology Stack

| Technology | Application |
|---|---|
| Snowflake | Cloud data warehouse |
| SQL | Data ingestion and validation |
| dbt | ELT transformations and modeling |
| dbt Snapshots | Historical version tracking |
| Python | Analytics and report generation |
| Pandas | Data processing and aggregation |
| Plotly | Interactive data visualization |
| Git | Version control |
| GitHub | Project documentation |

## Data Sources

The project uses three CSV datasets:

| Dataset | Description |
|---|---|
| department.csv | Department-level weekly sales |
| fact.csv | Store-level economic and environmental data |
| stores.csv | Store attributes and characteristics |

Raw datasets are excluded from the repository.
Obtain the authorized source datasets before running
the ingestion process.

## Data Transformation

### Staging Models

- stg_department
- stg_fact
- stg_stores

The staging layer standardizes source data and prepares
it for downstream transformations.

### Intermediate Model

- int_walmart_sales

Integrates sales, store attributes, and economic
indicators into a unified dataset.

### Dimensional Models

- walmart_date_dim
- walmart_store_dim
- walmart_fact_table

### Snapshot

- walmart_fact_snapshot

## Dimensional Modeling

### Date Dimension — SCD Type 1

Maintains date attributes and holiday indicators.

Primary key:

- DATE_ID

### Store Dimension — SCD Type 1

Maintains store and department attributes, including
store type and store size.

Composite business key:

- STORE_ID
- DEPT_ID

### Fact Table — SCD Type 2

Maintains weekly retail sales and associated economic
indicators while supporting historical version tracking.

Business key:

- STORE_ID
- DEPT_ID
- DATE_ID

Key measures and attributes include:

- Weekly sales
- Store size
- Temperature
- Fuel price
- Consumer Price Index (CPI)
- Unemployment rate
- Promotional markdowns

## SCD Type 2 Validation

A controlled test was conducted in an isolated Snowflake
test schema to validate historical record tracking.

### Test Scenario

Weekly sales for the following business key were modified:

- Store ID: 1
- Department ID: 1
- Date ID: 20100205

| Version | Weekly Sales | Status |
|---|---:|---|
| Original | $24,924.50 | Historical |
| Updated | $30,000.00 | Current |

### Validation Results

| Metric | Result |
|---|---:|
| Original fact records | 421,570 |
| Test snapshot records | 421,571 |
| Current test records | 421,570 |
| Historical test records | 1 |
| Invalid current-version counts | 0 |

The test confirmed that the snapshot preserved the
original record and created a new current version.

The original production fact value remained unchanged.

## Data Quality

The project defines 21 dbt data tests and includes
SQL-based validation scripts.

Validation activities include:

- Record count reconciliation
- Business key validation
- Uniqueness checks
- Current record validation
- Historical record validation
- SCD Type 2 version tracking

## Business Intelligence Reports

Ten interactive HTML reports were generated using
Python, Pandas, and Plotly.

| Report | Output |
|---|---|
| Weekly Sales Trends | [Report](reports/01_weekly_sales.html) |
| Monthly Sales Trends | [Report](reports/02_monthly_sales.html) |
| Top Performing Stores | [Report](reports/03_top_stores.html) |
| Top Performing Departments | [Report](reports/04_top_departments.html) |
| Holiday Sales Analysis | [Report](reports/05_holiday_sales.html) |
| Store Type Sales | [Report](reports/06_store_type_sales.html) |
| Temperature and Sales | [Report](reports/07_temperature_sales.html) |
| Fuel Price and Sales | [Report](reports/08_fuel_price_sales.html) |
| Unemployment and Sales | [Report](reports/09_unemployment_sales.html) |
| CPI and Sales | [Report](reports/10_cpi_sales.html) |

Download the HTML reports and open them in a web
browser to explore the interactive visualizations.

## Project Structure

```text
walmart-retail-data-engineering-pipeline/
|
|-- analytics/
|   |-- connection.py
|   |-- data_loader.py
|   |-- generate_reports.py
|   |-- walmart_analysis.py
|
|-- docs/
|   |-- architecture.md
|
|-- reports/
|   |-- 10 interactive HTML reports
|
|-- snowflake/
|   |-- 01_walmart_setup.sql
|   |-- 02_walmart_raw_ingestion.sql
|   |-- 03_data_validation.sql
|   |-- 04_scd_validation.sql
|
|-- walmart_dbt/
|   |-- models/
|   |   |-- staging/
|   |   |-- intermediate/
|   |   |-- marts/
|   |-- snapshots/
|   |-- macros/
|   |-- tests/
|   |-- dbt_project.yml
|
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Create a Python Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```powershell
Copy-Item .env.example .env
```

Update the local .env file with your Snowflake
connection details.

Configure your dbt profiles.yml with the appropriate
Snowflake account, database, warehouse, role, and schema.

Never commit actual credentials to GitHub.

### 4. Configure Snowflake

Review and execute the setup and ingestion scripts:

- snowflake/01_walmart_setup.sql
- snowflake/02_walmart_raw_ingestion.sql

Upload the authorized CSV source files as required
by the ingestion script.

### 5. Execute dbt Pipeline

```powershell
cd walmart_dbt
dbt debug
dbt build
```

### 6. Generate Analytics Reports

Return to the project root:

```powershell
cd ..
python analytics/generate_reports.py
```

The interactive reports are generated in the reports
directory.

### 7. Validate the Pipeline

Review and execute the SQL validation scripts.

Run controlled SCD modification tests only in an
isolated test environment.

## Security Practices

- Environment variables for credential management.
- Local .env file excluded from version control.
- Raw source datasets excluded from Git.
- Virtual environments excluded from Git.
- Generated dbt artifacts and logs excluded from Git.
- Isolated environment for SCD Type 2 testing.

## Data Engineering Technologies & Practices

- Cloud data warehousing
- End-to-end ELT pipeline development
- Advanced SQL transformations
- Dimensional data modeling
- Star schema design
- Slowly Changing Dimensions Type 1 and Type 2
- Historical data management
- dbt snapshots and testing
- Data quality and reconciliation
- Python-based analytics
- Interactive business intelligence reporting
- Git and GitHub version control


## Author

**Melkamu Teshome**

Data Engineer | Cloud Data Platforms | Analytics Engineering

[GitHub Profile](https://github.com/melkamuteshome)


