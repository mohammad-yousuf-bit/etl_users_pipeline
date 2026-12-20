# ETL Users Pipeline (Python + PostgreSQL)

A beginner-friendly end-to-end ETL pipeline that extracts user data from a live REST API, cleans and flattens nested JSON with Pandas, and loads it into PostgreSQL.

## Pipeline Steps
1. **Extract:** Fetches user records from `jsonplaceholder.typicode.com/users` using `requests` (with timeout and error handling).
2. **Transform:** Flattens nested `address.city`, cleans text fields (`strip`, `title`, `lower`), and removes duplicate IDs using `pandas`.
3. **Load:** Loads the cleaned table into PostgreSQL (`api_users`) using `sqlalchemy` and `psycopg2`.
4. **Logging:** Records timestamped `INFO` and `ERROR` logs to both console and `pipeline.log`.

## How to Run
1. Install libraries:
   `pip install -r requirements.txt`
2. Update your PostgreSQL connection string in `etl_pipeline.py`.
3. Run the pipeline:
   `python etl_pipeline.py`