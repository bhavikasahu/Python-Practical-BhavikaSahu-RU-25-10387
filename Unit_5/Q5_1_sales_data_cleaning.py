# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

records = [
    [1001, "2026-11-01", "North", "Electronics", "Mouse", 4, 500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 80],
    [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-11-04", "West", "Furniture", "Chair", 1, 3500],
    [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
    [1006, "2026-11-06", "South", "Electronics", "Headphones", 3, 1500],
    [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 6000],
    [1008, "2026-11-08", "West", "Stationery", "Folder", 8, 40],
    [1009, "2026-11-09", "North", "Electronics", "Webcam", np.nan, 2200],
    [1010, "2026-11-10", "South", "Furniture", "Lamp", 2, np.nan],
    [1011, "2026-11-11", "East", "Stationery", "Marker", 6, 35],
    [1012, "2026-11-12", "West", "Electronics", "Speaker", 2, 1800],
    [1013, "2026-11-13", "North", "Furniture", "Shelf", 1, 2500],
    [1014, "2026-11-14", "South", "Stationery", "Eraser", 15, 10],
    [1015, "2026-11-15", "East", "Electronics", "Monitor", 2, 9000],
    [1016, "2026-11-16", "West", "Furniture", "Table", 1, 4500],
    [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 80],  # duplicate
    [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15]       # duplicate
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(records, columns=columns)
df.to_csv("sales_data.csv", index=False)
print("Original data:\n", df)

# Remove duplicate transactions, then fill numeric missing values with median.
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
# Fill any missing categorical value with its mode.
for column in ["Region", "Category", "Product"]:
    if df[column].isna().any():
        df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic and index alignment.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units * prices

print("\nCleaned data:\n", df)
print("\nloc example (North region):\n", df.loc[df["Region"] == "North"])
print("\niloc example (first five rows):\n", df.iloc[:5])
print("\nGrouped by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescriptive statistics:\n", df.describe())
df.to_csv("sales_data_cleaned.csv", index=False)
print("\nSaved sales_data.csv and sales_data_cleaned.csv")
