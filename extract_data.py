import os
import pandas as pd
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "placement_db")
    )


def extract_student_data() -> pd.DataFrame:
    conn = get_connection()
    query = "SELECT * FROM student_records;"
    df = pd.read_sql(query, conn)
    conn.close()
    return df


if __name__ == "__main__":
    df = extract_student_data()

    print("Data loaded successfully!\n")
    print("Shape (rows, columns):", df.shape)
    print("\nColumn names:", list(df.columns))
    print("\nFirst 5 rows:\n", df.head())
    print("\nData types:\n", df.dtypes)
    print("\nMissing values per column:\n", df.isnull().sum())
    print("\nUnique values in 'internship_experience':", df["internship_experience"].unique())
    print("\nUnique values in 'placement':", df["placement"].unique())
    print("\nPlacement counts:\n", df["placement"].value_counts())