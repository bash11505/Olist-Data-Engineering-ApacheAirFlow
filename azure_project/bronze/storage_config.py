
import os
from pathlib import Path

from dotenv import load_dotenv
from azure.storage.filedatalake import DataLakeServiceClient

# Load project .env file
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# Azure settings
CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
FILESYSTEM_NAME = os.getenv("AZURE_STORAGE_FILESYSTEM")


# Connect to Azure
def get_storage_client():
    return DataLakeServiceClient.from_connection_string(
        CONNECTION_STRING,
        connection_timeout=60,
        read_timeout=300,
        retry_total=5,
        retry_connect=5,
        retry_read=0,
        retry_status=5
    )


# Connect to the container
def get_filesystem_client():
    storage = get_storage_client()

    return storage.get_file_system_client(
        file_system=FILESYSTEM_NAME
    )


# Test connection
def test_storage_connection():
    filesystem = get_filesystem_client()

    print("Azure connection successful!")
    print("Container:", FILESYSTEM_NAME)


if __name__ == "__main__":
    test_storage_connection()
