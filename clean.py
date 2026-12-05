import pandas as pd

df = pd.read_csv("vehicles.csv", low_memory=False)

# Keep only the columns we actually need (co2 dropped - 65% missing, unusable)
columns_needed = ["make", "model", "year", "cylinders", "displ",
                  "drive", "fuelType", "city08", "highway08", "comb08"]

df_clean = df[columns_needed]

print("New shape:", df_clean.shape)
print(df_clean.head())
print("\nMissing values per column:")
print(df_clean.isnull().sum())

# Drop rows missing key engine info (mostly EVs with different data structure)
df_clean = df_clean.dropna(subset=["cylinders", "displ", "drive"])

print("\nShape after cleaning:", df_clean.shape)

# Save the cleaned data so we don't have to redo this every time
df_clean.to_csv("vehicles_clean.csv", index=False)
print("\nSaved cleaned data to vehicles_clean.csv")
