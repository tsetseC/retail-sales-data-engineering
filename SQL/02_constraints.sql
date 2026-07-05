-- ===========================================
-- Constraints & Performance
-- ===========================================

ALTER TABLE retail_sales
ADD PRIMARY KEY (transaction_id);

CREATE INDEX idx_transaction_date
ON retail_sales(transaction_date);

CREATE INDEX idx_category
ON retail_sales(category);

CREATE INDEX idx_location
ON retail_sales(location);

CREATE INDEX idx_payment
ON retail_sales(payment_method);

CREATE INDEX idx_customer
ON retail_sales(customer_id);