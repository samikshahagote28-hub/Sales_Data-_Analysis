import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
data = pd.read_csv("sales_data.csv")

# Total Sales
data["Total_Sales"] = data["Quantity"] * data["Price"]

# Basic information
print(data.head())

# Total Sales
total_sales = data["Total_Sales"].sum()
print("Total Sales:", total_sales)

# Product-wise Quantity
product_quantity = data.groupby("Product")["Quantity"].sum()
print(product_quantity)

# Top Product
top_product = product_quantity.idxmax()
top_quantity = product_quantity.max()
print("Top Product:", top_product)
print("Quantity Sold:", top_quantity)

# City-wise Sales
city_sales = data.groupby("City")["Total_Sales"].sum()
print(city_sales)

# Top City
top_city = city_sales.idxmax()
top_city_sales = city_sales.max()
print("Top City:", top_city)
print("Total Sales:", top_city_sales)

# Month-wise Sales
data["Date"] = pd.to_datetime(data["Date"])
data["Month"] = data["Date"].dt.month

monthly_sales = data.groupby("Month")["Total_Sales"].sum()
print(monthly_sales)

# Top Month
top_month = monthly_sales.idxmax()
top_month_sales = monthly_sales.max()
print("Top Month:", top_month)
print("Total Sales:", top_month_sales)

# Product-wise Sales
product_sales = data.groupby("Product")["Total_Sales"].sum()
print(product_sales)

# Highest Revenue Product
top_sales_product = product_sales.idxmax()
top_sales_amount = product_sales.max()
print("Highest Revenue Product:", top_sales_product)
print("Revenue:", top_sales_amount)

# Category-wise Sales
category_sales = data.groupby("Category")["Total_Sales"].sum()
print(category_sales)

# Top Category
top_category = category_sales.idxmax()
top_category_sales = category_sales.max()
print("Top Category:", top_category)
print("Total Sales:", top_category_sales)

# Monthly Sales Chart
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.savefig("output/monthly_sales.png")
plt.show()

# Product-wise Sales Chart
product_sales.plot(kind="bar")
plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.savefig("output/product_sales.png")
plt.show()

# City-wise Sales Chart
city_sales.plot(kind="bar")
plt.title("City-wise Sales")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.savefig("output/city_sales.png")
plt.show()

plt.savefig("output/monthly_sales.png")

