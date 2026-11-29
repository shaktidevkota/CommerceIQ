
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"


def load_table(name):
    return pd.read_csv(DATA_DIR / name)


print("=" * 65)
print("COMMERCEIQ | DATA QUALITY INVESTIGATION")
print("=" * 65)

# Load relevant tables
orders = load_table("olist_orders_dataset.csv")
customers = load_table("olist_customers_dataset.csv")
items = load_table("olist_order_items_dataset.csv")
payments = load_table("olist_order_payments_dataset.csv")
reviews = load_table("olist_order_reviews_dataset.csv")
products = load_table("olist_products_dataset.csv")
sellers = load_table("olist_sellers_dataset.csv")
geo = load_table("olist_geolocation_dataset.csv")


# 1. Primary key uniqueness checks
print("\n1. PRIMARY KEY INVESTIGATION")

checks = {
    "Orders - order_id": (orders, ["order_id"]),
    "Customers - customer_id": (customers, ["customer_id"]),
    "Products - product_id": (products, ["product_id"]),
    "Sellers - seller_id": (sellers, ["seller_id"]),
    "Reviews - review_id": (reviews, ["review_id"]),
    "Order items - composite key": (
        items, ["order_id", "order_item_id"]
    ),
    "Payments - composite key": (
        payments, ["order_id", "payment_sequential"]
    )
}

for name, (df, keys) in checks.items():
    duplicates = df.duplicated(subset=keys).sum()
    print(f"{name}: {duplicates:,} duplicate keys")


# 2. Order status distribution
print("\n2. ORDER STATUS DISTRIBUTION")

print(
    orders["order_status"]
    .value_counts(dropna=False)
    .to_string()
)


# 3. Missing delivery dates by order status
print("\n3. MISSING DELIVERY DATES BY STATUS")

date_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

print(
    orders.groupby("order_status")[date_columns]
    .agg(lambda x: x.isna().sum())
    .to_string()
)


# 4. Review score distribution
print("\n4. REVIEW SCORE DISTRIBUTION")

print(
    reviews["review_score"]
    .value_counts()
    .sort_index()
    .to_string()
)

print(
    "\nInvalid review scores:",
    (~reviews["review_score"].between(1, 5)).sum()
)


# 5. Product category investigation
print("\n5. PRODUCT CATEGORY INVESTIGATION")

print(
    "Missing product categories:",
    products["product_category_name"].isna().sum()
)

print(
    "Unique product categories:",
    products["product_category_name"].nunique()
)


# 6. Geolocation investigation
print("\n6. GEOLOCATION INVESTIGATION")

print(
    "Exact duplicate rows:",
    geo.duplicated().sum()
)

print(
    "Unique ZIP prefixes:",
    geo["geolocation_zip_code_prefix"].nunique()
)

print(
    "ZIP prefixes with multiple records:",
    (
        geo.groupby("geolocation_zip_code_prefix")
        .size()
        .gt(1)
        .sum()
    )
)


# 7. Financial data validation
print("\n7. FINANCIAL DATA VALIDATION")

print("Negative product prices:", (items["price"] < 0).sum())
print("Negative freight values:", (items["freight_value"] < 0).sum())
print("Negative payment values:", (payments["payment_value"] < 0).sum())


# 8. Dataset date range
print("\n8. ORDER DATE RANGE")

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

print("Earliest order:", orders["order_purchase_timestamp"].min())
print("Latest order:", orders["order_purchase_timestamp"].max())

print("\nINVESTIGATION COMPLETED")
print("=" * 65)
