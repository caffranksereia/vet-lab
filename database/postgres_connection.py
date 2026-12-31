import psycopg
from psycopg import Connection
from psycopg.rows import TupleRow

from .databases_config import (
    postgres_db,
    postgres_host,
    postgres_password,
    postgres_port,
    postgres_user,
)


def get_postgres_client() -> Connection:
    conn: Connection = psycopg.connect(
        host=postgres_host,
        port=postgres_port,
        dbname=postgres_db,
        user=postgres_user,
        password=postgres_password,
        connect_timeout=5,
    )

    return conn


def check_postgres_connection(conn: Connection) -> bool:
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            result: TupleRow | None = cur.fetchone()

            if result is not None and result[0] == 1:
                print("🚀 PostgreSQL connected successfully!")
                return True

            return False

    except psycopg.Error as error:
        print(f"❌ PostgreSQL connection failed: {error}")
        return False
