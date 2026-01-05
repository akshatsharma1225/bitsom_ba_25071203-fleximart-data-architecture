# FlexiMart Database Schema Documentation

## Entity-Relationship Description

### ENTITY: customers
Purpose: Stores customer information
Attributes:
- customer_id: Unique identifier (Primary Key)
- first_name: Customer's first name
- last_name: Customer's last name
- email: Customer's email address (Unique)
- phone: Customer's phone number (standardized)
- city: Customer's city
- registration_date: Date of registration

Relationships:
- One customer can place MANY orders (1:M with orders table)

### ENTITY: products
Purpose: Stores product information
Attributes:
- product_id: Unique identifier (Primary Key)
- product_name: Name of the product
- category: Product category (standardized)
- price: Product price
- stock_quantity: Quantity in stock

Relationships:
- One product can appear in MANY order_items (1:M with order_items table)

### ENTITY: orders
Purpose: Stores order transactions
Attributes:
- order_id: Unique identifier (Primary Key)
- customer_id: Customer who placed the order (Foreign Key)
- order_date: Date of order
- total_amount: Total order amount
- status: Order status (default 'Pending')

Relationships:
- One order can have MANY order_items (1:M with order_items table)
- Each order is placed by ONE customer (M:1 with customers table)

### ENTITY: order_items
Purpose: Stores individual items in each order
Attributes:
- order_item_id: Unique identifier (Primary Key)
- order_id: Order to which the item belongs (Foreign Key)
- product_id: Product being ordered (Foreign Key)
- quantity: Quantity ordered
- unit_price: Price per unit
- subtotal: Total price for the item

Relationships:
- Each order_item belongs to ONE order (M:1 with orders table)
- Each order_item refers to ONE product (M:1 with products table)

## Normalization Explanation

The FlexiMart database schema is designed in Third Normal Form (3NF):
- Each table contains data about a single entity, with no repeating groups (1NF).
- All non-key attributes are fully functionally dependent on the primary key (2NF).
- There are no transitive dependencies; all attributes depend only on the primary key (3NF).

Functional dependencies:
- In customers, all attributes depend on customer_id.
- In products, all attributes depend on product_id.
- In orders, all attributes depend on order_id.
- In order_items, all attributes depend on order_item_id.

This design avoids update, insert, and delete anomalies:
- Updates to customer or product details do not affect orders or order_items.
- Inserting a new order requires valid customer and product references, ensuring referential integrity.
- Deleting a customer or product will cascade or restrict based on foreign key constraints, preventing orphan records.

## Sample Data Representation

### customers
| customer_id | first_name | last_name | email              | phone         | city    | registration_date |
|-------------|------------|-----------|--------------------|--------------|---------|------------------|
| 1           | John       | Doe       | john@example.com   | +91-9876543210| Mumbai  | 2024-01-10       |
| 2           | Priya      | Singh     | priya@abc.com      | +91-9123456789| Delhi   | 2024-01-12       |

### products
| product_id | product_name      | category    | price   | stock_quantity |
|------------|------------------|-------------|---------|---------------|
| 1          | Laptop Pro       | Electronics | 75000.0 | 10            |
| 2          | Running Shoes    | Footwear    | 2500.0  | 50            |

### orders
| order_id | customer_id | order_date  | total_amount | status  |
|----------|-------------|-------------|--------------|---------|
| 1        | 1           | 2024-01-15  | 150000.0     | Shipped |
| 2        | 2           | 2024-01-16  | 5000.0       | Pending |

### order_items
| order_item_id | order_id | product_id | quantity | unit_price | subtotal |
|---------------|----------|------------|----------|------------|----------|
| 1             | 1        | 1          | 2        | 75000.0    | 150000.0 |
| 2             | 2        | 2          | 2        | 2500.0     | 5000.0   |
