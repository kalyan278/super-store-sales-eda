import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the Super Store dataset
# Update the filename if your downloaded CSV has a slightly different name
df = pd.read_csv("Sample - Superstore.csv", encoding="windows-1252")

# 2. Quick overview of the data
print("--- Dataset Shape ---")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}\n")

print("--- Missing Values ---")
print(df.isnull().sum()[df.isnull().sum() > 0], "\n")

print("--- Key Summary Metrics ---")
print(f"Total Sales: ${df['Sales'].sum():,.2f}")
print(f"Total Profit: ${df['Profit'].sum():,.2f}\n")

# 3. Analyze Sales and Profit by Category
category_summary = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values(by="Sales", ascending=False)
print("--- Sales & Profit by Category ---")
print(category_summary, "\n")

# 4. Analyze Profit by Region
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
print("--- Profit by Region ---")
print(region_profit, "\n")

# 5. Visualize Sales vs. Profit by Category
ax = category_summary.plot(kind="bar", figsize=(8, 5), color=["#1f77b4", "#2ca02c"])
plt.title("Super Store: Total Sales vs. Profit by Category")
plt.xlabel("Product Category")
plt.ylabel("Amount ($)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

# Save the chart as an image for your GitHub README
plt.savefig("category_sales_profit.png", dpi=300)
plt.show()
