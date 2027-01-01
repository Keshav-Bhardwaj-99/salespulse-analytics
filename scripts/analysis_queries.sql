-- ============================================================
-- SalesPulse: SQL Analysis Queries
-- Ye 15 queries business insights nikaalti hain
-- Har query ka result screenshot lo (GitHub README ke liye)
-- ============================================================

-- ============================================================
-- Q1: Top 5 Products by Revenue
-- Kaunse products sabse zyada paise kama rahe hain?
-- ============================================================
SELECT p.product_name, p.category,
       ROUND(SUM(o.total_amount), 2) AS total_revenue,
       SUM(o.quantity) AS units_sold
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY total_revenue DESC
LIMIT 5;

-- ============================================================
-- Q2: Monthly Revenue Trend with MoM Growth (Window Function)
-- Har mahine ki revenue + pichle mahine se kitna % badha/ghata
-- ============================================================
WITH monthly AS (
    SELECT DATE_TRUNC('month', order_date) AS month,
           SUM(total_amount) AS revenue
    FROM orders
    GROUP BY 1
)
SELECT month,
       ROUND(revenue, 2) AS revenue,
       ROUND(LAG(revenue) OVER (ORDER BY month), 2) AS prev_month_revenue,
       ROUND(
           (revenue - LAG(revenue) OVER (ORDER BY month))
           / NULLIF(LAG(revenue) OVER (ORDER BY month), 0) * 100,
           2
       ) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- ============================================================
-- Q3: Top 10 Customers by Total Spend
-- Sabse zyada kharch karne wale customers
-- ============================================================
SELECT c.customer_name, c.city,
       ROUND(SUM(o.total_amount), 2) AS total_spent,
       COUNT(o.order_id) AS order_count,
       ROUND(AVG(o.total_amount), 2) AS avg_order_value
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_name, c.city
ORDER BY total_spent DESC
LIMIT 10;

-- ============================================================
-- Q4: City-wise Revenue Performance
-- Kaunse shehar sabse zyada revenue de rahe hain?
-- ============================================================
SELECT c.city,
       ROUND(SUM(o.total_amount), 2) AS revenue,
       COUNT(o.order_id) AS total_orders,
       COUNT(DISTINCT o.customer_id) AS unique_customers
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY revenue DESC;

-- ============================================================
-- Q5: Category-wise Performance
-- Kaunsi category sabse profitable hai?
-- ============================================================
SELECT p.category,
       ROUND(SUM(o.total_amount), 2) AS revenue,
       SUM(o.quantity) AS units_sold,
       ROUND(AVG(o.total_amount), 2) AS avg_order_value
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- ============================================================
-- Q6: Payment Method Distribution
-- Customers kaunse payment method zyada use karte hain?
-- ============================================================
SELECT payment_method,
       COUNT(*) AS order_count,
       ROUND(SUM(total_amount), 2) AS revenue,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS pct_of_orders
FROM orders
GROUP BY payment_method
ORDER BY order_count DESC;

-- ============================================================
-- Q7: RFM Segmentation (Advanced - CV mein highlight karo!)
-- Recency, Frequency, Monetary score har customer ka
-- ============================================================
WITH rfm AS (
    SELECT customer_id,
           MAX(order_date) AS last_order_date,
           COUNT(*) AS frequency,
           ROUND(SUM(total_amount), 2) AS monetary
    FROM orders
    GROUP BY customer_id
)
SELECT customer_id,
       last_order_date,
       frequency,
       monetary,
       NTILE(5) OVER (ORDER BY monetary DESC) AS r_score,
       NTILE(5) OVER (ORDER BY frequency DESC) AS f_score,
       NTILE(5) OVER (ORDER BY last_order_date DESC) AS m_score
FROM rfm
ORDER BY monetary DESC
LIMIT 20;

