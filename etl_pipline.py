import requests
import logging
import pandas as pd
from sqlalchemy import create_engine

logging.basicConfig(
    level=logging.INFO,
    format=  "%(asctime)s-%(levelname)s-%(message)s",
    handlers=[logging.FileHandler("pipeline.log"),
    logging.StreamHandler()
    ]
)

def extract_users(url):
    try:
        response = requests.get(url,timeout=5)
        if response.status_code == 200:
            logging.info("api_added")
            data = response.json()
            return data
        else:
            logging.error(f"API Return Status {response.status_code}")
            return []
    except requests.exceptions.RequestException:
        logging.exception("API Failed")
        return []


def transform_users(raw_users):
    clean_rows = []
    for user in raw_users:
        clean_rows.append({
            "id" : user.get("id"),
            "name" : user.get("name", "Unknown").strip().title(),
            "email" : user.get("email", "Unknown").strip().lower(),
            "city" :user.get("address",{}).get("city", "Unknown").strip().title()

        })
    df = pd.DataFrame(clean_rows)
    df = df.drop_duplicates(subset=["id"])
    logging.info(f"Transformed {len(df)} users")
    return df


def load_users(df):
    engine = create_engine("postgresql+psycopg2://postgres:eesuf7780136813@localhost:5432/python_pratic")
    try:
        df.to_sql("api_users", engine,if_exists = "replace",index=False)
        logging.info(f"Loaded {len(df)} users into PostgresSQL")
    except Exception:
        logging.exception("Database load failed")

if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com/users"
    raw = extract_users(url)
    if raw:
        clean_df = transform_users(raw)
        load_users(clean_df)