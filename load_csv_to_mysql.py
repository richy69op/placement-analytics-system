import os
import pandas as pd
from sqlalchemy import create_engine

CSV_FILENAME = "college_student_placement_dataset.csv"
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "placement_db")

df = pd.read_csv(CSV_FILENAME)

print("Rows, Columns:", df.shape)
print("\nColumn names found in this dataset:")
print(list(df.columns))
print("\nFirst 5 rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

print("\nCleaned column names:")
print(list(df.columns))

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}")
df.to_sql("student_records", con=engine, if_exists="replace", index=False)

print(f"\nDone! Loaded {len(df)} rows into placement_db.student_records")
