# Walmart Retail Data Engineering Pipeline

## 1. Architecture Overview

This project implements an end-to-end retail data engineering
and business intelligence pipeline using Snowflake, dbt,
Python, Pandas, and Plotly.

## 2. End-to-End Architecture

```mermaid
flowchart TD
    A[department.csv] --> D[Snowflake RAW Layer]
    B[fact.csv] --> D
    C[stores.csv] --> D

    D --> E[dbt Staging Layer]

    E --> F[stg_department]
    E --> G[stg_fact]
    E --> H[stg_stores]

    F --> I[int_walmart_sales]
    G --> I
    H --> I

    I --> J[walmart_date_dim - SCD Type 1]
    I --> K[walmart_store_dim - SCD Type 1]
    I --> L[walmart_fact_snapshot - SCD Type 2]

    L --> M[walmart_fact_table]

    J --> N[Python Analytics]
    K --> N
    M --> N

    N --> O[Pandas Data Processing]
    O --> P[Plotly Visualization]
    P --> Q[10 Interactive HTML Reports]
```

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Snowflake | Cloud data warehouse |
| SQL | Data ingestion and validation |
| dbt | Data transformation and modeling |
| dbt Snapshots | SCD Type 2 historical tracking |
| Python | Analytics and reporting |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Git | Version control |
| GitHub | Project documentation and portfolio |

## 4. Data Architecture Layers

### RAW Layer
Stores the original retail source data.

### Staging Layer
Performs data cleaning, type conversion, and standardization.

### Intermediate Layer
Integrates sales, store, department, and economic data.

### Dimensional Modeling Layer
Implements date and store dimensions using SCD Type 1
and historical fact versioning using SCD Type 2.

### Analytics Layer
Connects Python to Snowflake and generates interactive
business intelligence reports.

## 5. Data Quality and Validation

- 7 dbt transformation models
- 3 source tables
- 21 dbt data tests defined
- 1 dbt snapshot
- Business key uniqueness validation
- Current and historical record validation
- SCD Type 2 version tracking

## 6. SCD Type 2 Validation Results

| Metric | Result |
|---|---:|
| Original fact records | 421,570 |
| Test snapshot records | 421,571 |
| Current test records | 421,570 |
| Historical test records | 1 |
| Business keys with invalid current version counts | 0 |

A controlled test changed weekly sales from $24,924.50
to $30,000.00 in the SCD test environment.

The snapshot preserved the original record as historical
and created a new current version.

The production fact table retained its original value.

## 7. Business Intelligence Reports

1. Weekly Sales Trends
2. Monthly Sales Trends
3. Top Performing Stores
4. Top Performing Departments
5. Holiday Sales Analysis
6. Store Type Sales Analysis
7. Temperature and Sales Analysis
8. Fuel Price and Sales Analysis
9. Unemployment and Sales Analysis
10. CPI and Sales Analysis