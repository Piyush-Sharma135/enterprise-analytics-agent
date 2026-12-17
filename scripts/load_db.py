"""One-time CSV-to-DuckDB loader script."""
from pathlib import Path
import duckdb

# Default if you extracted the zip into data/raw/
DATA_DIR = Path("data/raw")

# If you used kagglehub instead, replace DATA_DIR above with:
# import kagglehub
# DATA_DIR = Path(kagglehub.dataset_download("olistbr/brazilian-ecommerce"))

TABLES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
}

con = duckdb.connect("data/analytics.duckdb")
for table_name, filename in TABLES.items():
    csv_path = (DATA_DIR / filename).as_posix()
    con.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT * FROM read_csv_auto('{csv_path}');
    """)

print("Tables loaded:", [row[0] for row in con.execute("SHOW TABLES").fetchall()])
con.close()