
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")

# Find all rows belonging to duplicated review IDs
duplicate_rows = reviews[
    reviews.duplicated(subset="review_id", keep=False)
].copy()

# Remove exact duplicate records for investigation
distinct_records = duplicate_rows.drop_duplicates()

# Count distinct records associated with each duplicated ID
records_per_id = distinct_records.groupby("review_id").size()

exact_only_ids = records_per_id[records_per_id == 1]
conflicting_ids = records_per_id[records_per_id > 1]

print("=" * 65)
print("COMMERCEIQ | REVIEW DUPLICATE INVESTIGATION")
print("=" * 65)

print(f"\nTotal review records: {len(reviews):,}")
print(f"Rows with duplicated review IDs: {len(duplicate_rows):,}")
print(f"Unique duplicated review IDs: {len(records_per_id):,}")

print("\n1. DUPLICATE CLASSIFICATION")
print(f"IDs with identical repeated records: {len(exact_only_ids):,}")
print(f"IDs with conflicting records: {len(conflicting_ids):,}")

print(
    "Exact repeated rows beyond distinct records:",
    len(duplicate_rows) - len(distinct_records)
)

print("\n2. CONFLICTING REVIEW RECORDS")

if len(conflicting_ids) > 0:
    conflict_data = duplicate_rows[
        duplicate_rows["review_id"].isin(conflicting_ids.index)
    ]

    print(conflict_data.head(30).to_string(index=False))
else:
    print("No conflicting review records found.")

print("\n3. DUPLICATE ID SUMMARY")
print(records_per_id.value_counts().sort_index())

print("\nINVESTIGATION COMPLETED")
print("=" * 65)
