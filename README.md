<div align="center">

# ⚡ SalesPulse — End-to-End Sales Analytics Platform

**A production-grade data pipeline, REST API, and dual-layer BI monitoring system.**

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Power BI](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![Grafana](https://img.shields.io/badge/Grafana-Live_Monitor-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com)

![Status](https://img.shields.io/badge/Status-Completed-success?style=flat-square)
![Data Scale](https://img.shields.io/badge/Dataset-50K%2B_Records-blue?style=flat-square)
![Architecture](https://img.shields.io/badge/Architecture-3NF_Normalized-orange?style=flat-square)

</div>

---

## 📌 Executive Summary

**SalesPulse** automates the entire flow of e-commerce sales data — from raw CSV ingestion, cleaning & 3NF normalization in PostgreSQL, to exposing analytics via FastAPI, and serving dual-layer dashboards: **Power BI for executives** and **Grafana for real-time operations (5s refresh)**.

---

## 🏗️ System Architecture

```text
       [ Raw Sales CSV (50K+ Rows) ]
                     │
                     ▼
        ┌─────────────────────────┐
        │   Python ETL Pipeline   │  (pandas, Faker, SQLAlchemy)
        └────────────┬────────────┘
                     ▼
        ┌─────────────────────────┐
        │     PostgreSQL 18       │  (3NF Normalized + Indexes)
        └────────────┬────────────┘
         ┌───────────┴───────────┐
         ▼                       ▼
┌─────────────────┐     ┌─────────────────┐
│ FastAPI Backend │     │  Grafana Live   │
│ 10 Endpoints    │     │  5s Refresh     │
└───────┬─────────┘     └─────────────────┘
        ▼
┌─────────────────┐
│   Power BI      │
│ 3-Page Exec BI  │
└─────────────────┘
```

---

## ✨ Key Features

- **Synthetic Realistic Dataset (`en_IN`):** Generates **50,000+ e-commerce orders** across **5,000 customers**, **200 products**, **8 Indian cities**, **7 categories**, and **5 payment methods** using `Faker('en_IN')`.
- **Automated Python ETL Pipeline:** Cleans null IDs, removes invalid/non-positive order totals, deduplicates records, normalizes dates, and splits raw flat data into **3NF relational tables**.
- **Indexed PostgreSQL 18 Warehouse:** Normalized `customers`, `products`, and `orders` tables with primary keys, foreign key constraints, and targeted B-tree indexes (`order_date`, `customer_id`, `product_id`).
- **Live Order Ingestion Simulator:** Streams **50 real-time orders per run** with timestamps (`created_at`) to power live spike detection and 24-hour operational monitoring.
- **Secure FastAPI Analytics Service:** Exposes **10 RESTful endpoints** with interactive Swagger UI (`/docs`), environment-based DB credentials (`.env`), and **parameterized SQL queries** to prevent SQL injection.
- **Dual-Layer Observability:**
  - **Power BI Desktop (3 pages):** Executive Overview, Product & Category Analytics, and Customer & Payment Intelligence.
  - **Grafana Live Monitoring (5s auto-refresh):** Real-time KPIs, live order feed, order value buckets, payment distribution gauges, and 24-hour city/pulse tracking.
- **15 Production SQL Queries (Q1–Q15):** Window functions (`LAG`, `NTILE`), CTEs, MoM/YoY growth, RFM segmentation, cohort retention, Pareto analysis, and dead-stock detection.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.11 | ETL pipeline, data generation, live ingestion & API |
| **Data Processing** | pandas 2.2.2, Faker 25.2.0 | Synthetic `en_IN` dataset generation, cleaning & 3NF splitting |
| **Database** | PostgreSQL 18 | 3NF relational warehouse with FK constraints & indexes |
| **ORM / DB Driver** | SQLAlchemy 2.0.30, psycopg2-binary 2.9.9 | Safe URL construction, connection pooling & parameterized queries |
| **REST API** | FastAPI 0.111.0, Uvicorn 0.30.1 | High-performance analytics API with auto-generated OpenAPI docs |
| **Configuration** | python-dotenv 1.0.1 | Secure environment variable management (`.env`) |
| **Executive BI** | Power BI Desktop | 3-page interactive executive reporting (`.pbix`) |
| **Live Monitoring** | Grafana | Real-time operational dashboard with 5-second auto-refresh |
| **Analytics SQL** | PostgreSQL SQL (CTEs & Window Functions) | 15 business intelligence queries (Q1–Q15) |

---

## 📂 Project Structure

```text
salespulse/
├── api/
│   ├── __init__.py                         # Package marker for FastAPI module
│   └── main.py                             # FastAPI backend (10 parameterized endpoints)
├── dashboards/
│   ├── salespulse_dashboard.pbix           # 3-page Power BI Executive Dashboard
│   └── screenshots/
│       ├── api_swagger_docs.png            # FastAPI interactive Swagger UI
│       ├── grafana_live_monitoring.png     # Grafana real-time dashboard (5s refresh)
│       ├── powerbi_page1_executive.png     # Power BI Page 1: Executive Overview
│       ├── powerbi_page2_products.png      # Power BI Page 2: Products & Categories
│       ├── powerbi_page3_customers.png     # Power BI Page 3: Customers & Payments
│       └── Q1.png ... Q15.png              # SQL Analysis result screenshots (Q1–Q15)
├── scripts/
│   ├── create_tables.sql                   # 3NF schema DDL (customers, products, orders + indexes)
│   ├── generate_data.py                    # Generates 50K+ synthetic Indian e-commerce orders
│   ├── etl.py                              # Extract, clean, normalize & load CSV into PostgreSQL
│   ├── live_ingest.py                      # Streams 50 live orders/run for Grafana monitoring
│   └── analysis_queries.sql                # 15 analytical SQL queries (Q1–Q15)
├── .env.example                            # Environment variable template (no real secrets)
├── .gitignore                              # Excludes .env, venv/, raw CSVs, cache & deploy scripts
├── requirements.txt                        # Pinned Python dependencies
└── README.md                               # Project documentation
```

> **Note:** Local-only artifacts (`.env`, `venv/`, `data/*.csv`, `__pycache__/`, and helper deploy scripts) are excluded via `.gitignore`.

---

## 🔌 FastAPI REST Endpoints (10 Endpoints)

Interactive OpenAPI/Swagger docs are available at `http://127.0.0.1:8000/docs` once the server is running.

| # | Method | Endpoint | Tag | Description |
| :-: | :---: | :--- | :--- | :--- |
| 1 | `GET` | `/` | Health | API welcome message, status, version & docs pointer |
| 2 | `GET` | `/health/db` | Health | Verifies live PostgreSQL connectivity and returns total order count |
| 3 | `GET` | `/revenue/monthly` | Revenue | Monthly revenue and total order volume trend |
| 4 | `GET` | `/products/top?limit=5` | Products | Top N products ranked by revenue and units sold (`1–50`, bound param) |
| 5 | `GET` | `/customers/top?limit=10` | Customers | Top N customers ranked by total spend and order count (`1–100`, bound param) |
| 6 | `GET` | `/revenue/by-city` | Revenue | City-wise revenue and order distribution across 8 Indian cities |
| 7 | `GET` | `/revenue/by-category` | Revenue | Category-wise revenue and units sold across all 7 categories |
| 8 | `GET` | `/kpi/summary` | KPIs | Executive summary: total revenue, orders, AOV, unique customers & products |
| 9 | `GET` | `/customers/monthly-active` | Customers | Monthly unique active customers and total orders |
| 10 | `GET` | `/orders/by-date-range?start_date=&end_date=` | Orders | Date-range filtered order count, revenue & AOV (parameterized SQL) |

---

## 📊 Key Business Insights

Derived directly from the **50,000-order baseline dataset** (Power BI) and **live-ingested monitoring view** (Grafana, 50,150 orders):

- **Core KPIs:** Generated **1,055.03M** baseline revenue across **50,000 orders** (**1,058.70M** across **50,150 orders** after live ingestion batches), with an **Average Order Value (AOV) of 21.10K** (`21,111` live) and **5,000 unique customers**.
- **Peak & Live Performance:** Monthly revenue averaged ~43M–45M across 2023 (low of **39.4M** in Feb 2023, highs of **45.6M** in Jan 2023 and **45.2M** in Apr/Jul 2023, **4.53% MoM growth** snapshot); max 24h live order reached **74,225**.
- **Top Revenue Category:** **Electronics** led all categories at **215.81M (20.46% share, 27.6K units sold)**, followed by **Sports** (`169.64M`, `16.08%`) and **Home & Kitchen** (`162.36M`, `15.39%`). **Books** trailed at `90.53M` (`8.58%`).
- **Leading Product & Customers:** **Vero Beauty Item 139** topped individual products at **~11.6M**. **Indrajit Aggarwal** (Bangalore) led customer spend at **461,051.29** (12 orders), while **Yakshit Ranganathan** (Mumbai) recorded the highest frequency in the top 10 (**23 orders**, `449,777.55`).
- **Geographic Balance:** **Ahmedabad** ranked #1 city at **139M**, closely followed by **Bangalore (137M)**, **Chennai (134M)**, **Pune (134M)**, and **Kolkata (133M)** — showing diversified pan-India revenue rather than single-city concentration.
- **Payment & Basket Mix:** Orders are evenly distributed across all 5 channels — **Credit Card (20.34%)**, **Net Banking (20.16%)**, **UPI (19.96%)**, **COD (19.89%)**, and **Debit Card (19.66%)**. In Grafana's value buckets, **58%** of orders are Regular (`<20K`), **33%** Medium (`20K–50K`), and **9%** High-Value (`>50K`).

---

## 📸 Dashboard & API Showcase

### 1. Power BI — Executive Overview (Page 1)
![Power BI Executive Overview](dashboards/screenshots/powerbi_page1_executive.png)

### 2. Power BI — Products & Categories (Page 2)
![Power BI Products & Categories](dashboards/screenshots/powerbi_page2_products.png)

### 3. Power BI — Customers & Payment Intelligence (Page 3)
![Power BI Customers & Payments](dashboards/screenshots/powerbi_page3_customers.png)

### 4. Grafana — Real-Time Operational Monitoring (5s Refresh)
![Grafana Live Monitoring](dashboards/screenshots/grafana_live_monitoring.png)

### 5. FastAPI — Interactive Swagger Documentation
![FastAPI Swagger Docs](dashboards/screenshots/api_swagger_docs.png)

---

## 🧮 SQL Analysis (Q1–Q15)

All 15 queries live in [`scripts/analysis_queries.sql`](scripts/analysis_queries.sql) and cover foundational aggregations through advanced window-function analytics.

| Query | Business Question | Key SQL Technique | Result |
| :---: | :--- | :--- | :---: |
| **Q1** | Top 5 Products by Revenue | `JOIN`, `GROUP BY`, `LIMIT` | [View](dashboards/screenshots/Q1.png) |
| **Q2** | Monthly Revenue Trend & MoM Growth % | CTE + `LAG()` Window Function | [View](dashboards/screenshots/Q2.png) |
| **Q3** | Top 10 Customers by Total Spend | Multi-table `JOIN`, `AVG`, `COUNT` | [View](dashboards/screenshots/Q3.png) |
| **Q4** | City-wise Revenue Performance | `COUNT(DISTINCT)`, `GROUP BY` | [View](dashboards/screenshots/Q4.png) |
| **Q5** | Category-wise Performance | `SUM`, `AVG`, `ORDER BY` | [View](dashboards/screenshots/Q5.png) |
| **Q6** | Payment Method Distribution & Share % | Window `SUM() OVER ()` | [View](dashboards/screenshots/Q6.png) |
| **Q7** | **RFM Segmentation** (Recency, Frequency, Monetary) | CTE + `NTILE(5)` Window Scoring | [View](dashboards/screenshots/Q7.png) |
| **Q8** | **Cohort Analysis** (Signup Month Retention) | `LEFT JOIN`, `DATE_TRUNC` | [View](dashboards/screenshots/Q8.png) |
| **Q9** | Monthly Active Customers (MAC) | `DATE_TRUNC`, `COUNT(DISTINCT)` | [View](dashboards/screenshots/Q9.png) |
| **Q10** | Average Order Value (AOV) by Category | `AVG`, `MIN`, `MAX` | [View](dashboards/screenshots/Q10.png) |
| **Q11** | High-Value Customers (Pareto Top 20%) | Nested CTE + `NTILE(5)` + % Share | [View](dashboards/screenshots/Q11.png) |
| **Q12** | Products Never Ordered (Dead Stock) | Anti-Join (`LEFT JOIN ... IS NULL`) | [View](dashboards/screenshots/Q12.png) |
| **Q13** | Customer Order Frequency Distribution | Subquery Aggregation | [View](dashboards/screenshots/Q13.png) |
| **Q14** | City Revenue Contribution (Pareto Cumulative %) | Running `SUM() OVER (ORDER BY ...)` | [View](dashboards/screenshots/Q14.png) |
| **Q15** | Year-over-Year (YoY) Revenue Growth | `EXTRACT(YEAR)` + `LAG()` | [View](dashboards/screenshots/Q15.png) |

<details>
<summary><b>🖼️ Expand Full Q1–Q15 Screenshot Gallery</b></summary>

| Q1 — Top 5 Products | Q2 — Monthly Trend & MoM | Q3 — Top 10 Customers |
| :---: | :---: | :---: |
| ![Q1](dashboards/screenshots/Q1.png) | ![Q2](dashboards/screenshots/Q2.png) | ![Q3](dashboards/screenshots/Q3.png) |

| Q4 — City Revenue | Q5 — Category Performance | Q6 — Payment Distribution |
| :---: | :---: | :---: |
| ![Q4](dashboards/screenshots/Q4.png) | ![Q5](dashboards/screenshots/Q5.png) | ![Q6](dashboards/screenshots/Q6.png) |

| Q7 — RFM Segmentation | Q8 — Cohort Analysis | Q9 — Monthly Active Customers |
| :---: | :---: | :---: |
| ![Q7](dashboards/screenshots/Q7.png) | ![Q8](dashboards/screenshots/Q8.png) | ![Q9](dashboards/screenshots/Q9.png) |

| Q10 — AOV by Category | Q11 — Pareto High-Value | Q12 — Dead Stock Products |
| :---: | :---: | :---: |
| ![Q10](dashboards/screenshots/Q10.png) | ![Q11](dashboards/screenshots/Q11.png) | ![Q12](dashboards/screenshots/Q12.png) |

| Q13 — Order Frequency | Q14 — City Pareto % | Q15 — YoY Growth |
| :---: | :---: | :---: |
| ![Q13](dashboards/screenshots/Q13.png) | ![Q14](dashboards/screenshots/Q14.png) | ![Q15](dashboards/screenshots/Q15.png) |

</details>

---

## 🚀 Setup Guide

### 1. Clone the Repository
```bash
git clone https://github.com/Keshav-Bhardwaj-99/salespulse-analytics.git
cd salespulse-analytics
```

### 2. Create Virtual Environment & Install Dependencies
```bash
python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your PostgreSQL credentials:
```bash
cp .env.example .env
```
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=salespulse
DB_USER=postgres
DB_PASSWORD=your_postgres_password_here
```

### 4. Create Database & 3NF Schema
Create a PostgreSQL database named `salespulse`, then run the schema script:
```bash
psql -U postgres -d salespulse -f scripts/create_tables.sql
```
*(Optional for Grafana live timestamps: if you plan to run `scripts/live_ingest.py`, add a `created_at` column via `ALTER TABLE orders ADD COLUMN IF NOT EXISTS created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;`.)*

### 5. Generate Synthetic Dataset & Run ETL
```bash
python scripts/generate_data.py   # Creates data/raw_sales.csv (50,000 rows)
python scripts/etl.py             # Cleans, normalizes (3NF) & loads into PostgreSQL
```

### 6. Launch the FastAPI Backend
```bash
uvicorn api.main:app --reload
```
- API Root: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`
- DB Health Check: `http://127.0.0.1:8000/health/db`

### 7. Simulate Live Ingestion & Open Dashboards
- **Live Data Stream:** Run `python scripts/live_ingest.py` to append 50 timestamped orders to PostgreSQL.
- **Grafana:** Connect PostgreSQL (`salespulse`) as a data source and configure dashboard refresh to **5s**.
- **Power BI:** Open [`dashboards/salespulse_dashboard.pbix`](dashboards/salespulse_dashboard.pbix) in Power BI Desktop and point the data source to your local PostgreSQL instance.

---

## 🔒 Security Best Practices

- **Zero hardcoded secrets:** All scripts and API modules load credentials via `python-dotenv` from `.env`.
- **Template config included:** `.env.example` documents required variables safely without exposing real credentials.
- **SQL injection protection:** All user-supplied query parameters (`limit`, `start_date`, `end_date`) use SQLAlchemy bind parameters (`:limit`, `:start_date`, `:end_date`).
- **Clean repository hygiene:** `.env`, `venv/`, `__pycache__/`, `data/*.csv`, and deployment helper scripts are strictly git-ignored.

---

## 👨‍💻 Author

**Keshav Bhardwaj**  
Data Engineering • Analytics • Python & PostgreSQL  

[![GitHub](https://img.shields.io/badge/GitHub-Keshav--Bhardwaj--99-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Keshav-Bhardwaj-99)
[![Repository](https://img.shields.io/badge/Repo-salespulse--analytics-4169E1?style=for-the-badge&logo=git&logoColor=white)](https://github.com/Keshav-Bhardwaj-99/salespulse-analytics)

---

<div align="center">
<sub>⭐ If you found this project helpful, feel free to star the repository!</sub>
</div>
