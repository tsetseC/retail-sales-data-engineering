SELECT

item,

SUM(revenue) revenue

FROM retail_sales

GROUP BY item

ORDER BY revenue DESC

LIMIT 10;

--category

SELECT

category,

SUM(revenue) revenue

FROM retail_sales

GROUP BY category

ORDER BY revenue DESC;

--month

SELECT

year,
month_name,

SUM(revenue) revenue

FROM retail_sales

GROUP BY year,month,month_name

ORDER BY year,month;


--payment method

SELECT

payment_method,

SUM(revenue) revenue

FROM retail_sales

GROUP BY payment_method;



--location

SELECT

location,

SUM(revenue) revenue

FROM retail_sales

GROUP BY location;


--monthly transaction
SELECT

year,
month_name,

COUNT(*) transactions

FROM retail_sales

GROUP BY year,month,month_name

ORDER BY year,month;


--monthly qty sold
SELECT

year,
month_name,

SUM(quantity) quantity_sold

FROM retail_sales

GROUP BY year,month,month_name

ORDER BY year,month;

--top customers
SELECT

customer_id,

SUM(revenue) revenue

FROM retail_sales

GROUP BY customer_id

ORDER BY revenue DESC

LIMIT 20;