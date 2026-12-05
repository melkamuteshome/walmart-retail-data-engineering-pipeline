{{ config(materialized='view') }}

WITH department AS (

    SELECT *
    FROM {{ ref('stg_department') }}

),

stores AS (

    SELECT *
    FROM {{ ref('stg_stores') }}

),

fact AS (

    SELECT *
    FROM {{ ref('stg_fact') }}

),

joined AS (

    SELECT

        -- Business keys
        d.STORE_ID,
        d.DEPT_ID,
        d.SALES_DATE,

        -- Date surrogate key
        TO_NUMBER(
            TO_CHAR(d.SALES_DATE, 'YYYYMMDD')
        ) AS DATE_ID,

        -- Store attributes
        s.STORE_TYPE,
        s.STORE_SIZE,

        -- Sales information
        d.WEEKLY_SALES,
        d.IS_HOLIDAY,

        -- Weather and economic indicators
        f.TEMPERATURE,
        f.FUEL_PRICE,
        f.CPI,
        f.UNEMPLOYMENT,

        -- Promotional markdowns
        f.MARKDOWN1,
        f.MARKDOWN2,
        f.MARKDOWN3,
        f.MARKDOWN4,
        f.MARKDOWN5

    FROM department d

    LEFT JOIN stores s
        ON d.STORE_ID = s.STORE_ID

    LEFT JOIN fact f
        ON d.STORE_ID = f.STORE_ID
        AND d.SALES_DATE = f.SALES_DATE

)

SELECT *
FROM joined