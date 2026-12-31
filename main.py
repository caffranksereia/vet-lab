import psycopg

from database.mongodb_connection import (
    check_connection,
    get_mongo_client,
)
from database.postgres_connection import check_postgres_connection, get_postgres_client


def main() -> None:
    # Mongo
    with get_mongo_client() as client:
        mongo_connected: bool = check_connection(client)

    # PostgreSQL
    try:
        with get_postgres_client() as conn:
            postgres_connected: bool = check_postgres_connection(conn)

    except psycopg.OperationalError as error:
        print(f"❌ PostgreSQL connection failed: {error}")
        postgres_connected = False

    if mongo_connected and postgres_connected:
        print("🚀 All databases connected successfully!")


if __name__ == "__main__":
    main()
