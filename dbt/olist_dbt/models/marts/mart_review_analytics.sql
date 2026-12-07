{{ config(materialized='table') }}

SELECT
    review_score,
    COUNT(*) AS total_reviews,
    COUNT(DISTINCT order_id) AS total_orders
FROM {{ ref('fact_reviews') }}
GROUP BY review_score