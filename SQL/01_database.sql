-- ===========================================
-- RetailPulse BI
-- Database Creation Script
-- ===========================================

DROP TABLE IF EXISTS retail_sales CASCADE;
DROP TABLE IF EXISTS data_quality_audit CASCADE;

CREATE TABLE retail_sales (

    transaction_id      VARCHAR(50),
    customer_id         VARCHAR(50),
    category            VARCHAR(100),
    item                VARCHAR(255),
    price_per_unit      NUMERIC(10,2),
    quantity            INTEGER,
    revenue             NUMERIC(12,2),
    payment_method      VARCHAR(50),
    location            VARCHAR(50),
    transaction_date    DATE,
    discount_applied    VARCHAR(10),
    year                INTEGER,
    month               INTEGER,
    month_name          VARCHAR(20)

);

CREATE TABLE data_quality_audit(

    metric VARCHAR(100),
    value INTEGER

);