
import pandas as pd

# 1. Load dataset
df = pd.read_csv("bakery_sales_dataset.csv")

print("BAKERY SALES AND INVENTORY MANAGEMENT")
print("--------------------------------------")

# 2. Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# 3. Display dataset information
print("\nDataset Information:")
print(df.info())

# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Fill missing values
df["Unit_Price_INR"] = df.groupby("Product_Name")["Unit_Price_INR"].transform(
    lambda x: x.fillna(x.median())
)
df["Unit_Price_INR"] = df["Unit_Price_INR"].fillna(df["Unit_Price_INR"].median())

df["Quantity_Sold"] = df["Quantity_Sold"].fillna(
    df["Quantity_Sold"].median()
)

df["Stock_Remaining"] = df["Stock_Remaining"].fillna(
    df["Stock_Remaining"].median()
)

df["Order_Channel"] = df["Order_Channel"].fillna("Unknown")

# 6. Calculate total sales for each order
df["Total_Sales"] = df["Unit_Price_INR"] * df["Quantity_Sold"]

print("\nSales Details:")
print(df[["Product_Name", "Quantity_Sold", "Total_Sales"]])

# 7. Find total revenue
total_revenue = df["Total_Sales"].sum()
print("\nTotal Revenue:")
print(total_revenue)

# 8. Find total quantity sold
total_quantity = df["Quantity_Sold"].sum()
print("\nTotal Quantity Sold:")
print(total_quantity)

# 9. Product-wise sales
product_sales = df.groupby("Product_Name")["Total_Sales"].sum()

print("\nProduct-wise Sales:")
print(product_sales)

# 10. Category-wise revenue
category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nCategory-wise Revenue:")
print(category_sales)

# 11. Find top-selling product
top_product = df.groupby("Product_Name")["Quantity_Sold"].sum().idxmax()

print("\nTop Selling Product:")
print(top_product)

# 12. Analyze order channels
channel_sales = df["Order_Channel"].value_counts()

print("\nOrder Channel Analysis:")
print(channel_sales)

# 13. Find products with low stock
low_stock = df[df["Stock_Remaining"] <= 5]

print("\nLow Stock Products:")
print(low_stock[["Product_Name", "Stock_Remaining"]])

# 14. Analyze daily sales
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

daily_sales = df.groupby("Order_Date")["Total_Sales"].sum()

print("\nDaily Sales:")
print(daily_sales)

# 15. Export final dataset
df.to_csv("bakery_final_dataset.csv", index=False)

print("\nProject Completed Successfully!")
print("Final dataset exported successfully.")
