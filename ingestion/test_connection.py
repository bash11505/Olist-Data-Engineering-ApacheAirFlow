from sqlalchemy import MetaData, Table, func, select, text

from ingestion.database import create_database_engine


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


def main() -> None:
    engine = create_database_engine()
    try:
        with engine.connect() as connection:
            database_name = connection.execute(
                text("SELECT current_database()")
            ).scalar_one()
            print(f"Connected to PostgreSQL database: {database_name}")

            metadata = MetaData()
            for table_name in TABLES:
                table = Table(table_name, metadata, autoload_with=connection)
                count = connection.execute(
                    select(func.count()).select_from(table)
                ).scalar_one()
                print(f"{table_name}: {count} records")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()