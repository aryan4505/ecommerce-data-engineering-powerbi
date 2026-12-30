-- Monthly delivered revenue
SELECT order_month, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(CASE WHEN order_status='Delivered' THEN sales_amount ELSE 0 END),2) AS delivered_revenue FROM fact_orders GROUP BY order_month ORDER BY order_month;
-- Category profitability
SELECT category, ROUND(SUM(CASE WHEN order_status='Delivered' THEN sales_amount ELSE 0 END),2) AS revenue, ROUND(SUM(CASE WHEN order_status='Delivered' THEN profit ELSE 0 END),2) AS profit FROM fact_orders GROUP BY category ORDER BY revenue DESC;
-- Top 10 customers
SELECT customer_id, city, ROUND(SUM(sales_amount),2) AS revenue FROM fact_orders WHERE order_status='Delivered' GROUP BY customer_id,city ORDER BY revenue DESC LIMIT 10;
