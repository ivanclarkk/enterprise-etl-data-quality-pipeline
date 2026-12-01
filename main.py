import logging
from extract import extract_from_csv
from transform import transform_and_validate
from load import load_outputs

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def run():
    orders_df = extract_from_csv("orders.csv")
    billing_df = extract_from_csv("billing.csv")
    clean_df, exceptions_df = transform_and_validate(orders_df, billing_df)
    load_outputs(clean_df, exceptions_df)

if __name__ == "__main__":
    run()