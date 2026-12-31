from pymongo import MongoClient

from .databases_config import (
    mongo_auth_source,
    mongo_host,
    mongo_password,
    mongo_port,
    mongo_user,
)


def get_mongo_client() -> MongoClient:
    client: MongoClient = MongoClient(
        host=mongo_host,
        port=mongo_port,
        password=mongo_password,
        username=mongo_user,
        authSource=mongo_auth_source,
    )
    print(client.admin.command("ping"))

    print(f"Host: {mongo_host!r}")
    print(f"Port: {mongo_port}")
    print(f"Username: {mongo_user!r}")
    print(f"Auth source: {mongo_auth_source!r}")
    print(f"Password length: {len(mongo_password)}")
    return client


if __name__ == "__main__":
    client: MongoClient = get_mongo_client()
    client.close()
