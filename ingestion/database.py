
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from sqlalchemy.engine import Engine
from sqlalchemy.exc import OperationalError


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def create_database_engine() -> Engine:

    load_dotenv(PROJECT_ROOT / ".env")

    database_url = os.getenv("DATABASE_URL", "").strip()

    if not database_url:
        raise RuntimeError(
            "DATABASE_URL is not set. Check the project .env file."
        )

    url: URL = make_url(database_url)

    if url.drivername in {
        "postgres",
        "postgresql",
        "postgresql+psycopg"
    }:
        url = url.set(drivername="postgresql+psycopg2")

    engine = create_engine(
        url,
        pool_pre_ping=True,
        connect_args={"connect_timeout": 30}
    )

    return engine


def connect_with_retry(engine, retries=5):

    for attempt in range(1, retries + 1):

        try:
            return engine.connect()

        except OperationalError as error:

            print(f"Database connection attempt {attempt} failed: {error}")

            if attempt == retries:
                raise

            wait_time = attempt * 5

            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
