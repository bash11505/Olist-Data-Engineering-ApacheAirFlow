# Olist data engineering project

The project loads the CSV files in `Data_Set` into Neon PostgreSQL using
SQLAlchemy. The schema is defined in `postgresql/create_olist_tables.sql`.

## Configure and run

1. Install Python 3.10 or later.
2. Create and activate a virtual environment, then install dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   py -m pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set `DATABASE_URL` to the Neon connection
   string for the target database. Keep `.env` private; it is ignored by Git.
4. From the project root, run the load and connection checks:

   ```powershell
   py -m ingestion.ingest_olist
   py -m ingestion.test_connection
   ```

The loader creates missing tables and indexes, parses the source timestamps as
day-first values, and loads tables in foreign-key order. Keyed tables are
upserted, so rerunning the load updates existing rows. Geolocation rows are
staged and deduplicated against both the source batch and target table. The
schema and all CSV loads run in one transaction; a failure rolls back the full
run and reports the error.

## Tests

Run the local conversion tests without connecting to Neon:

```powershell
py -m unittest discover -s tests -v
```
