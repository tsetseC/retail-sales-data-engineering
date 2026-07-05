-- ===========================================
-- Monthly Sales
-- ===========================================

CREATE OR REPLACE VIEW vw_monthly_sales AS

SELECT

    year,
    month,
    month_name,

    SUM(revenue) total_revenue,
    SUM(quantity) total_quantity,
    COUNT(*) total_transactions

FROM retail_sales

GROUP BY

year,
month,
month_name

ORDER BY

year,
month;


-- ===========================================
-- Product Performance
-- ===========================================

CREATE OR REPLACE VIEW vw_product_performance AS

SELECT

item,

SUM(quantity) quantity_sold,

SUM(revenue) total_revenue

FROM retail_sales

GROUP BY item

ORDER BY total_revenue DESC;

-- ===========================================
-- Category Performance
-- ===========================================

CREATE OR REPLACE VIEW vw_category_performance AS

SELECT

category,

SUM(quantity) quantity_sold,

SUM(revenue) total_revenue

FROM retail_sales

GROUP BY category

ORDER BY total_revenue DESC;

-- ===========================================
-- Location Performance
-- ===========================================

CREATE OR REPLACE VIEW vw_location_performance AS

SELECT

location,

SUM(revenue) total_revenue,

COUNT(*) transactions

FROM retail_sales

GROUP BY location

ORDER BY total_revenue DESC;