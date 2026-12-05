SELECT
    STORE_ID,
    DEPT_ID,
    DATE_ID,
    SUM(
        CASE
            WHEN IS_CURRENT = TRUE THEN 1
            ELSE 0
        END
    ) AS CURRENT_VERSIONS

FROM {{ ref('walmart_fact_table') }}

GROUP BY
    STORE_ID,
    DEPT_ID,
    DATE_ID

HAVING SUM(
    CASE
        WHEN IS_CURRENT = TRUE THEN 1
        ELSE 0
    END
) <> 1