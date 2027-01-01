# ============================================================
# SalesPulse: Live Data Ingestion Script
# Har baar chalne par 50 naye live orders PostgreSQL mein daalta hai
# ------------------------------------------------------------
# Kaise chalao: python scripts/live_ingest.py
# ============================================================

import os
import random
from datetime import datetime, date
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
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

# ------------------------------------------------------------
# Existing customers aur products fetch karo
# (Foreign key constraints ke liye valid IDs chahiye)
# ------------------------------------------------------------
with engine.connect() as conn:
    cust_ids = [r[0] for r in conn.execute(text("SELECT customer_id FROM customers"))]
    prod_rows = conn.execute(text("SELECT product_id, price FROM products")).fetchall()

# ------------------------------------------------------------
# 50 naye orders banao (aaj ke din ke liye)
# ------------------------------------------------------------
new_orders = []
today = date.today()

for i in range(50):
    prod_id, price = random.choice(prod_rows)
    cust_id = random.choice(cust_ids)
    qty = random.randint(1, 5)
    total = round(float(price) * qty, 2)

    # order_id length 12 characters (table limit VARCHAR(20))
    new_orders.append({
        'order_id': f"LIVE{random.randint(100000, 999999)}{i:02d}",
        'customer_id': cust_id,
        'product_id': prod_id,
        'order_date': today,
        'quantity': qty,
        'total_amount': total,
        'payment_method': random.choice(['UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'COD']),
        # ⚠️ created_at zaroori hai taaki Grafana mein exact minute-level
        # spike aur "Last Ingest Time" dikhe
        'created_at': datetime.now()
    })

# ------------------------------------------------------------
# DataFrame banao aur PostgreSQL orders table mein append karo
# ------------------------------------------------------------
df = pd.DataFrame(new_orders)
df.to_sql('orders', engine, if_exists='append', index=False)

print(f"✅ {len(df)} live orders inserted at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")