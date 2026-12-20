"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 5
Question Number: 5.1
"""

import pandas as pd

data = {
    "Order_ID": list(range(1, 16)),
    "Date": ["2026-12-%02d" % day for day in range(1, 16)],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Food", "Tech", "Food", "Clothes", "Tech", "Food", "Clothes",
                 "Tech", "Food", "Clothes", "Tech", "Food", "Clothes", "Tech", "Food"],
    "Product": ["Rice", "Mouse", "Tea", "Shirt", "Keyboard", "Oil", "Jeans",
                "Monitor", "Wheat", "Shoes", "Speaker", "Sugar", "Jacket", "Cable", "Coffee"],
    "Units_Sold": [10, 5, None, 8, 4, 12, 3, 2, 9, 6, 5, 7, 4, 8, 11],
    "Unit_Price": [50, 500, 100, 700, 800, 120, 900, 6000, 45, None, 1500, 60, 1200, 100, 250]
}

df = pd.DataFrame(data)
# Add two duplicate rows as required in the question.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)
print("--- Original Data ---")
print(df)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Series arithmetic is used to calculate total sales.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n--- Cleaned Data ---")
print(df)
print("\nRows selected using loc:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst five rows using iloc:")
print(df.iloc[:5])

print("\n--- Region Summary ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- Category Summary ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- Description ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
