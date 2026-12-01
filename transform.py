import sqlite3
import pandas as pd
from config import CONFIG

def transform_and_validate(orders_df: pd.DataFrame, billing_df: pd.DataFrame):
    orders_df = orders_df.copy()
    billing_df = billing_df.copy()

    orders_df["order_id"] = orders_df["order_id"].astype(str).str.strip().str.upper()
    billing_df["order_id"] = billing_df["order_id"].astype(str).str.strip().str.upper()
    orders_df["amount"] = pd.to_numeric(orders_df["amount"], errors="coerce")

    orders_df = orders_df.drop_duplicates(subset=["order_id"])

    conn = sqlite3.connect(CONFIG["db_conn"])
    orders_df.to_sql("orders", conn, index=False, if_exists="replace")
    billing_df.to_sql("billing", conn, index=False, if_exists="replace")

    sql = """
    SELECT
        o.order_id,
        o.amount AS order_amount,
        b.amount AS billed_amount,
        o.pod_signed,
        CASE
            WHEN o.amount IS NULL OR o.amount <= 0 THEN 'ERROR: Invalid Amount'
            WHEN o.pod_signed IS NULL THEN 'HOLD: Missing POD'
            WHEN b.order_id IS NULL THEN 'LEAK: Unbilled Order'
            WHEN o.amount <> b.amount THEN 'LEAK: Amount Mismatch'
            ELSE 'CLEAN'
        END AS dq_status
    FROM orders o
    LEFT JOIN billing b ON o.order_id = b.order_id;
    """
    audited = pd.read_sql_query(sql, conn)
    conn.close()

    clean_df = audited[audited["dq_status"] == "CLEAN"].copy()
    exceptions_df = audited[audited["dq_status"] != "CLEAN"].copy()
    return clean_df, exceptions_df