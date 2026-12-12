import pandas as pd

# Load cleaned dataset
df = pd.read_csv("commerce_cleaned.csv")

# Convert Order Date into datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Display dataset information
print("\n--- DATASET OVERVIEW ---")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

# KPI ANALYSIS

total_revenue = df["Total Amount"].sum()

total_orders = df["Order ID"].nunique()

average_order_value = total_revenue / total_orders

total_units_sold = df["Quantity"].sum()

top_category = df.groupby("Category")["Total Amount"].sum().idxmax()

best_product = df.groupby("Product Name")["Total Amount"].sum().idxmax()

print("\n--- KPI SUMMARY ---")

print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Order Value:", round(average_order_value, 2))
print("Total Units Sold:", total_units_sold)
print("Top Category:", top_category)
print("Best Product:", best_product)


# KPI SUMMARY TABLE

kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Revenue",
        "Total Orders",
        "Average Order Value",
        "Total Units Sold",
        "Top Category",
        "Best Product"
    ],

    "Value": [
        round(total_revenue, 2),
        total_orders,
        round(average_order_value, 2),
        total_units_sold,
        top_category,
        best_product
    ]
})

print("\n--- KPI SUMMARY TABLE ---")
print(kpi_summary)

# Save KPI report
kpi_summary.to_csv("kpi_summary.csv", index=False)

print("\nKPI Summary saved successfully!")


# MONTHLY SALES TREND ANALYSIS

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total Amount"].sum()

print("\n--- MONTHLY SALES ANALYSIS ---")
print(monthly_sales)

highest_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

print("\nHighest Sales Month:", highest_month)
print("Highest Monthly Revenue:", monthly_sales.max())

print("\nLowest Sales Month:", lowest_month)
print("Lowest Monthly Revenue:", monthly_sales.min())

# Save monthly sales report
monthly_sales.to_csv("monthly_sales_report.csv")

print("\nMonthly Sales Report Saved!")

# MONTHLY SALES VISUALIZATION

import matplotlib.pyplot as plt

monthly_sales.plot(
    kind="bar",
    figsize=(10, 5),
    title="Monthly Sales Analysis"
)

plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_sales_chart.png")

plt.show()

print("\nMonthly Sales Chart Saved Successfully!")


# PRODUCT AND CATEGORY ANALYSIS

# Category-wise sales
category_sales = df.groupby("Category").agg(
    Total_Revenue=("Total Amount", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values(by="Total_Revenue", ascending=False)

print("\n--- CATEGORY-WISE SALES ---")
print(category_sales)

# Best performing category
best_category = category_sales["Total_Revenue"].idxmax()

print("\nTop Performing Category:", best_category)

# Product-wise sales
product_sales = df.groupby("Product Name").agg(
    Total_Revenue=("Total Amount", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values(by="Total_Revenue", ascending=False)

print("\n--- PRODUCT-WISE SALES ---")
print(product_sales)

# Best product
best_product = product_sales["Total_Revenue"].idxmax()

print("\nBest Performing Product:", best_product)

# Save reports
category_sales.to_csv("category_sales_report.csv")
product_sales.to_csv("product_sales_report.csv")

print("\nProduct and Category Reports Saved!")


# CATEGORY-WISE SALES VISUALIZATION

category_sales["Total_Revenue"].plot(
    kind="bar",
    figsize=(9, 5),
    title="Category-wise Sales Analysis"
)

plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("category_sales_chart.png")

plt.show()

print("\nCategory Sales Chart Saved Successfully!")

# CUSTOMER INSIGHTS ANALYSIS

customer_sales = df.groupby("Customer ID").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Revenue=("Total Amount", "sum"),
    Total_Quantity=("Quantity", "sum")
)

customer_sales = customer_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- CUSTOMER INSIGHTS ---")
print(customer_sales)

# Most frequent customer
most_frequent_customer = customer_sales["Total_Orders"].idxmax()

print("\nMost Frequent Customer:", most_frequent_customer)

# Highest revenue customer
top_customer = customer_sales["Total_Revenue"].idxmax()

print("\nHighest Revenue Customer:", top_customer)

# Repeat customers
repeat_customers = customer_sales[
    customer_sales["Total_Orders"] > 1
]

print("\nTotal Repeat Customers:", len(repeat_customers))

# Save customer report
customer_sales.to_csv("customer_insights_report.csv")

print("\nCustomer Insights Report Saved!")


# REGION-WISE SALES ANALYSIS

region_sales = df.groupby("City or Region").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Revenue=("Total Amount", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n--- REGION-WISE SALES ANALYSIS ---")
print(region_sales)

# Highest revenue region
top_region = region_sales["Total_Revenue"].idxmax()

print("\nTop Revenue Generating Region:", top_region)

# Save region report
region_sales.to_csv("region_sales_report.csv")

print("\nRegion Sales Report Saved!")


# DELIVERY STATUS ANALYSIS

delivery_analysis = df.groupby("Delivery Status").agg(
    Total_Orders=("Order ID", "nunique"),
    Total_Revenue=("Total Amount", "sum")
)

print("\n--- DELIVERY STATUS ANALYSIS ---")
print(delivery_analysis)

# Save delivery report
delivery_analysis.to_csv("delivery_status_report.csv")

print("\nDelivery Status Report Saved!")

# REGION-WISE SALES CHART

region_sales["Total_Revenue"].plot(
    kind="bar",
    figsize=(10, 5),
    title="Region-wise Sales Analysis"
)

plt.xlabel("City or Region")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("region_sales_chart.png")
plt.show()

print("\nRegion Sales Chart Saved!")

# DELIVERY STATUS CHART

delivery_analysis["Total_Orders"].plot(
    kind="bar",
    figsize=(9, 5),
    title="Order Delivery Status Analysis"
)

plt.xlabel("Delivery Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("delivery_status_chart.png")
plt.show()

print("\nDelivery Status Chart Saved!")

# DATA QUALITY VALIDATION

print("\n--- DATA QUALITY CHECK ---")

print("Unknown Customer IDs:",
      (df["Customer ID"] == "Unknown").sum())

print("Unknown Product Names:",
      (df["Product Name"] == "Unknown").sum())

print("Unknown Categories:",
      (df["Category"] == "Unknown").sum())

known_customers = customer_sales.drop(index="Unknown", errors="ignore")

print("Confirmed Repeat Customers:",
      (known_customers["Total_Orders"] > 1).sum())
      