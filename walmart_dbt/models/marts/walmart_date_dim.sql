{{
    config(
        materialized='incremental',
        unique_key='DATE_ID',
        incremental_strategy='merge',
        merge_exclude_columns=['INSERT_DATE']
    )
}}

SELECT
    TO_NUMBER(TO_CHAR(SALES_DATE, 'YYYYMMDD')) AS DATE_ID,
    SALES_DATE AS DATE,
    IS_HOLIDAY AS ISHOLIDAY,
    CURRENT_TIMESTAMP() AS INSERT_DATE,
    CURRENT_TIMESTAMP() AS UPDATE_DATE

FROM {{ ref('stg_department') }}

GROUP BY SALES_DATE, IS_HOLIDAY