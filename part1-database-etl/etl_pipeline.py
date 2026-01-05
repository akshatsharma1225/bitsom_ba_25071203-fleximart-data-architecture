import pandas as pd
import mysql.connector
import re
from datetime import datetime
import logging

# FlexiMart ETL Pipeline
# Author: [Your Name]
# Date: [Date]
# Description: ETL script to clean and load customer, product, and sales data into MySQL database

# Configure logging
logging.basicConfig(filename='etl_log.txt', level=logging.INFO, format='%(asctime)s %(levelname)s:%(message)s')

def standardize_phone(phone):
    """
    Standardize phone numbers to +91-XXXXXXXXXX format.
    """
    if pd.isnull(phone):
        return None
    digits = re.sub(r'\D', '', str(phone))
    if len(digits) == 10:
        return f'+91-{digits}'
    elif len(digits) == 12 and digits.startswith('91'):
        return f'+91-{digits[2:]}'
    else:
        return None

def standardize_category(cat):
    """
    Standardize category names (e.g., 'electronics', 'Electronics', 'ELECTRONICS' → 'Electronics').
    """
    if pd.isnull(cat):
        return None
    return cat.strip().capitalize()

def standardize_date(date_str):
    """
    Convert date formats to YYYY-MM-DD.
    """
    if pd.isnull(date_str):
        return None
    for fmt in ('%Y-%m-%d', '%d-%m-%Y', '%d/%m/%Y', '%m/%d/%Y', '%Y/%m/%d'):
        try:
            return datetime.strptime(date_str, fmt).strftime('%Y-%m-%d')
        except Exception:
            continue
    return None

def clean_customers(df):
    """
    Clean customer data: remove duplicates, handle missing emails, standardize phone and registration date.
    """
    orig_count = len(df)
    df = df.drop_duplicates()
    dupes_removed = orig_count - len(df)
    missing_email = df['email'].isnull().sum()
    df = df.dropna(subset=['email'])
    df['phone'] = df['phone'].apply(standardize_phone)
    df['registration_date'] = df['registration_date'].apply(standardize_date)
    return df, dupes_removed, missing_email

def clean_products(df):
    """
    Clean product data: remove duplicates, handle missing prices, standardize category, fill stock quantity.
    """
    orig_count = len(df)
    df = df.drop_duplicates()
    dupes_removed = orig_count - len(df)
    missing_price = df['price'].isnull().sum()
    df = df.dropna(subset=['price'])
    df['category'] = df['category'].apply(standardize_category)
    df['stock_quantity'] = df['stock_quantity'].fillna(0).astype(int)
    return df, dupes_removed, missing_price

def clean_sales(df):
    """
    Clean sales data: remove duplicates, handle missing customer/product IDs, standardize transaction date.
    """
    orig_count = len(df)
    df = df.drop_duplicates()
    dupes_removed = orig_count - len(df)
    missing_ids = df['customer_id'].isnull().sum() + df['product_id'].isnull().sum()
    df = df.dropna(subset=['customer_id', 'product_id'])
    df['transaction_date'] = df['transaction_date'].apply(standardize_date)
    return df, dupes_removed, missing_ids

def connect_db():
    """
    Connect to MySQL database. Update credentials as needed.
    """
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Your Password of your server',  # Change this to your password
        database='fleximart'
    )

def load_to_db(customers, products, sales):
    """
    Load cleaned data into MySQL database. Handles customers, products, orders, and order_items.
    """
    conn = connect_db()
    cursor = conn.cursor()
    # Insert customers
    for _, row in customers.iterrows():
        try:
            cursor.execute("""
                INSERT INTO customers (first_name, last_name, email, phone, city, registration_date)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (row['first_name'], row['last_name'], row['email'], row['phone'], row['city'], row['registration_date']))
        except Exception as e:
            logging.error(f"Customer insert error: {e}")
    # Insert products
    for _, row in products.iterrows():
        try:
            cursor.execute("""
                INSERT INTO products (product_name, category, price, stock_quantity)
                VALUES (%s, %s, %s, %s)
            """, (row['product_name'], row['category'], row['price'], row['stock_quantity']))
        except Exception as e:
            logging.error(f"Product insert error: {e}")
    # Insert sales as orders and order_items
    for _, row in sales.iterrows():
        try:
            # Calculate subtotal and total_amount if not present
            subtotal = float(row['unit_price']) * int(row['quantity'])
            total_amount = subtotal
            # Insert order
            cursor.execute("""
                INSERT INTO orders (customer_id, order_date, total_amount, status)
                VALUES (%s, %s, %s, %s)
            """, (int(row['customer_id']), row['transaction_date'], total_amount, row.get('status', 'Pending')))
            order_id = cursor.lastrowid
            # Insert order_item
            cursor.execute("""
                INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
            """, (order_id, int(row['product_id']), int(row['quantity']), float(row['unit_price']), subtotal))
        except Exception as e:
            logging.error(f"Sales insert error: {e}")
    conn.commit()
    cursor.close()
    conn.close()

def main():
    """
    Main ETL process: Extract, Transform, Load, and generate data quality report.
    """
    try:
        # Extract
        customers = pd.read_csv('data/customers_raw.csv')
        products = pd.read_csv('data/products_raw.csv')
        sales = pd.read_csv('data/sales_raw.csv')
    except Exception as e:
        logging.error(f"Error reading CSV files: {e}")
        print("Error reading CSV files. Check file paths and formats.")
        return

    # Transform
    customers_clean, cust_dupes, cust_missing = clean_customers(customers)
    products_clean, prod_dupes, prod_missing = clean_products(products)
    sales_clean, sales_dupes, sales_missing = clean_sales(sales)

    # Load
    try:
        load_to_db(customers_clean, products_clean, sales_clean)
    except Exception as e:
        logging.error(f"Database load error: {e}")
        print("Error loading data to database. Check logs for details.")
        return

    # Data quality report
    try:
        with open('data_quality_report.txt', 'w') as f:
            f.write(f"Customers: {len(customers)} processed, {cust_dupes} duplicates removed, {cust_missing} missing emails handled, {len(customers_clean)} loaded\n")
            f.write(f"Products: {len(products)} processed, {prod_dupes} duplicates removed, {prod_missing} missing prices handled, {len(products_clean)} loaded\n")
            f.write(f"Sales: {len(sales)} processed, {sales_dupes} duplicates removed, {sales_missing} missing IDs handled, {len(sales_clean)} loaded\n")
        print("ETL process complete. Data quality report generated.")
    except Exception as e:
        logging.error(f"Error writing data quality report: {e}")
        print("Error writing data quality report.")

if __name__ == '__main__':
    main()
