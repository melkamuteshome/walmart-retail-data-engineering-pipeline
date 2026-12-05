
import os
from pathlib import Path

import snowflake.connector
from dotenv import load_dotenv


# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


def get_connection():
    """Establish a connection to Snowflake."""

    return snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        authenticator=os.environ["SNOWFLAKE_AUTHENTICATOR"],
        warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
        database=os.environ["SNOWFLAKE_DATABASE"],
        schema=os.environ["SNOWFLAKE_SCHEMA"],
        role=os.environ["SNOWFLAKE_ROLE"]
    )


def test_connection():
    """Verify the Snowflake connection."""

    with get_connection() as conn:
        with conn.cursor() as cursor:

            cursor.execute("""
                SELECT
                    CURRENT_DATABASE(),
                    CURRENT_SCHEMA(),
                    CURRENT_WAREHOUSE(),
                    CURRENT_ROLE()
            """)

            result = cursor.fetchone()

            print("Snowflake connection successful!")
            print("Database:", result[0])
            print("Schema:", result[1])
            print("Warehouse:", result[2])
            print("Role:", result[3])


if __name__ == "__main__":
    test_connection()
