# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 5
# Question Number: 5.1

import pandas as pd

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Stationery", "Notebook", 10, 50],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 2, 1200],
    [1004, "2026-01-05", "West", "Furniture", "Chair", 1, 3500],
    [1005, "2026-01-06", "North", "Stationery", "Pen", 20, 10],
    [1006, "2026-01-07", "South", "Electronics", "Headphones", 2, 1500],
    [1007, "2026-01-08", "East", "Furniture", "Desk", 1, 5000],
    [1008, "2026-01-09", "West", "Stationery", "Notebook", None, 55],
    [1009, "2026-01-10", "North", "Electronics", "Webcam", 2, None],
    [1010, "2026-01-11", "South", "Furniture", "Chair", 2, 3200],
    [1011, "2026-01-12", "East", "Stationery", "Pen", 15, 12],
    [1012, "2026-01-13", "West", "Electronics", "Mouse", 4, 450],
    [1013, "2026-01-14", "North", "Furniture", "Desk", 1, 4800],
    [1014, "2026-01-15", "South", "Stationery", "Folder", 8, 30],
    [1015, "2026-01-16", "East", "Electronics", "Keyboard", 3, 1100],
]

columns = ["Order_ID", "Date", "Region", "Category", "Product",
           "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

# Add two intentional duplicate rows as required
df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

print("----- ORIGINAL DATA -----")
print(df.to_string(index=False))
print("\nMissing values before cleaning:")
print(df.isna().sum())

# Remove duplicate transactions
df = df.drop_duplicates().copy()

# Fill numeric missing values with median; categorical missing values with mode
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())

for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic and index alignment
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units.mul(prices)

print("\n----- CLEANED DATA -----")
print(df.to_string(index=False))
print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\n----- FILTERING WITH loc -----")
print(df.loc[df["Total_Sales"] >= 1000,
             ["Order_ID", "Product", "Total_Sales"]])

print("\n----- FILTERING WITH iloc -----")
print(df.iloc[:5, :])

print("\n----- GROUPED SUMMARY BY REGION -----")
print(df.groupby("Region").agg(
    total_sales=("Total_Sales", "sum"),
    average_sales=("Total_Sales", "mean"),
    transaction_count=("Order_ID", "count")
))

print("\n----- GROUPED SUMMARY BY CATEGORY -----")
print(df.groupby("Category").agg(
    total_sales=("Total_Sales", "sum"),
    average_sales=("Total_Sales", "mean"),
    transaction_count=("Order_ID", "count")
))

print("\n----- DESCRIPTIVE STATISTICS -----")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nCleaned data saved to cleaned_sales.csv")
