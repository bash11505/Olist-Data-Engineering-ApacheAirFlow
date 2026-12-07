{{ config(materialized='table') }}

SELECT
    order_status,
    COUNT(DISTINCT order_id) AS total_orders,
    AVG(delivery_days) AS average_delivery_days,
    MIN(delivery_days) AS minimum_delivery_days,
    MAX(delivery_days) AS maximum_delivery_days
FROM {{ ref('fact_orders') }}
GROUP BY order_status