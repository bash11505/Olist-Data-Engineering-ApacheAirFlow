{{ config(materialized='table') }}

SELECT
    DATE(o.order_purchase_timestamp) AS order_date,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS total_customers,
    SUM(i.price) AS total_sales,
    SUM(i.freight_value) AS total_freight,
    SUM(i.price + i.freight_value) AS total_revenue
FROM {{ ref('fact_orders') }} o
JOIN {{ ref('fact_order_items') }} i
    ON o.order_id = i.order_id
GROUP BY DATE(o.order_purchase_timestamp)