{{ config(materialized='view') }}

SELECT
    STORE::INTEGER AS STORE_ID,
    DEPT::INTEGER AS DEPT_ID,
    DATE::DATE AS SALES_DATE,
    WEEKLY_SALES::NUMBER(18,2) AS WEEKLY_SALES,
    ISHOLIDAY::BOOLEAN AS IS_HOLIDAY

FROM {{ source('walmart_raw', 'department_raw') }}