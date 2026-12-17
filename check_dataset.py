import pandas as pd

file_path = "data/listings.csv.gz"

df = pd.read_csv(file_path, compression="gzip", low_memory=False)

print("Dataset loaded successfully!")

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nPrice column:")
if "price" in df.columns:
    print(df["price"].head(10))
    print("\nMissing prices:", df["price"].isna().sum())
else:
    print("Price column not found!")

print("\nRequired columns:")
required = [
    "id",
    "neighbourhood",
    "room_type",
    "price",
    "availability_365",
    "number_of_reviews"
]

for col in required:
    print(col, "->", col in df.columns)