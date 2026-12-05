SELECT
    STORE_ID,
    DEPT_ID,
    COUNT(*) AS RECORD_COUNT

FROM {{ ref('walmart_store_dim') }}

GROUP BY
    STORE_ID,
    DEPT_ID

HAVING COUNT(*) > 1