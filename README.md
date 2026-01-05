# FlexiMart Data Architecture Project

**Student Name: Akshat Sharma**
**Student ID: bitsom_ba_25071203** 
**Email: 616akshatsharma@gmail.com** 
**Date: January 05,2026**

## Project Overview
This project implements a complete data pipeline for FlexiMart, an e-commerce company. It covers ETL processing, relational and NoSQL database design, and a data warehouse for analytics, enabling business insights from raw CSV data to advanced OLAP queries.

## Repository Structure
├── part1-database-etl/
│   ├── etl_pipeline.py
│   ├── schema_documentation.md
│   ├── business_queries.sql
│   └── data_quality_report.txt
├── part2-nosql/
│   ├── nosql_analysis.md
│   ├── mongodb_operations.js
│   └── products_catalog.json
├── part3-datawarehouse/
│   ├── star_schema_design.md
│   ├── warehouse_schema.sql
│   ├── warehouse_data.sql
│   └── analytics_queries.sql
└── README.md

## Technologies Used
- Python 3.x, pandas, mysql-connector-python
- MySQL 8.0 / PostgreSQL 14
- MongoDB 6.0

## Setup Instructions

### Database Setup
```bash
# Create databases
mysql -u root -p -e "CREATE DATABASE fleximart;"
mysql -u root -p -e "CREATE DATABASE fleximart_dw;"

# Run Part 1 - ETL Pipeline
python part1-database-etl/etl_pipeline.py

# Run Part 1 - Business Queries
mysql -u root -p fleximart < part1-database-etl/business_queries.sql

# Run Part 3 - Data Warehouse
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_schema.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_data.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/analytics_queries.sql
```

### MongoDB Setup
```bash
mongosh < part2-nosql/mongodb_operations.js
```

## Key Learnings
I learned how to design and implement ETL pipelines, normalize relational schemas, leverage NoSQL for flexible product catalogs, and build star schemas for analytical reporting. The project deepened my understanding of data quality, business query logic, and OLAP analytics.

## Challenges Faced
1. Handling inconsistent and missing data in raw CSV files required robust cleaning strategies.
2. Mapping business requirements to database and warehouse schemas involved careful normalization and dimensional modeling.

---
Replace [Your Name], [Your ID], and [Your Email] with your details before submission.
