
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

print("=" * 60)
print("COMMERCEIQ | INITIAL DATA AUDIT")
print("=" * 60)

for file in sorted(DATA_DIR.glob("*.csv")):
    print(f"\n{'-' * 60}")
    print(f"FILE: {file.name}")

    df = pd.read_csv(file)

    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum():,}")

    print("\nSample records:")
    print(df.head(3).to_string(index=False))

print("\nINITIAL AUDIT COMPLETED")
