{{ config(materialized='view') }}

SELECT
    STORE::INTEGER AS STORE_ID,
    UPPER(TRIM(TYPE)) AS STORE_TYPE,
    SIZE::INTEGER AS STORE_SIZE

FROM {{ source('walmart_raw', 'stores_raw') }}