# Enterprise ETL & Data Quality Validation Pipeline

Modular Python and SQL pipeline that ingests operational and billing records, standardizes keys, detects data quality and revenue exceptions (`IS NULL`, duplicate IDs, and cross-table mismatches), and loads verified records into an analytics-ready warehouse table.

## Pipeline Modules
- `config.py` — Database connection settings, rule thresholds, and file paths
- `extract.py` — Data ingestion from CSVs and RESTful APIs with error logging
- `transform.py` — Python standardization + SQL validation and reconciliation (`LEFT JOIN`, `CASE WHEN`)
- `load.py` — Warehouse table loading and exception audit report export
- `main.py` — End-to-end pipeline orchestration

## How to Run
```bash
pip install pandas openpyxl requests
python main.py
```