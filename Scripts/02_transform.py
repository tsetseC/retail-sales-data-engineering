import pandas as pd
from pathlib import Path

# File paths
raw_file = Path(r"C:\Users\Cindy\Downloads\Projects\Retail Store Sales\Data\Raw Data\retail_store_sales.csv")
clean_folder = Path(r"C:\Users\Cindy\Downloads\Projects\Retail Store Sales\Data\Clean Data")
clean_folder.mkdir(parents=True, exist_ok=True)

clean_file = clean_folder / "retail_store_sales_clean.csv"
audit_file = clean_folder / "data_quality_audit.csv"

# Extract
df = pd.read_csv(raw_file)

# Audit before cleaning
rows_before = len(df)
missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

# Standardise column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Remove duplicates
df = df.drop_duplicates()

# Clean text columns
text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# Replace invalid blank/nan text
df = df.replace(["", "nan", "None", "NaN"], pd.NA)

# Convert date
df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")

# Convert numeric columns
numeric_columns = ["price_per_unit", "quantity", "total_spent"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fix missing quantity using total_spent / price_per_unit
df["quantity"] = df["quantity"].fillna(
    df["total_spent"] / df["price_per_unit"]
)

# Fix missing price using total_spent / quantity
df["price_per_unit"] = df["price_per_unit"].fillna(
    df["total_spent"] / df["quantity"]
)

# Fix missing total_spent using price_per_unit * quantity
df["total_spent"] = df["total_spent"].fillna(
    df["price_per_unit"] * df["quantity"]
)

# Fill missing item
df["item"] = df["item"].fillna("Unknown Item")

# Fill missing discount
df["discount_applied"] = df["discount_applied"].fillna("No")

# Standardise category text
df["category"] = df["category"].str.title()
df["item"] = df["item"].str.title()
df["payment_method"] = df["payment_method"].str.title()
df["location"] = df["location"].str.title()
df["discount_applied"] = df["discount_applied"].str.title()

# Create calculated columns
df["revenue"] = df["price_per_unit"] * df["quantity"]

# Create year and month columns for Power BI
df["year"] = df["transaction_date"].dt.year
df["month"] = df["transaction_date"].dt.month
df["month_name"] = df["transaction_date"].dt.month_name()

# Remove rows with critical missing values
df = df.dropna(
    subset=[
        "transaction_id",
        "customer_id",
        "transaction_date",
        "price_per_unit",
        "quantity",
        "total_spent"
    ]
)

# Round values
df["price_per_unit"] = df["price_per_unit"].round(2)
df["quantity"] = df["quantity"].round(0).astype(int)
df["total_spent"] = df["total_spent"].round(2)
df["revenue"] = df["revenue"].round(2)

# Audit after cleaning
rows_after = len(df)
missing_after = df.isnull().sum().sum()
duplicates_after = df.duplicated().sum()
rows_removed = rows_before - rows_after

audit = pd.DataFrame({
    "metric": [
        "rows_before",
        "rows_after",
        "rows_removed",
        "missing_values_before",
        "missing_values_after",
        "duplicates_before",
        "duplicates_after"
    ],
    "value": [
        rows_before,
        rows_after,
        rows_removed,
        missing_before,
        missing_after,
        duplicates_before,
        duplicates_after
    ]
})

# Save outputs
df.to_csv(clean_file, index=False)
audit.to_csv(audit_file, index=False)

print("Transformation completed successfully.")
print(f"Clean file saved to: {clean_file}")
print(f"Audit file saved to: {audit_file}")
print(df.head())
print(audit)