SELECT
    F.FACT_VERSION_ID,
    F.STORE_ID,
    F.DEPT_ID,
    F.DATE_ID

FROM {{ ref('walmart_fact_table') }} AS F

LEFT JOIN {{ ref('walmart_store_dim') }} AS D

    ON F.STORE_ID = D.STORE_ID
    AND F.DEPT_ID = D.DEPT_ID

WHERE D.STORE_ID IS NULL