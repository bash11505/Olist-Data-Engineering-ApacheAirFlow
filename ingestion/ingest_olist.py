import csv
import re
import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from sqlalchemy import MetaData, Table, func, select
from sqlalchemy.engine import Connection

from ingestion.database import PROJECT_ROOT, create_database_engine


DATA_DIR = PROJECT_ROOT / "Data_Set"
SCHEMA_FILE = PROJECT_ROOT / "postgresql" / "create_olist_tables.sql"
BATCH_SIZE = 2_000
TABLES = (
    "customers",
    "geolocation",
    "sellers",
    "product_category_name_translation",
    "products",
    "orders",
    "order_items",
    "order_payments",
    "order_reviews",
)

DATETIME_COLUMNS = {
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
    "shipping_limit_date",
    "review_creation_date",
    "review_answer_timestamp",
}
INTEGER_COLUMNS = {
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
    "order_item_id",
    "payment_sequential",
    "payment_installments",
    "review_score",
}
DECIMAL_COLUMNS = {"price", "freight_value", "payment_value"}
FLOAT_COLUMNS = {"geolocation_lat", "geolocation_lng"}
GEOLOCATION_COLUMNS = (
    "geolocation_zip_code_prefix",
    "geolocation_lat",
    "geolocation_lng",
    "geolocation_city",
    "geolocation_state",
)


def convert_value(column_name: str, value: str | None) -> Any:
    if value is None or not value.strip():
        return None

    value = value.strip()
    if column_name in DATETIME_COLUMNS:
        return datetime.strptime(value, "%d-%m-%Y %H:%M")
    if column_name in INTEGER_COLUMNS:
        return int(value)
    if column_name in DECIMAL_COLUMNS:
        return Decimal(value)
    if column_name in FLOAT_COLUMNS:
        return float(value)
    return value


def _read_batches(
    csv_path: Path, columns: tuple[str, ...], batch_size: int = BATCH_SIZE
):
    with csv_path.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            raise ValueError(f"{csv_path.name} is empty or missing a header row.")
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f"{csv_path.name} contains duplicate column names.")

        missing_columns = set(columns) - set(reader.fieldnames)
        extra_columns = set(reader.fieldnames) - set(columns)
        if missing_columns or extra_columns:
            raise ValueError(
                f"{csv_path.name} header mismatch; missing={sorted(missing_columns)}, "
                f"unexpected={sorted(extra_columns)}."
            )

        batch = []
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(
                    f"{csv_path.name} line {line_number} has more fields than its header."
                )
            batch.append(
                {
                    column: convert_value(column, row[column])
                    for column in columns
                }
            )
            if len(batch) == batch_size:
                yield batch
                batch = []

        if batch:
            yield batch


def _create_schema(connection: Connection) -> None:
    schema_sql = SCHEMA_FILE.read_text(encoding="utf-8")
    schema_sql = re.sub(r"--.*?$", "", schema_sql, flags=re.MULTILINE)
    for statement in schema_sql.split(";"):
        statement = statement.strip()
        if statement and statement.upper() not in {"BEGIN", "COMMIT"}:
            connection.exec_driver_sql(statement)


def _reflect_table(connection: Connection, table_name: str) -> Table:
    return Table(table_name, MetaData(), autoload_with=connection)


def _quote(connection: Connection, identifier: str) -> str:
    return connection.dialect.identifier_preparer.quote(identifier)


def _copy_to_stage(
    connection: Connection,
    table_name: str,
    stage_name: str,
    csv_path: Path,
    columns: tuple[str, ...],
) -> int:
    quoted_table = _quote(connection, table_name)
    quoted_stage = _quote(connection, stage_name)
    quoted_columns = ", ".join(_quote(connection, column) for column in columns)
    connection.exec_driver_sql(
        f"CREATE TEMP TABLE {quoted_stage} ON COMMIT DROP AS "
        f"SELECT {quoted_columns} FROM {quoted_table} WITH NO DATA"
    )
    connection.exec_driver_sql(
        f"ALTER TABLE {quoted_stage} "
        "ADD COLUMN _ingest_row_id BIGINT GENERATED ALWAYS AS IDENTITY"
    )

    copy_statement = (
        f"COPY {quoted_stage} ({quoted_columns}) FROM STDIN"
    )
    copied_rows = 0
    driver_connection = connection.connection.driver_connection
    with driver_connection.cursor() as cursor:
        with cursor.copy(copy_statement) as copy:
            for batch in _read_batches(csv_path, columns):
                for row in batch:
                    copy.write_row(tuple(row[column] for column in columns))
                    copied_rows += 1
    return copied_rows


