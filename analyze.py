import pandas as pd

df = pd.read_csv("vehicles_clean.csv")

# Question 1: Does engine size (displ) relate to fuel economy?
print("=== Engine size vs MPG ===")
print(df[["displ", "comb08"]].corr())

# Question 2: How has average fuel economy changed over time?
print("\n=== Average combined MPG by year ===")
yearly_mpg = df.groupby("year")["comb08"].mean()
print(yearly_mpg.tail(10))  # last 10 years in the data

# Question 3: Which drive type is most efficient?
print("\n=== Average MPG by drive type ===")
print(df.groupby("drive")["comb08"].mean().sort_values(ascending=False))
