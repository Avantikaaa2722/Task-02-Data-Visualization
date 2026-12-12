#Task 2: Data Visualization and storytelling

#import required library
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load the dataset
file_path="dataset/Sample_Superstore.csv.csv"
df=pd.read_csv(file_path,encoding="cp1252")

#Display first five records
print("\nFirst Five records")
print(df.head())

#Display dataset information
print("\nDataset Information")
print(df.info())

#Display number of rows and columns
print("\nDataset Shape")
print(df.shape)

#Display Column names
print("\nColumn names")
print(df.columns.tolist())

#Check missing values
print("\nMissing values")
print(df.isnull().sum())

#Complete Dataset Summary

print("\nTotal rows and columns")
print(df.shape)

print("\nAll Column names")
print(df.columns.tolist())

print("\nComplete missing values report")
print(df.isnull().sum().to_string())

print("\nData Types")
print(df.dtypes)

print("\nFirst 5 Records")
print(df.head().to_string())

#Data Prepartaion

#Convert data columns into datetime format
df["Order Date"]=pd.to_datetime(df["Order Date"],format="%m/%d/%Y")
df["Ship Date"]=pd.to_datetime(df["Ship Date"],format="%m/%d/%Y")

print("\nUpdated Data Types")
print(df[["Order Date","Ship Date"]].dtypes)

#Check duplicate records
print("\nDuplicate records")
print("Total duplicates:",df.duplicated().sum())

#Check duplicate row IDs
print("\nDuplicate Row IDs")
print(df["Row ID"].duplicated().sum())

#Statistical Summary
print("\nStatistical Summary")
print(df[["Sales","Quantity","Discount","Profit"]].describe())

#Monthly Sales Analysis

#Extract year and month from order Date
df["Year-Month"]=df["Order Date"].dt.to_period("M")

#Calculate Monthly sales
monthly_sales=df.groupby("Year-Month")["Sales"].sum()

print("\nMonthly Sales")
print(monthly_sales)

#Monthly Sales Line Chart

plt.figure(figsize=(12,6))

monthly_sales.plot(kind="line",marker="o")

plt.title("Montly Sales Trend(2014-2017)")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

plt.savefig("charts/monthly_sales_trend.png")

plt.show()

#Categaory-Wise Sales Analysis

category_sales=df.groupby("Category")["Sales"].sum()

print("\nCategory-Wise Sales")
print(category_sales)

#Category-Wise Sales Bar Chart

plt.figure(figsize=(9,5))

category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig("charts/category_wise_sales.png")

plt.show()

#Category-Wise Profit Analysis

category_profit=df.groupby("Category")["Profit"].sum()

print("\nCategory-Wise Profit")
print(category_profit)

#Category-Wise Profit Bar Chart

plt.figure(figsize=(9,5))

category_profit.plot(kind="bar")

plt.title("Profit by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig("charts/category_wise_profit.png")

plt.show()

#Region-Wise Sales Analysis

region_sales=df.groupby("Region")["Sales"].sum()

print("\nRegion-Wise Sales")
print(region_sales)

#Region-Wise Sales Bar Chart

plt.figure(figsize=(9,5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig("charts/region_wise_sales.png")

plt.show()

#Region-Wise Profit Analysis

region_profit=df.groupby("Region")["Profit"].sum()

print("\nRegion-Wise Profit")
print(region_profit)

#Region-Wise Profit Bar Chart
plt.figure(figsize=(9,5))

region_profit.plot(kind="bar")

plt.title("Profit by region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)
plt.grid(axis="y")

plt.tight_layout()

plt.savefig("charts/region_wise_profit.png")

plt.show()

#Sales VS Profit Analysis

plt.figure(figsize=(10,6))

plt.scatter(df["Sales"],df["Profit"],alpha=0.5)

plt.title("Relationship between Sales and Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.grid(True)
plt.tight_layout()

plt.savefig("charts/sales_vs_profit.png")

plt.show()

#Top 10 Profitable Products

top_products=df.groupby("Product Name")["Profit"].sum()

top_10_products=top_products.sort_values(ascending=False).head(10)

print("\nTop 10 Profitable products")
print(top_10_products)

#Top 10 Profitable Products Bar Chart

plt.figure(figsize=(12,7))

top_10_products.sort_values().plot(kind="barh")

plt.title("Top 10 Most Profitable Products")
plt.xlabel("Total Profit")
plt.ylabel("Product Name")

plt.grid(axis="x")
plt.tight_layout()

plt.savefig("charts/top_10_profitable_products.png")

plt.show()