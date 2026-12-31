from database.mongodb_connection import (
    check_connection,
    get_mongo_client,
)


def main() -> None:
    with get_mongo_client() as client:
        is_connected: bool = check_connection(client)

        if not is_connected:
            return


if __name__ == "__main__":
    main()
