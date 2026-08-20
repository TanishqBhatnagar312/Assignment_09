import pandas as pd

print("\nWelcome To Assignment 09:\n")
o = pd.read_csv("Day9_Orders.csv")
c = pd.read_csv("Day9_Customers.csv")
p = pd.read_csv("Day9_Products.csv")

df = o.merge(c, on="Customer_ID", how="left")
df = df.merge(p, on="Product_ID", how="left")

x = pd.concat([o.head(3), o.head(3)], ignore_index=True)
print("Concat Example:")
print(x)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.month
df["Day"] = df["Order_Date"].dt.day
df["Day_Name"] = df["Order_Date"].dt.day_name()

df["Total_Sales"] = df.apply(
    lambda x: x["Quantity"] * x["Unit_Price"], axis=1
)

df["Sales_Level"] = df["Total_Sales"].apply(
    lambda x: "High" if x >= 5000 else "Low"
)

df = df[[
    "Order_ID", "Order_Date", "Month", "Day", "Day_Name",
    "Customer_ID", "Customer_Name", "City", "Region",
    "Membership_Type", "Product_ID", "Product_Name",
    "Category", "Brand", "Quantity", "Unit_Price",
    "Total_Sales", "Payment_Method", "Order_Status",
    "Sales_Level"
]]

print("\nProcessed Dataset:")
print(df.head())

print("\nShape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

df.to_csv("Processed_Ecommerce_Dataset.csv", index=False)

print("\nFinal dataset saved successfully")