def _load_keyed_table(connection: Connection, table_name: str) -> int:
    table = _reflect_table(connection, table_name)
    csv_columns = tuple(
        column.name for column in table.columns if column.name != "geolocation_id"
    )
    primary_key = [column.name for column in table.primary_key.columns]
    if not primary_key:
        raise ValueError(f"Table {table_name} must have a primary key for safe reruns.")

    stage_name = f"_olist_{table_name}_stage"
    staged_rows = _copy_to_stage(
        connection,
        table_name,
        stage_name,
        DATA_DIR / f"{table_name}.csv",
        csv_columns,
    )
    quoted_stage = _quote(connection, stage_name)
    quoted_table = _quote(connection, table_name)
    selected_columns = ", ".join(
        f"s.{_quote(connection, column)}" for column in csv_columns
    )
    quoted_keys = ", ".join(_quote(connection, column) for column in primary_key)
    stage_keys = ", ".join(
        f"s.{_quote(connection, column)}" for column in primary_key
    )
    update_columns = [
        column
        for column in csv_columns
        if column not in primary_key
    ]
    if update_columns:
        conflict_action = "DO UPDATE SET " + ", ".join(
            f"{_quote(connection, column)} = EXCLUDED.{_quote(connection, column)}"
            for column in update_columns
        )
    else:
        conflict_action = "DO NOTHING"

    statement = f"""
        WITH incoming AS (
            SELECT DISTINCT ON ({stage_keys})
                {selected_columns}
            FROM {quoted_stage} AS s
            ORDER BY {stage_keys}, s._ingest_row_id DESC
        )
        INSERT INTO {quoted_table} ({", ".join(_quote(connection, c) for c in csv_columns)})
        SELECT {", ".join(_quote(connection, c) for c in csv_columns)}
        FROM incoming
        ON CONFLICT ({quoted_keys}) {conflict_action}
    """
    result = connection.exec_driver_sql(statement)
    print(
        f"{table_name}: staged {staged_rows} rows; "
        f"inserted or updated {result.rowcount}"
    )
    return result.rowcount


def _load_geolocation(connection: Connection) -> int:
    table_name = "geolocation"
    stage_name = "_olist_geolocation_stage"
    staged_rows = _copy_to_stage(
        connection,
        table_name,
        stage_name,
        DATA_DIR / "geolocation.csv",
        GEOLOCATION_COLUMNS,
    )
    quoted_columns = ", ".join(
        _quote(connection, column) for column in GEOLOCATION_COLUMNS
    )
    quoted_stage = _quote(connection, stage_name)
    result = connection.exec_driver_sql(
        f"""
        INSERT INTO geolocation ({quoted_columns})
        SELECT {quoted_columns} FROM {quoted_stage}
        EXCEPT
        SELECT {quoted_columns} FROM geolocation
        """
    )
    print(
        f"geolocation: staged {staged_rows} rows; "
        f"inserted {result.rowcount} unique rows"
    )
    return result.rowcount


def ingest() -> None:
    engine = create_database_engine()
    try:
        with engine.begin() as connection:
            _create_schema(connection)
            for table_name in TABLES:
                if table_name == "geolocation":
                    continue
                _load_keyed_table(connection, table_name)
            _load_geolocation(connection)

            print("Post-load row counts:")
            for table_name in TABLES:
                table = _reflect_table(connection, table_name)
                count = connection.execute(
                    select(func.count()).select_from(table)
                ).scalar_one()
                print(f"{table_name}: {count} records")
    finally:
        engine.dispose()


if __name__ == "__main__":
    try:
        ingest()
    except Exception as error:
        print(f"Ingestion failed: {error}", file=sys.stderr)
        raise
