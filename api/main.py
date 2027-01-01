# ============================================================
# SalesPulse: FastAPI Backend
# Ye API PostgreSQL se data serve karti hai (8 endpoints)
# Run: uvicorn api.main:app --reload
# Docs: http://127.0.0.1:8000/docs
# ============================================================

import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from typing import Optional

load_dotenv()

# ============================================================
# DATABASE CONNECTION
# Credentials .env file se load hote hain (no hardcoded secrets)
# ============================================================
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
# FastAPI APP INITIALIZATION
# ============================================================
app = FastAPI(
    title="SalesPulse API",
    description="End-to-End Sales Analytics Platform - REST API",
    version="1.0.0",
    contact={
        "name": "SalesPulse Analytics",
        "url": "https://github.com/Keshav-Bhardwaj-99/salespulse-analytics"
    }
)


# ============================================================
# HELPER FUNCTION: SQL query run karke list of dicts return karo
# ============================================================
def run_query(query: str, params: Optional[dict] = None):
    """Parameterized PostgreSQL query run karo aur result rows return karo."""
    with engine.connect() as conn:
        result = conn.execute(text(query), params or {})
        # Result ko list of dictionaries mein convert karo
        return [dict(row._mapping) for row in result]


# ============================================================
# ENDPOINT 1: Home / Health Check
# ============================================================
@app.get("/", tags=["Health"])
def home():
    """API ka welcome message aur status."""
    return {
        "message": "Welcome to SalesPulse API 🚀",
        "status": "healthy",
        "docs": "/docs",
        "version": "1.0.0"
    }


# ============================================================
# ENDPOINT 2: Database Health Check
# ============================================================
@app.get("/health/db", tags=["Health"])
def db_health():
    """Database connection check karo."""
    try:
        result = run_query("SELECT COUNT(*) AS total_orders FROM orders")
        return {
            "database": "connected",
            "total_orders": result[0]["total_orders"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================
# ENDPOINT 3: Monthly Revenue Trend
# ============================================================
@app.get("/revenue/monthly", tags=["Revenue"])
def monthly_revenue():
    """Har mahine ki total revenue."""
    query = """
        SELECT DATE_TRUNC('month', order_date)::date AS month,
               ROUND(SUM(total_amount), 2) AS revenue,
               COUNT(*) AS total_orders
        FROM orders
        GROUP BY 1
        ORDER BY 1
    """
    return run_query(query)


# ============================================================
# ENDPOINT 4: Top Products
# ============================================================
@app.get("/products/top", tags=["Products"])
def top_products(limit: int = Query(5, ge=1, le=50)):
    """Top N products by revenue (default 5)."""
    query = """
        SELECT p.product_name, p.category,
               ROUND(SUM(o.total_amount), 2) AS revenue,
               SUM(o.quantity) AS units_sold
        FROM orders o
        JOIN products p ON o.product_id = p.product_id
        GROUP BY p.product_name, p.category
        ORDER BY revenue DESC
        LIMIT :limit
    """
    return run_query(query, {"limit": limit})


# ============================================================
# ENDPOINT 5: Top Customers
# ============================================================
@app.get("/customers/top", tags=["Customers"])
def top_customers(limit: int = Query(10, ge=1, le=100)):
    """Top N customers by total spend."""
    query = """
        SELECT c.customer_name, c.city,
               ROUND(SUM(o.total_amount), 2) AS total_spent,
               COUNT(o.order_id) AS order_count
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        GROUP BY c.customer_name, c.city
        ORDER BY total_spent DESC
        LIMIT :limit
    """
    return run_query(query, {"limit": limit})


# ============================================================
# ENDPOINT 6: City-wise Revenue
# ============================================================
@app.get("/revenue/by-city", tags=["Revenue"])
def revenue_by_city():
    """Har shehar ki revenue."""
    query = """
        SELECT c.city,
               ROUND(SUM(o.total_amount), 2) AS revenue,
               COUNT(o.order_id) AS total_orders
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        GROUP BY c.city
        ORDER BY revenue DESC
    """
    return run_query(query)


# ============================================================
# ENDPOINT 7: Category-wise Performance
# ============================================================
@app.get("/revenue/by-category", tags=["Revenue"])
def revenue_by_category():
    """Har category ki revenue."""
    query = """
        SELECT p.category,
               ROUND(SUM(o.total_amount), 2) AS revenue,
               SUM(o.quantity) AS units_sold
        FROM orders o
        JOIN products p ON o.product_id = p.product_id
        GROUP BY p.category
        ORDER BY revenue DESC
    """
    return run_query(query)


# ============================================================
# ENDPOINT 8: KPI Summary (Executive Dashboard ke liye)
# ============================================================
@app.get("/kpi/summary", tags=["KPIs"])
def kpi_summary():
    """Executive summary: total revenue, orders, AOV, customers."""
    query = """
        SELECT
            ROUND(SUM(total_amount), 2) AS total_revenue,
            COUNT(*) AS total_orders,
            ROUND(AVG(total_amount), 2) AS avg_order_value,
            COUNT(DISTINCT customer_id) AS unique_customers,
            COUNT(DISTINCT product_id) AS unique_products
        FROM orders
    """
    return run_query(query)[0]


# ============================================================
# ENDPOINT 9: Monthly Active Customers
# ============================================================
@app.get("/customers/monthly-active", tags=["Customers"])
def monthly_active_customers():
    """Har mahine kitne unique customers ne order kiya."""
    query = """
        SELECT DATE_TRUNC('month', order_date)::date AS month,
               COUNT(DISTINCT customer_id) AS active_customers,
               COUNT(*) AS total_orders
        FROM orders
        GROUP BY 1
        ORDER BY 1
    """
    return run_query(query)


# ============================================================
# ENDPOINT 10: Filter by Date Range (Optional)
# ============================================================
@app.get("/orders/by-date-range", tags=["Orders"])
def orders_by_date_range(
    start_date: Optional[str] = Query(None, description="YYYY-MM-DD format"),
    end_date: Optional[str] = Query(None, description="YYYY-MM-DD format")
):
    """Date range ke andar ke orders (parameterized to prevent SQL injection)."""
    conditions = []
    params = {}
    if start_date:
        conditions.append("order_date >= :start_date")
        params["start_date"] = start_date
    if end_date:
        conditions.append("order_date <= :end_date")
        params["end_date"] = end_date

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""

    query = f"""
        SELECT COUNT(*) AS total_orders,
               ROUND(SUM(total_amount), 2) AS total_revenue,
               ROUND(AVG(total_amount), 2) AS avg_order_value
        FROM orders
        {where_clause}
    """
    return run_query(query, params)[0]