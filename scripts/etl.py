# ============================================================
# SalesPulse: ETL Script (Extract - Transform - Load)
# Raw CSV ko clean karke PostgreSQL ke 3 tables mein load karti hai
# ============================================================

import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

# ------------------------------------------------------------
# DATABASE CONNECTION
# Credentials .env file se load hote hain (no hardcoded secrets)
# ------------------------------------------------------------
DB_PASSWORD = os.getenv("DB_PASSWORD")
if not DB_PASSWORD:
    raise RuntimeError("Missing DB_PASSWORD environment variable. Configure your .env file.")

url_object = URL.create(
    drivername="postgresql",
    username=os.getenv("DB_USER", "postgres"),
    password=DB_PASSWORD,
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "salespulse")
)

engine = create_engine(url_object)

# ============================================================
# EXTRACT: Raw CSV padho
# ============================================================
print("📥 Reading raw CSV...")
df = pd.read_csv("data/raw_sales.csv")
print(f"   Raw rows: {len(df):,}")

# ============================================================
# TRANSFORM: Data Quality Checks & Cleaning
# ============================================================
before = len(df)

# 1. Critical IDs mein null values hatao
df = df.dropna(subset=['order_id', 'customer_id', 'product_id'])

# 2. Negative ya zero amount wale orders hatao
df = df[df['total_amount'] > 0]

# 3. Duplicate order_id hatao
df = df.drop_duplicates(subset=['order_id'])

# 4. Date columns ko proper DATE type mein convert karo
#    (PostgreSQL DATE column mein string insert nahi hoti,
#     isliye pandas ko datetime object dena zaroori hai)
df['order_date'] = pd.to_datetime(df['order_date']).dt.date
df['signup_date'] = pd.to_datetime(df['signup_date']).dt.date

removed = before - len(df)
print(f"   After cleaning: {len(df):,} rows (removed {removed:,} bad rows)")

# ============================================================
# NORMALIZE: Ek bade table ko 3 chhote tables mein todo (3NF)
# ============================================================

customers = df[['customer_id', 'customer_name', 'city', 'signup_date']] \
            .drop_duplicates(subset=['customer_id'])

products = df[['product_id', 'product_name', 'category', 'price']] \
           .drop_duplicates(subset=['product_id'])

orders = df[['order_id', 'customer_id', 'product_id', 'order_date',
             'quantity', 'total_amount', 'payment_method']]

# ============================================================
# LOAD: PostgreSQL mein data daalo
# ============================================================
print("📤 Loading into PostgreSQL...")

# Note: Agar duplicate key error aaye (data pehle se pada hai),
# to 'append' ko 'replace' kar do, ya PgAdmin mein:
# TRUNCATE orders, products, customers CASCADE;
customers.to_sql('customers', engine, if_exists='append', index=False)
print(f"   ✅ customers: {len(customers):,} rows")

products.to_sql('products', engine, if_exists='append', index=False)
print(f"   ✅ products: {len(products):,} rows")

orders.to_sql('orders', engine, if_exists='append', index=False)
print(f"   ✅ orders: {len(orders):,} rows")

print("\n🎉 ETL Complete! Data PostgreSQL mein load ho gaya.")