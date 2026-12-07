{{ config(materialized='table') }}

SELECT
    payment_type,
    COUNT(*) AS total_payments,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(payment_value) AS total_payment_value,
    AVG(payment_value) AS average_payment_value,
    AVG(payment_installments) AS average_installments
FROM {{ ref('fact_payments') }}
GROUP BY payment_type