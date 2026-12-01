import pandas as pd
from transform import transform_and_validate

def test_pipeline_catches_all_leaks():
    orders = pd.DataFrame([
        {"order_id": "ord-101", "amount": 500.0, "pod_signed": "Yes"},
        {"order_id": "ORD-102", "amount": 750.0, "pod_signed": "Yes"},
        {"order_id": "ORD-103", "amount": 600.0, "pod_signed": None},
        {"order_id": "ORD-104", "amount": 420.0, "pod_signed": "Yes"},
        {"order_id": "ORD-101", "amount": 500.0, "pod_signed": "Yes"},
    ])
    billing = pd.DataFrame([
        {"order_id": "ORD-101", "amount": 500.0},
        {"order_id": "ORD-102", "amount": 700.0},
        {"order_id": "ORD-103", "amount": 600.0},
    ])

    clean_df, exceptions_df = transform_and_validate(orders, billing)
    assert len(clean_df) == 1
    assert len(exceptions_df) == 3