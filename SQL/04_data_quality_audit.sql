-- ===========================================
-- Data Quality Audit
-- ===========================================

SELECT *

FROM data_quality_audit;

SELECT
COUNT(*) AS total_rows
FROM retail_sales;

SELECT

COUNT(*) FILTER (WHERE category IS NULL) category_missing,

COUNT(*) FILTER (WHERE item IS NULL) item_missing,

COUNT(*) FILTER (WHERE revenue IS NULL) revenue_missing

FROM retail_sales;