
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

print("=" * 65)
print("COMMERCEIQ | REVIEW KEY VALIDATION")
print("=" * 65)

# Check the composite key
composite_duplicates = reviews.duplicated(
    subset=["review_id", "order_id"]
).sum()

print("\n1. COMPOSITE KEY")
print(f"Duplicate (review_id, order_id) pairs: {composite_duplicates}")

# Check whether review orders exist in the orders table
order_ids = set(orders["order_id"])

unmatched_reviews = reviews[
    ~reviews["order_id"].isin(order_ids)
]

print("\n2. ORDER RELATIONSHIP")
print(f"Reviews with unmatched order IDs: {len(unmatched_reviews)}")

# Check multiple reviews per order
reviews_per_order = reviews.groupby("order_id").size()

print("\n3. REVIEWS PER ORDER")
print(reviews_per_order.value_counts().sort_index())

print("\n4. FINAL KEY SUMMARY")
print(f"Total review rows: {len(reviews)}")
print(f"Unique review IDs: {reviews['review_id'].nunique()}")
print(f"Unique order IDs in reviews: {reviews['order_id'].nunique()}")

print("\nVALIDATION COMPLETED")
print("=" * 65)
