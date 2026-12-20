# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                   1011, 1012, 1013, 1014, 1015, 1003, 1010],     # last 2 = duplicates
    "Date":       pd.date_range("2026-01-01", periods=15, freq="3D").tolist() +
                  [pd.Timestamp("2026-01-07"), pd.Timestamp("2026-01-28")],
    "Region":     ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", np.nan, "East", "West", "North", "South", "East", "East", "North"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                   "Electronics", "Clothing", np.nan, "Grocery", "Electronics", "Clothing",
                   "Grocery", "Electronics", "Clothing", "Grocery", "Grocery"],
    "Product":    ["Phone", "Jeans", "Rice", "Laptop", "Shirt", "Oil", "TV", "Jacket", "Wheat",
                   "Sugar", "Tablet", "Shoes", "Flour", "Camera", "Dress", "Rice", "Sugar"],
    "Units_Sold": [5, 10, 50, 2, 15, 40, 3, np.nan, 60, 45, 4, 12, 55, 2, 9, 50, 45],
    "Unit_Price": [15000, 1200, 60, 55000, 800, 150, 40000, 3000, 45, np.nan, 20000, 2500, 40, 30000, 1800, 60, np.nan],
}
# make the duplicates exact copies
df = pd.DataFrame(data)
df.loc[15, :] = df.loc[2, :]
df.loc[16, :] = df.loc[9, :]

print("=== RAW DATA ===")
print(df)
print("\nMissing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# 2. Impute: numeric -> median, categorical -> mode
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# 3. Total_Sales via Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n=== CLEANED DATA ===")
print(df)

# 4. loc / iloc filtering
print("\nHigh-value orders (Total_Sales > 100000) using loc:")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows, columns 0-3 using iloc:")
print(df.iloc[:3, :4])

# 5. Series alignment demo
s1 = pd.Series([100, 200, 300], index=["North", "South", "East"])
s2 = pd.Series([10, 20, 30], index=["South", "East", "West"])
print("\nSeries alignment (non-matching labels give NaN):")
print(s1 + s2)
print("With fill_value=0:\n", s1.add(s2, fill_value=0))

# 6. Grouped summaries
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nRegion x Category total sales:")
print(df.pivot_table(values="Total_Sales", index="Region", columns="Category",
                     aggfunc="sum", fill_value=0))

print("\n=== describe() ===")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
