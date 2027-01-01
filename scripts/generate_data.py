# ============================================================
# SalesPulse: Synthetic Data Generator
# 50,000 realistic e-commerce orders generate karega
# Output: D:\salespulse\data\raw_sales.csv
# ============================================================

import os
import random
import pandas as pd
from faker import Faker
from datetime import datetime, timedelta

# Indian names aur cities ke liye 'en_IN'
fake = Faker('en_IN')
random.seed(42)
Faker.seed(42)

N = 50000  # Total orders

cities = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai',
          'Kolkata', 'Pune', 'Ahmedabad']
categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books',
              'Sports', 'Beauty', 'Toys']
payment_methods = ['UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'COD']

# ============================================================
# 1. 200 Products banao
# ============================================================
products = []
for i in range(1, 201):
    cat = random.choice(categories)
    price = round(random.uniform(199, 15000), 2)
    products.append({
        'product_id': f'P{i:04d}',
        'product_name': f'{fake.word().title()} {cat} Item {i}',
        'category': cat,
        'price': price
    })
products_df = pd.DataFrame(products)

# ============================================================
# 2. 5,000 Customers banao
# ============================================================
customers = []
for i in range(1, 5001):
    customers.append({
        'customer_id': f'C{i:05d}',
        'customer_name': fake.name(),
        'city': random.choice(cities),
        'signup_date': fake.date_between(start_date='-3y', end_date='today')
    })
customers_df = pd.DataFrame(customers)

# ============================================================
# 3. 50,000 Orders banao
# ============================================================
orders = []
start_date = datetime(2023, 1, 1)

for i in range(1, N + 1):
    prod = products_df.sample(1).iloc[0]
    cust = customers_df.sample(1).iloc[0]
    qty = random.randint(1, 5)
    discount = random.choice([0, 0, 0, 5, 10, 15, 20])
    total = round(prod['price'] * qty * (1 - discount / 100), 2)
    order_date = start_date + timedelta(days=random.randint(0, 730))

    orders.append({
        'order_id': f'O{i:06d}',
        'customer_id': cust['customer_id'],
        'product_id': prod['product_id'],
        'order_date': order_date.strftime('%Y-%m-%d'),
        'quantity': qty,
        'total_amount': total,
        'payment_method': random.choice(payment_methods)
    })

orders_df = pd.DataFrame(orders)

# ============================================================
# 4. Merge karke raw CSV banao (denormalized)
# ============================================================
raw = orders_df.merge(customers_df, on='customer_id') \
               .merge(products_df, on='product_id')

# data folder banao agar nahi hai
os.makedirs('data', exist_ok=True)

# CSV save karo
raw.to_csv('data/raw_sales.csv', index=False)

print(f"✅ Generated {len(raw):,} rows → data/raw_sales.csv")
print("\n📊 Sample Data (first 5 rows):")
print(raw.head())
print(f"\n📁 Columns: {list(raw.columns)}")