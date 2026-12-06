import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

print(df.head())
print(df.columns)

# Q1: Revenue by region
# Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()

region_revenue = region_revenue.sort_values(
    "revenue", ascending=False
)

print(region_revenue)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"],
        region_revenue["revenue"],
        color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region_revenue.iloc[0]

print(f"The top region is {top['region']} with ${top['revenue']:,.2f} in revenue.")
# The South region generated the highest at $605,454.95

# Q2: Monthly revenue trend
# Which month generates the most revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print(monthly_revenue)

plt.figure(figsize=(10, 5))

plt.plot(monthly_revenue.index,
         monthly_revenue.values,
         marker="o", color="green")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
average = monthly_revenue.mean()

percent_above = (
    (monthly_revenue.max() - average) / average
) * 100

print(f"Peak month: {peak_month}")
print(f"Peak revenue: ${monthly_revenue.max():,.2f}")
print(f"Percentage above average: {percent_above:.2f}%")

# December had the highest revenue at $199,684.11, which was 26.48% above the monthly average.
# Q3: Order size distribution
# What is the distribution of order values?

plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="revenue", bins=20,
             color="orange", edgecolor="black")
# Q5: Seaborn version
# Seaborn allows me to reference the DataFrame and column name directly.

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

# The distribution is right-skewed, so the median of $144.99 is a better representation of a typical order than the mean of $409.32.
# Q4: Custom business question
# Which product category generates the most revenue?
# A bar chart makes it easy to compare revenue across product categories.

category_revenue = df.groupby("product_category")["revenue"].sum()

category_revenue = category_revenue.sort_values(ascending=False)

print(category_revenue)

plt.figure(figsize=(10, 5))

plt.bar(category_revenue.index,
        category_revenue.values,
        color="purple")

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.close()

print(f"Top product category: {category_revenue.idxmax()}")
print(f"Total revenue: ${category_revenue.max():,.2f}")

# Electronics generated the highest revenue at $622,376.87.

# Q6: Multiple aggregations
# Which region has the most orders and highest average order value?

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] /
    region_summary["order_count"]
)

print(region_summary)

print(f"Region with most orders: {region_summary['order_count'].idxmax()}")

print(f"Region with highest average order value: {region_summary['average_order_value'].idxmax()}")

print(f"Highest average order value: ${region_summary['average_order_value'].max():,.2f}")

# The South region had the most orders with 1,465 orders.
# The North region had the highest average order value at $454.00.

# Reflection Questions

# 1. Chart clarity
# The four charts have clear titles and axis labels.
# The bar charts make comparisons easy, the line chart
# shows monthly trends, and the histogram shows the
# distribution of order values.

# 2. Business findings
# The South region generated $605,454.95 in revenue,
# which was 28.61% above the average regional revenue.
# December generated $199,684.11 in revenue, which
# was 26.48% above the monthly average.
# The mean order value was $409.32, while the median
# was $144.99. The right-skewed distribution makes
# the median a better representation of a typical order.

# 3. Challenges
# Installing the Python libraries was challenging at first.
# I learned how to resolve missing module errors, group
# data, create different charts, and save them as PNG files.
# This lab helped me prepare for the capstone project.

