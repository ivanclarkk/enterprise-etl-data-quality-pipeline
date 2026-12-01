import logging
import pandas as pd
import requests

def extract_from_api(url: str) -> pd.DataFrame:
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return pd.json_normalize(response.json())
    except Exception as err:
        logging.error("API extract failed: %s", err)
        raise

def extract_from_csv(file_path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path)
    except Exception as err:
        logging.error("CSV extract failed: %s", err)
        raise