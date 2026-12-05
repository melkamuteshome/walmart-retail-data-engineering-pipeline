{{
    config(
        materialized='incremental',
        unique_key=['STORE_ID', 'DEPT_ID'],
        incremental_strategy='merge',
        merge_exclude_columns=['INSERT_DATE']
    )
}}

SELECT DISTINCT
    d.STORE_ID,
    d.DEPT_ID,
    s.STORE_TYPE,
    s.STORE_SIZE,
    CURRENT_TIMESTAMP() AS INSERT_DATE,
    CURRENT_TIMESTAMP() AS UPDATE_DATE

FROM {{ ref('stg_department') }} d

INNER JOIN {{ ref('stg_stores') }} s
    ON d.STORE_ID = s.STORE_ID