import os

from dotenv import load_dotenv

load_dotenv()


def get_port(env_name: str, default: int) -> int:
    try:
        port: int = int(os.getenv(env_name, default))
    except ValueError as ve:
        raise ValueError(f"{env_name} must be a valid integer.") from ve
    if not 1 <= port <= 65535:
        raise ValueError(f"{env_name} must be between 1 and 65535.")

    return port


def get_required_env(env_name: str) -> str:
    value: str | None = os.getenv(env_name)
    if not value or not value.strip():
        raise ValueError(f"{env_name} is required")

    return value


postgres_host: str = get_required_env("POSTGRES_HOST")
postgres_db: str = get_required_env("POSTGRES_DB")
postgres_user: str = get_required_env("POSTGRES_USER")
postgres_password: str = get_required_env("POSTGRES_PASSWORD")
postgres_port: int = get_port("POSTGRES_PORT", 5433)

mongo_host: str = get_required_env("MONGO_HOST")
mongo_db: str = get_required_env("MONGO_DB")
mongo_user: str = get_required_env("MONGO_USER")
mongo_auth_source: str = get_required_env("MONGO_AUTH_SOURCE")
mongo_password: str = get_required_env("MONGO_PASSWORD")
mongo_port: int = get_port("MONGO_PORT", 27017)
