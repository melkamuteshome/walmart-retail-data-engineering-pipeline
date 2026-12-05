
import pandas as pd

from connection import get_connection


def execute_query(query):
    """Execute a Snowflake query and return a DataFrame."""

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)

            rows = cursor.fetchall()
            columns = [col[0] for col in cursor.description]

            return pd.DataFrame(rows, columns=columns)


if __name__ == "__main__":

    query = """
        SELECT
            TABLE_SCHEMA,
            TABLE_NAME,
            TABLE_TYPE
        FROM WALMART_DB.INFORMATION_SCHEMA.TABLES
        WHERE TABLE_NAME IN (
            'WALMART_DATE_DIM',
            'WALMART_STORE_DIM',
            'WALMART_FACT_TABLE'
        )
        ORDER BY TABLE_NAME
    """

    df = execute_query(query)

    print("\nWalmart analytical models:")
    print(df.to_string(index=False))
