
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.preprocessing import LabelEncoder


# ==========================================
# CONFIGURATION
# ==========================================

RAW_FILE = Path("data/listings.csv.gz")
CLEAN_FILE = Path("data/cleaned_airbnb.csv")


# ==========================================
# DATA CLEANING FUNCTION
# ==========================================

def clean_airbnb_data():

    print("=" * 50)
    print("AIRBNB DATA CLEANING")
    print("=" * 50)

    # ------------------------------------------
    # STEP 1: LOAD DATASET
    # ------------------------------------------

    print("\nLoading Airbnb dataset...")

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE}"
        )

    df = pd.read_csv(
        RAW_FILE,
        compression="gzip",
        low_memory=False
    )

    original_rows = len(df)

    print("Original rows:", original_rows)
    print("Original columns:", len(df.columns))


    # ------------------------------------------
    # STEP 2: SELECT REQUIRED COLUMNS
    # ------------------------------------------

    columns = [
        "id",
        "name",
        "host_id",
        "neighbourhood",
        "neighbourhood_cleansed",
        "neighbourhood_group_cleansed",
        "latitude",
        "longitude",
        "room_type",
        "property_type",
        "accommodates",
        "bedrooms",
        "beds",
        "price",
        "minimum_nights",
        "availability_30",
        "availability_60",
        "availability_90",
        "availability_365",
        "number_of_reviews",
        "reviews_per_month",
        "review_scores_rating"
    ]

    available_columns = [
        col for col in columns
        if col in df.columns
    ]

    df = df[available_columns].copy()

    print("\nSelected columns:", len(df.columns))

    # ------------------------------------------
    # STEP 3: HANDLE NEIGHBOURHOOD
    # ------------------------------------------

    print("\nHandling neighbourhood values...")

    if "neighbourhood" not in df.columns:
        df["neighbourhood"] = np.nan

    # Convert neighbourhood column to ordinary object dtype
    df["neighbourhood"] = df["neighbourhood"].astype(object)

    # Fill missing values using neighbourhood_cleansed
    if "neighbourhood_cleansed" in df.columns:

        df["neighbourhood"] = df["neighbourhood"].fillna(
            df["neighbourhood_cleansed"].astype(object)
        )

    # Fill remaining missing values using neighbourhood_group_cleansed
    if "neighbourhood_group_cleansed" in df.columns:

        df["neighbourhood"] = df["neighbourhood"].fillna(
            df["neighbourhood_group_cleansed"].astype(object)
        )

    # Remove leading and trailing spaces
    df["neighbourhood"] = (
        df["neighbourhood"]
        .astype(object)
        .apply(lambda x: str(x).strip() if pd.notna(x) else np.nan)
    )

    # Replace empty strings with missing values
    df["neighbourhood"] = df["neighbourhood"].replace("", np.nan)

    # Remove columns containing only missing values
    df = df.dropna(axis=1, how="all")

    print(
        "Missing neighbourhood:",
        df["neighbourhood"].isna().sum()
    )

    print("Empty columns removed successfully.")
    
    # ------------------------------------------
    # STEP 4: CONVERT PRICE TO NUMERIC
    # ------------------------------------------

    print("\nConverting price values...")

    if "price" not in df.columns:
        raise ValueError(
            "Price column is missing from dataset."
        )

    df["price"] = (
        df["price"]
        .astype("string")
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    print(
        "Missing prices:",
        df["price"].isna().sum()
    )

    print(
        "Valid prices:",
        df["price"].notna().sum()
    )


    # ------------------------------------------
    # STEP 5: REMOVE DUPLICATES
    # ------------------------------------------

    print("\nRemoving duplicate records...")

    before_duplicates = len(df)

    df = df.drop_duplicates(
        subset=["id"]
    )

    duplicate_count = (
        before_duplicates - len(df)
    )

    print(
        "Duplicates removed:",
        duplicate_count
    )


    # ------------------------------------------
    # STEP 6: HANDLE ROOM TYPE
    # ------------------------------------------

    print("\nCleaning room types...")

    df["room_type"] = (
        df["room_type"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    room_type_mapping = {
        "entire home/apt": "Entire home/apt",
        "entire rental unit": "Entire home/apt",
        "private room": "Private room",
        "shared room": "Shared room",
        "hotel room": "Hotel room"
    }

    df["room_type"] = df["room_type"].replace(
        room_type_mapping
    )

    df["room_type"] = df["room_type"].fillna(
        "Unknown"
    )


    # ------------------------------------------
    # STEP 7: HANDLE PROPERTY TYPE
    # ------------------------------------------

    if "property_type" in df.columns:

        df["property_type"] = (
            df["property_type"]
            .astype("string")
            .str.strip()
        )

        df["property_type"] = (
            df["property_type"]
            .fillna("Unknown")
        )


    # ------------------------------------------
    # STEP 8: REMOVE INVALID VALUES
    # ------------------------------------------

    print("\nRemoving invalid records...")

    before_invalid = len(df)

    df = df.dropna(
        subset=[
            "price",
            "neighbourhood",
            "room_type"
        ]
    )

    df = df[
        (df["price"] > 0) &
        (df["availability_365"].between(0, 365)) &
        (df["minimum_nights"] >= 1)
    ]

    invalid_removed = (
        before_invalid - len(df)
    )

    print(
        "Invalid records removed:",
        invalid_removed
    )

    print(
        "Records after validation:",
        len(df)
    )

    if df.empty:

        raise ValueError(
            "Dataset became empty after validation. "
            "Check price, neighbourhood and room type."
        )


    # ------------------------------------------
    # STEP 9: HANDLE MISSING NUMERIC VALUES
    # ------------------------------------------

    print("\nHandling missing numerical values...")

    numeric_columns = [
        "accommodates",
        "bedrooms",
        "beds",
        "minimum_nights",
        "availability_30",
        "availability_60",
        "availability_90",
        "availability_365",
        "number_of_reviews",
        "reviews_per_month",
        "review_scores_rating",
        "latitude",
        "longitude"
    ]

    for col in numeric_columns:

        if col in df.columns:

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

            median_value = df[col].median()

            if pd.isna(median_value):
                median_value = 0

            df[col] = df[col].fillna(
                median_value
            )

    print(
        "Numerical missing values handled."
    )


    # ------------------------------------------
    # STEP 10: HANDLE MISSING TEXT VALUES
    # ------------------------------------------

    print("\nHandling missing text values...")

    text_columns = [
        "name",
        "property_type"
    ]

    for col in text_columns:

        if col in df.columns:

            df[col] = df[col].fillna(
                "Unknown"
            )

    print(
        "Text missing values handled."
    )


    # ------------------------------------------
    # STEP 11: DETECT PRICE OUTLIERS
    # ------------------------------------------

    print("\nDetecting price outliers...")

    Q1 = df["price"].quantile(0.25)

    Q3 = df["price"].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = max(
        0,
        Q1 - 1.5 * IQR
    )

    upper_limit = (
        Q3 + 1.5 * IQR
    )

    outliers = df[
        (df["price"] < lower_limit) |
        (df["price"] > upper_limit)
    ]

    outlier_count = len(outliers)

    print(
        "Price outliers detected:",
        outlier_count
    )

    print(
        "Lower limit:",
        round(lower_limit, 2)
    )

    print(
        "Upper limit:",
        round(upper_limit, 2)
    )

    # Remove price outliers
    df = df[
        (df["price"] >= lower_limit) &
        (df["price"] <= upper_limit)
    ].copy()

    print(
        "Outliers removed:",
        outlier_count
    )


    # ------------------------------------------
    # STEP 12: ENCODE CATEGORICAL DATA
    # ------------------------------------------

    print("\nEncoding categorical data...")

    if df.empty:

        raise ValueError(
            "No records remaining for encoding."
        )

    room_encoder = LabelEncoder()

    df["room_type_encoded"] = (
        room_encoder.fit_transform(
            df["room_type"]
        )
    )

    neighbourhood_encoder = LabelEncoder()

    df["neighbourhood_encoded"] = (
        neighbourhood_encoder.fit_transform(
            df["neighbourhood"]
        )
    )

    if "property_type" in df.columns:

        property_encoder = LabelEncoder()

        df["property_type_encoded"] = (
            property_encoder.fit_transform(
                df["property_type"]
            )
        )

    print(
        "Categorical encoding completed."
    )


    # ------------------------------------------
    # STEP 13: SAVE CLEANED DATASET
    # ------------------------------------------

    print("\nSaving cleaned dataset...")

    CLEAN_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        CLEAN_FILE,
        index=False
    )


    # ------------------------------------------
    # STEP 14: FINAL REPORT
    # ------------------------------------------

    print("\n" + "=" * 50)

    print("DATA CLEANING COMPLETED")

    print("=" * 50)

    print(
        "Original records:",
        original_rows
    )

    print(
        "Cleaned records:",
        len(df)
    )

    print(
        "Total records removed:",
        original_rows - len(df)
    )

    print(
        "Total columns:",
        len(df.columns)
    )

    print(
        "Final dataset shape:",
        df.shape
    )

    print(
        "Average price:",
        round(df["price"].mean(), 2)
    )

    print(
        "Median price:",
        round(df["price"].median(), 2)
    )

    print(
        "Minimum price:",
        round(df["price"].min(), 2)
    )

    print(
        "Maximum price:",
        round(df["price"].max(), 2)
    )

    print("\nRemaining missing values:")

    print(
        df.isnull().sum()
    )

    print(
        "\nCleaned dataset saved to:",
        CLEAN_FILE
    )

    return df


# ==========================================
# EXECUTION
# ==========================================

if __name__ == "__main__":

    clean_airbnb_data()
