{{ config(materialized='table') }}

SELECT
    p.product_id,
    p.product_category_name_english,
    COUNT(DISTINCT i.order_id) AS total_orders,
    COUNT(i.order_item_id) AS total_items_sold,
    SUM(i.price) AS total_sales,
    SUM(i.freight_value) AS total_freight,
    SUM(i.price + i.freight_value) AS total_revenue
FROM {{ ref('dim_products') }} p
LEFT JOIN {{ ref('fact_order_items') }} i
    ON p.product_id = i.product_id
GROUP BY
    p.product_id,
    p.product_category_name_english