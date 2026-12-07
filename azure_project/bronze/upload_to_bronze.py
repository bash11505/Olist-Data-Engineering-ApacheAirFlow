
import csv

from sqlalchemy import text
from azure.core.exceptions import (
    ResourceExistsError,
    ResourceNotFoundError
)

from ingestion.database import (
    create_database_engine,
    connect_with_retry
)
from azure_project.bronze.storage_config import get_filesystem_client


# All 9 Olist tables
TABLES = [
    "customers",
    "geolocation",
    "sellers",
    "product_category_name_translation",
    "products",
    "orders",
    "order_items",
    "order_payments",
    "order_reviews"
]


def upload_to_bronze():

    engine = create_database_engine()
    filesystem = get_filesystem_client()

    try:
        for table in TABLES:

            print("\nProcessing:", table)

            try:
                # Read PostgreSQL data with retry
                with connect_with_retry(engine) as connection:
                    result = connection.execute(
                        text(f"SELECT * FROM {table}")
                    )

                    columns = result.keys()
                    rows = result.fetchall()

                # Create local CSV
                csv_file = f"{table}.csv"

                with open(csv_file, "w", newline="", encoding="utf-8") as file:
                    writer = csv.writer(file)
                    writer.writerow(columns)
                    writer.writerows(rows)

                print("CSV created successfully!")

                # Create Azure directory
                directory_path = f"bronze/{table}"

                try:
                    filesystem.create_directory(directory_path)
                except ResourceExistsError:
                    pass

                # Get Azure file
                directory = filesystem.get_directory_client(directory_path)
                azure_file = directory.get_file_client(csv_file)

                try:
                    azure_file.delete_file()
                except ResourceNotFoundError:
                    pass

                azure_file.create_file()

                # Upload in 1 MB chunks
                offset = 0

                with open(csv_file, "rb") as file:
                    while True:
                        data = file.read(1024 * 1024)

                        if not data:
                            break

                        azure_file.append_data(
                            data=data,
                            offset=offset,
                            length=len(data),
                            timeout=120
                        )

                        offset += len(data)

                        print(
                            "Uploaded:",
                            round(offset / (1024 * 1024), 2),
                            "MB"
                        )

                azure_file.flush_data(offset, timeout=120)

                print(table, "uploaded successfully!")

            except Exception:
                print("Upload failed for:", table)
                raise

        print("\nBronze upload process finished!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    upload_to_bronze()
