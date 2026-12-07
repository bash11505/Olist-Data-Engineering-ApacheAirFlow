{{ config(materialized='table') }}

WITH dates AS (
    SELECT
        EXPLODE(
            SEQUENCE(
                TO_DATE('2016-01-01'),
                TO_DATE('2018-12-31'),
                INTERVAL 1 DAY
            )
        ) AS date_day
)

SELECT
    date_day,
    YEAR(date_day) AS year,
    QUARTER(date_day) AS quarter,
    MONTH(date_day) AS month,
    DAY(date_day) AS day,
    DAYOFWEEK(date_day) AS day_of_week,
    DATE_FORMAT(date_day, 'MMMM') AS month_name
FROM dates