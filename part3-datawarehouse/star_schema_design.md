# FlexiMart Data Warehouse Star Schema Design

## Section 1: Schema Overview

### FACT TABLE: fact_sales
- Grain: One row per product per order line item
- Business Process: Sales transactions
- Measures:
  - quantity_sold: Number of units sold
  - unit_price: Price per unit at time of sale
  - discount_amount: Discount applied
  - total_amount: Final amount (quantity × unit_price - discount)
- Foreign Keys:
  - date_key → dim_date
  - product_key → dim_product
  - customer_key → dim_customer

### DIMENSION TABLE: dim_date
- Purpose: Date dimension for time-based analysis
- Type: Conformed dimension
- Attributes:
  - date_key (PK): Surrogate key (integer, format: YYYYMMDD)
  - full_date: Actual date
  - day_of_week: Monday, Tuesday, etc.
  - day_of_month: 1-31
  - month: 1-12
  - month_name: January, February, etc.
  - quarter: Q1, Q2, Q3, Q4
  - year: 2023, 2024, etc.
  - is_weekend: Boolean

### DIMENSION TABLE: dim_product
- Purpose: Product dimension for product analysis
- Attributes:
  - product_key (PK): Surrogate key
  - product_id: Source product ID
  - product_name: Name
  - category: Category
  - subcategory: Subcategory
  - unit_price: Price

### DIMENSION TABLE: dim_customer
- Purpose: Customer dimension for customer analysis
- Attributes:
  - customer_key (PK): Surrogate key
  - customer_id: Source customer ID
  - customer_name: Name
  - city: City
  - state: State
  - customer_segment: Segment

## Section 2: Design Decisions

The granularity of the fact_sales table is at the transaction line-item level, allowing detailed analysis of each product sold in every order. Surrogate keys are used instead of natural keys to ensure uniqueness, simplify joins, and support slowly changing dimensions. This design supports drill-down (e.g., year → quarter → month → day) and roll-up operations, enabling flexible analytics across time, products, and customers.

## Section 3: Sample Data Flow

Source Transaction:
Order #101, Customer "John Doe", Product "Laptop", Qty: 2, Price: 50000

Becomes in Data Warehouse:
fact_sales: {
  date_key: 20240115,
  product_key: 5,
  customer_key: 12,
  quantity_sold: 2,
  unit_price: 50000,
  total_amount: 100000
}

dim_date: {date_key: 20240115, full_date: '2024-01-15', month: 1, quarter: 'Q1', ...}
dim_product: {product_key: 5, product_name: 'Laptop', category: 'Electronics', ...}
dim_customer: {customer_key: 12, customer_name: 'John Doe', city: 'Mumbai', ...}
