import logging
import sqlite3
import pandas as pd
from config import CONFIG

def load_outputs(clean_df: pd.DataFrame, exceptions_df: pd.DataFrame):
    conn = sqlite3.connect(CONFIG["db_conn"])
    clean_df.to_sql(CONFIG["target_fact_table"], conn, index=False, if_exists="append")
    conn.close()

    exceptions_df.to_excel("daily_exceptions.xlsx", index=False)
    logging.info("Loaded %d clean rows | Flagged %d exceptions", len(clean_df), len(exceptions_df))