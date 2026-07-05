# 🛍️ Retail Sales - End-to-End Data Engineering & Business Intelligence Project

## 📌 Project Overview

The **Retail Sales** project is an end-to-end Data Engineering and Business Intelligence solution that demonstrates the complete data lifecycle, from extracting raw retail sales data to transforming, storing, analyzing, and visualizing it using Python, PostgreSQL, SQL, Power BI Desktop, and Power BI Service.

The project simulates a real-world retail analytics solution where raw transactional data is cleaned, validated, loaded into a relational database, and transformed into interactive dashboards that support business decision-making.

---

# 🎯 Business Problem

Retail businesses generate thousands of transactions daily. However, raw transactional data often contains missing values, inconsistent formatting, and data quality issues that make reporting unreliable.

This project demonstrates how a Data Engineer can build a complete ETL pipeline to transform raw retail sales data into a trusted analytical dataset that enables stakeholders to monitor sales performance, product performance, and overall business health.

---

# 🎯 Objectives

- Extract raw retail sales data
- Profile and assess data quality
- Clean and transform the dataset using Python
- Load cleaned data into PostgreSQL
- Create SQL reporting views
- Build interactive Power BI dashboards
- Publish reports to Power BI Service

---

# 🏗️ Solution Architecture

```text
                 Raw Retail Sales CSV
                         │
                         ▼
              Python ETL Pipeline
        (Extract → Transform → Load)
                         │
                         ▼
                PostgreSQL Database
                         │
                  SQL Reporting Views
                         │
                         ▼
                 Power BI Desktop
                         │
                         ▼
                Power BI Service
```

---

# 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | ETL Development |
| Pandas | Data Cleaning & Transformation |
| PostgreSQL | Database |
| SQL | Data Analysis & Reporting Views |
| SQLAlchemy | Database Connectivity |
| Power BI Desktop | Dashboard Development |
| Power BI Service | Cloud Reporting |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```text
Retail Sales/
│
├── Data/
│   ├── Raw Data/
│   └── Clean Data/
│
├── Scripts/
│   ├── 01_extract.py
│   ├── 02_transform.py
│   └── 03_load.py
│
├── SQL/
│   ├── 01_database.sql
│   ├── 02_constraints.sql
│   ├── 03_views.sql
│   ├── 04_data_quality_audit.sql
│   └── 05_reporting_queries.sql
│
├── Power BI/
│   ├── Retail Sales.pbix
│   └── Theme.json
│
├── Dashboard Screenshots/
│
├── Documentation/
│
├── requirements.txt
└── README.md
```

---

# 🔄 ETL Process

## Extract

- Imported raw retail sales dataset
- Performed exploratory data profiling
- Identified missing values
- Validated duplicate records

---

## Transform

Using Python and Pandas:

- Standardized column names
- Converted data types
- Removed duplicate records
- Filled missing values
- Standardized categorical values
- Created calculated columns
- Generated audit metrics

---

## Load

- Connected to PostgreSQL using SQLAlchemy
- Loaded the cleaned dataset into PostgreSQL
- Created reporting views for Power BI

---

# 🗄️ Database Objects

## Tables

- retail_sales
- data_quality_audit

## SQL Views

- vw_sales_summary
- vw_monthly_sales
- vw_product_performance
- vw_category_performance
- vw_location_performance

---

# 📊 Power BI Dashboards

## Executive Overview

Provides a high-level overview of business performance.

### KPIs

- Total Revenue
- Total Transactions
- Total Quantity Sold
- Average Order Value

Visuals include:

- Revenue Trend
- Revenue by Category
- Revenue by Location
- Payment Method Distribution

---

## Sales Performance

Tracks overall sales trends.

Includes:

- Monthly Revenue Trend
- Monthly Transactions
- Quantity Sold
- Revenue by Payment Method
- Performance KPIs

---

## Product Analysis

Provides product-level insights.

Includes:

- Top Selling Products
- Revenue by Product
- Revenue by Category
- Quantity Sold

---

## Data Quality Dashboard

Monitors ETL quality.

Displays:

- Rows Before Cleaning
- Rows After Cleaning
- Missing Values Removed
- Duplicate Records
- ETL Audit Metrics

---

# 📈 Dataset Summary

| Metric | Value |
|---------|-------:|
| Raw Records | 12,575 |
| Clean Records | 11,971 |
| Missing Values Handled | ✔ |
| Duplicate Records | 0 |

---

# 💡 Skills Demonstrated

- Data Engineering
- ETL Pipeline Development
- Data Cleaning
- Data Transformation
- PostgreSQL
- SQL
- Data Modeling
- Power BI
- DAX
- Dashboard Design
- Business Intelligence
- Data Quality Monitoring
- Git Version Control

---

# 🚀 Future Enhancements

- Incremental Data Loading
- Automated ETL Scheduling
- Power BI Incremental Refresh
- Docker Containerization
- Azure SQL Database
- Azure Data Factory
- CI/CD with GitHub Actions

---

# 👤 Author

**Cindy Tsetse**

Computer Systems Engineering Graduate

Interested in:

- Data Engineering
- Business Intelligence
- Data Analytics
- Python Development
- SQL Development

**GitHub:** https://github.com/tsetseC

**LinkedIn:** [](https://www.linkedin.com/in/ctsetse/)

---

## ⭐ If you found this project helpful, please consider starring the repository.