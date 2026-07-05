import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

clean_file = Path(r"C:\Users\Cindy\Downloads\Projects\Retail Store Sales\Data\Clean Data\retail_store_sales_clean.csv")

df = pd.read_csv(clean_file)

engine = create_engine(
    "postgresql+psycopg2://postgres:123456789@localhost:5432/retail_sales"
)

df.to_sql(
    "retail_sales",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully into PostgreSQL.")
print(f"Rows loaded: {len(df)}")