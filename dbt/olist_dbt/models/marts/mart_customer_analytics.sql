{{ config(materialized='table') }}

SELECT
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(i.price) AS total_spent,
    SUM(i.freight_value) AS total_freight,
    SUM(i.price + i.freight_value) AS total_revenue,
    AVG(i.price) AS average_item_price
FROM {{ ref('dim_customers') }} c
LEFT JOIN {{ ref('fact_orders') }} o
    ON c.customer_id = o.customer_id
LEFT JOIN {{ ref('fact_order_items') }} i
    ON o.order_id = i.order_id
GROUP BY
    c.customer_unique_id,
    c.customer_city,
    c.customer_state
    