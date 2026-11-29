
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")

# Keep every row belonging to a duplicated review ID
duplicate_rows = reviews[
    reviews.duplicated(subset="review_id", keep=False)
].copy()

# Summarize differences within each duplicated ID
summary = duplicate_rows.groupby("review_id").agg(
    rows=("review_id", "size"),
    distinct_orders=("order_id", "nunique"),
    distinct_scores=("review_score", "nunique"),
    distinct_creation_dates=("review_creation_date", "nunique"),
    distinct_answer_dates=("review_answer_timestamp", "nunique"),
    distinct_titles=("review_comment_title",
                     lambda x: x.nunique(dropna=False)),
    distinct_messages=("review_comment_message",
                       lambda x: x.nunique(dropna=False))
)

print("=" * 65)
print("COMMERCEIQ | REVIEW GROUP COMPARISON")
print("=" * 65)

print("\n1. HOW MANY DIFFERENT ORDERS SHARE A REVIEW ID?")
print(summary["distinct_orders"].value_counts().sort_index())

print("\n2. HOW MANY DIFFERENT SCORES SHARE A REVIEW ID?")
print(summary["distinct_scores"].value_counts().sort_index())

print("\n3. DIFFERENCES ACROSS ALL DUPLICATED REVIEW IDS")
print(summary.drop(columns="rows").max())

print("\n4. FIRST FIVE DUPLICATED REVIEW ID GROUPS")

sample_ids = summary.index[:5]

for review_id in sample_ids:
    print(f"\nReview ID: {review_id}")

    group = duplicate_rows[
        duplicate_rows["review_id"] == review_id
    ]

    print(group.to_string(index=False))
    print("-" * 65)

print("\nINVESTIGATION COMPLETED")
print("=" * 65)
