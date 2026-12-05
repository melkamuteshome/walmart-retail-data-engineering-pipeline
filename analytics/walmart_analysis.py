
import pandas as pd

from data_loader import execute_query


def load_walmart_data():
    """Load current Walmart records for business analytics."""

    query = """
        SELECT
            F.*,
            D.DATE AS SALES_DATE,
            D.ISHOLIDAY AS HOLIDAY_FLAG,
            S.STORE_TYPE

        FROM WALMART_DB.STAGING.WALMART_FACT_TABLE F

        INNER JOIN WALMART_DB.STAGING.WALMART_DATE_DIM D
            ON F.DATE_ID = D.DATE_ID

        INNER JOIN WALMART_DB.STAGING.WALMART_STORE_DIM S
            ON F.STORE_ID = S.STORE_ID
            AND F.DEPT_ID = S.DEPT_ID

        WHERE F.IS_CURRENT = TRUE
    """

    df = execute_query(query)

    df["SALES_DATE"] = pd.to_datetime(df["SALES_DATE"])

    return df


if __name__ == "__main__":

    df = load_walmart_data()

    print("\nWalmart analytical dataset loaded successfully!")

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst five records:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())
