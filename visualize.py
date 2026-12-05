import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("vehicles_clean.csv")

# Set a clean style for the charts
sns.set_style("whitegrid")

# Chart 1: Engine size vs MPG (scatter plot)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="displ", y="comb08", alpha=0.3)
plt.title("Engine Size vs Fuel Economy")
plt.xlabel("Engine Displacement (Liters)")
plt.ylabel("Combined MPG")
plt.savefig("chart1_engine_vs_mpg.png", dpi=150, bbox_inches="tight")
plt.close()

# Chart 2: Average MPG by year (line chart)
yearly_mpg = df.groupby("year")["comb08"].mean()
plt.figure(figsize=(10, 5))
yearly_mpg.plot(kind="line", marker="o")
plt.title("Average Combined MPG Over Time")
plt.xlabel("Year")
plt.ylabel("Average Combined MPG")
plt.savefig("chart2_mpg_over_time.png", dpi=150, bbox_inches="tight")
plt.close()

# Chart 3: MPG by drive type (bar chart)
drive_mpg = df.groupby("drive")["comb08"].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 5))
drive_mpg.plot(kind="barh")
plt.title("Average MPG by Drive Type")
plt.xlabel("Average Combined MPG")
plt.savefig("chart3_mpg_by_drive.png", dpi=150, bbox_inches="tight")
plt.close()

print("All 3 charts saved successfully!")
