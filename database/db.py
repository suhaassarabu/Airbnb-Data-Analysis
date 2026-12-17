import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "cleaned_airbnb.csv"
DB_FILE = BASE_DIR / "database" / "airbnb_analysis.db"


def create_database():

    print("=" * 50)
    print("AIRBNB SQLITE DATABASE")
    print("=" * 50)

    # Check whether cleaned CSV exists
    if not CSV_FILE.exists():
        print("Error: Cleaned dataset not found!")
        return

    print("\nLoading cleaned dataset...")

    df = pd.read_csv(CSV_FILE)

    print("Records loaded:", len(df))

    # Create SQLite database
    connection = sqlite3.connect(DB_FILE)

    # Store dataset as a table
    df.to_sql(
        "listings",
        connection,
        if_exists="replace",
        index=False
    )

    # Verify database
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM listings")
    total_records = cursor.fetchone()[0]

    cursor.execute("PRAGMA table_info(listings)")
    columns = cursor.fetchall()

    connection.close()

    print("\nDatabase created successfully!")
    print("Database:", DB_FILE)
    print("Table: listings")
    print("Total records:", total_records)
    print("Total columns:", len(columns))

    print("\nDATABASE CREATION COMPLETED")


if __name__ == "__main__":
    create_database()
