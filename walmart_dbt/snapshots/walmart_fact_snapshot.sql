{% snapshot walmart_fact_snapshot %}

{{
    config(
        target_database='WALMART_DB',
        target_schema='STAGING',
        unique_key='BUSINESS_KEY',
        strategy='check',
        check_cols='all'
    )
}}

SELECT
    CONCAT(
        STORE_ID, '-',
        DEPT_ID, '-',
        DATE_ID
    ) AS BUSINESS_KEY,

    STORE_ID,
    DEPT_ID,
    DATE_ID,
    STORE_SIZE,
    WEEKLY_SALES AS STORE_WEEKLY_SALES,
    FUEL_PRICE,
    TEMPERATURE,
    UNEMPLOYMENT,
    CPI,
    MARKDOWN1,
    MARKDOWN2,
    MARKDOWN3,
    MARKDOWN4,
    MARKDOWN5

FROM {{ ref('int_walmart_sales') }}

{% endsnapshot %}