import pandas as pd

df = pd.read_csv("vehicles.csv")

print("Rows and columns:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
df = pd.read_csv("vehicle.csv", low_memory=False)
# keep only the columns we actually need
columns_needed = ['make', 'model', 'year', 'cylinders', 'displ',
                  'drive', 'fuelType', 'city08', 'highway08', 'comb08', 'co2']
df_clean = df[columns_needed]
print("new shape:", df_clean.shape)
print(df_clean.head())
print("\nmissing values per column:")
print(df_clean.isnull().sum())
