-- Retail Sales Exploratory Data Analysis Queries (SQLite)

-- 1. Overall KPIs: Total Orders, Total Revenue, Total Profit, Average Order Value
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(quantity * unit_price * (1 - discount)), 2) AS avg_order_value
FROM retail_sales;

-- 2. Monthly Revenue & Profit Trend
SELECT
    SUBSTR(order_date, 1, 7) AS year_month,
    COUNT(*) AS orders,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM retail_sales
GROUP BY year_month
ORDER BY year_month;

-- 3. Category Performance & Profit Margin
SELECT
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(100.0 * SUM(profit) / SUM(quantity * unit_price * (1 - discount)), 2) AS profit_margin_pct
FROM retail_sales
GROUP BY category
ORDER BY revenue DESC;

-- 4. Regional Sales Breakdown
SELECT
    region,
    COUNT(*) AS orders,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit
FROM retail_sales
GROUP BY region
ORDER BY revenue DESC;

-- 5. Top 5 Products by Revenue
SELECT
    product_name,
    category,
    SUM(quantity) AS total_units,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS revenue
FROM retail_sales
GROUP BY product_name, category
ORDER BY revenue DESC
LIMIT 5;

-- 6. Customer Segment Summary
SELECT
    segment,
    COUNT(*) AS orders,
    ROUND(SUM(quantity * unit_price * (1 - discount)), 2) AS revenue,
    ROUND(AVG(quantity * unit_price * (1 - discount)), 2) AS avg_order_value
FROM retail_sales
GROUP BY segment
ORDER BY revenue DESC;