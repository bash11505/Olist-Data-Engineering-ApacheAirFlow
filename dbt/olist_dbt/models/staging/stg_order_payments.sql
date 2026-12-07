{{ config(materialized='view') }}

SELECT
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value,
    installment_valid
FROM {{ source('olist_silver', 'order_payments') }}
