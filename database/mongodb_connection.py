from pymongo import MongoClient
from pymongo.errors import (
    OperationFailure,
    PyMongoError,
    ServerSelectionTimeoutError,
)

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
        username=mongo_user,
        password=mongo_password,
        authSource=mongo_auth_source,
        serverSelectionTimeoutMS=5000,
    )

    return client


def check_connection(client: MongoClient) -> bool:
    try:
        client.admin.command("ping")

        print("🚀 MongoDB connected successfully!")
        return True

    except ServerSelectionTimeoutError:
        print("⏳ MongoDB server unavailable. Connection timed out.")
        return False

    except OperationFailure as error:
        if error.code == 18:
            print("🔐 MongoDB authentication failed.")
        else:
            print("❌ MongoDB operation failed.")

        return False

    except PyMongoError as error:
        print(f"❌ MongoDB connection failed: {error}")
        return False