-- ============================================================
-- Q8: Cohort Analysis (Customer Retention)
-- Har signup month ke customers ne kitne orders kiye
-- ============================================================
SELECT DATE_TRUNC('month', c.signup_date) AS cohort_month,
       COUNT(DISTINCT c.customer_id) AS total_customers,
       COUNT(o.order_id) AS total_orders,
       ROUND(SUM(o.total_amount), 2) AS total_revenue
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY 1
ORDER BY 1;

-- ============================================================
-- Q9: Monthly Active Customers
-- Har mahine kitne unique customers ne order kiya?
-- ============================================================
SELECT DATE_TRUNC('month', order_date) AS month,
       COUNT(DISTINCT customer_id) AS active_customers,
       COUNT(*) AS total_orders
FROM orders
GROUP BY 1
ORDER BY 1;

-- ============================================================
-- Q10: Average Order Value (AOV) by Category
-- ============================================================
SELECT p.category,
       ROUND(AVG(o.total_amount), 2) AS avg_order_value,
       ROUND(MIN(o.total_amount), 2) AS min_order,
       ROUND(MAX(o.total_amount), 2) AS max_order
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY avg_order_value DESC;

-- ============================================================
-- Q11: High-Value Customers (Top 20% by Revenue)
-- Pareto principle: 20% customers, 80% revenue
-- ============================================================
WITH customer_revenue AS (
    SELECT customer_id, SUM(total_amount) AS total_spent
    FROM orders
    GROUP BY customer_id
),
ranked AS (
    SELECT customer_id, total_spent,
           NTILE(5) OVER (ORDER BY total_spent DESC) AS quintile
    FROM customer_revenue
)
SELECT quintile,
       COUNT(*) AS customer_count,
       ROUND(SUM(total_spent), 2) AS total_revenue,
       ROUND(SUM(total_spent) * 100.0 / SUM(SUM(total_spent)) OVER (), 2) AS revenue_pct
FROM ranked
GROUP BY quintile
ORDER BY quintile;

-- ============================================================
-- Q12: Products Never Ordered (Dead Stock)
-- Kaunse products ek bhi baar nahi bike?
-- ============================================================
SELECT p.product_id, p.product_name, p.category
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id
WHERE o.order_id IS NULL;

-- ============================================================
-- Q13: Customer Order Frequency Distribution
-- Kitne customers ne 1 order, 2 orders, 5+ orders kiye?
-- ============================================================
SELECT order_count,
       COUNT(*) AS customer_count
FROM (
    SELECT customer_id, COUNT(*) AS order_count
    FROM orders
    GROUP BY customer_id
) t
GROUP BY order_count
ORDER BY order_count;

-- ============================================================
-- Q14: Revenue Contribution by City (Pareto Analysis)
-- Kaunse shehar sabse zyada revenue de rahe hain + cumulative %
-- ============================================================
WITH city_rev AS (
    SELECT c.city, SUM(o.total_amount) AS revenue
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    GROUP BY c.city
)
SELECT city,
       ROUND(revenue, 2) AS revenue,
       ROUND(revenue * 100.0 / SUM(revenue) OVER (), 2) AS pct_of_total,
       ROUND(SUM(revenue) OVER (ORDER BY revenue DESC) * 100.0 / SUM(revenue) OVER (), 2) AS cumulative_pct
FROM city_rev
ORDER BY revenue DESC;

-- ============================================================
-- Q15: Year-over-Year Growth
-- Har saal ki revenue + pichle saal se growth
-- ============================================================
WITH yearly AS (
    SELECT EXTRACT(YEAR FROM order_date) AS year,
           ROUND(SUM(total_amount), 2) AS revenue
    FROM orders
    GROUP BY 1
)
SELECT year,
       revenue,
       ROUND(LAG(revenue) OVER (ORDER BY year), 2) AS prev_year_revenue,
       ROUND(
           (revenue - LAG(revenue) OVER (ORDER BY year))
           / NULLIF(LAG(revenue) OVER (ORDER BY year), 0) * 100,
           2
       ) AS yoy_growth_pct
FROM yearly
ORDER BY year;