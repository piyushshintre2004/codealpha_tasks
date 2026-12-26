import pandas as pd
# Load Orders sheet
df = pd.read_excel(
    "sample_superstore.xls",
    sheet_name="Orders",
    engine="calamine"
)
# Dataset information
print("Dataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nDataset Information:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nCategories:")
print(df["Category"].unique())
print("\nRegions:")
print(df["Region"].unique())
print("\nCustomer Segments:")
print(df["Segment"].unique())
# Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()
print("\nTotal Sales by Category:")
print(category_sales)
# Create Bar Chart
import matplotlib.pyplot as plt
category_sales.plot(
    kind="bar",
    figsize=(9, 5),
    color=["#3498db", "#2ecc71", "#e67e22"],
    edgecolor="black"
)
plt.title("Total Sales by Product Category",
          fontsize=15, fontweight="bold")
plt.xlabel("Product Category", fontsize=12)
plt.ylabel("Total Sales ($)", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sales_by_category.png", dpi=300)
plt.show()

# Monthly Sales Trend
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales:")
print(monthly_sales)
# Line Chart
plt.figure(figsize=(12, 5))
plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2
)
plt.title("Monthly Sales Trend", fontsize=15, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png", dpi=300)
plt.show()

# Profit by Region
region_profit = df.groupby("Region")["Profit"].sum()
print("\nTotal Profit by Region:")
print(region_profit)
plt.figure(figsize=(9, 5))
region_profit.plot(
    kind="bar",
    color=["#3498db", "#2ecc71", "#e67e22", "#9b59b6"],
    edgecolor="black"
)
plt.title("Total Profit by Region",
          fontsize=15, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("profit_by_region.png", dpi=300)
plt.show()

# Sales vs Profit
plt.figure(figsize=(9, 5))
plt.scatter(
    df["Sales"],
    df["Profit"],
    alpha=0.5
)
plt.title("Sales vs Profit",
          fontsize=15, fontweight="bold")
plt.xlabel("Sales ($)")
plt.ylabel("Profit ($)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("sales_vs_profit.png", dpi=300)
plt.show()

# Sales by Customer Segment
segment_sales = df.groupby("Segment")["Sales"].sum()
print("\nTotal Sales by Customer Segment:")
print(segment_sales)
plt.figure(figsize=(9, 5))
segment_sales.plot(
    kind="bar",
    color=["#3498db", "#2ecc71", "#e67e22"],
    edgecolor="black"
)
plt.title("Total Sales by Customer Segment",
          fontsize=15, fontweight="bold")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("sales_by_segment.png", dpi=300)
plt.show()

# Sales by Region
region_sales = df.groupby("Region")["Sales"].sum()
print("\nTotal Sales by Region:")
print(region_sales)
plt.figure(figsize=(9, 5))
region_sales.plot(
    kind="bar",
    color=["#3498db", "#2ecc71", "#e67e22", "#9b59b6"],
    edgecolor="black"
)
plt.title("Total Sales by Region",
          fontsize=15, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("sales_by_region.png", dpi=300)
plt.show()

# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()
print("\nTotal Profit by Category:")
print(category_profit)
plt.figure(figsize=(9, 5))
category_profit.plot(
    kind="bar",
    color=["#3498db", "#2ecc71", "#e67e22"],
    edgecolor="black"
)
plt.title("Total Profit by Product Category",
          fontsize=15, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("profit_by_category.png", dpi=300)
plt.show()

# Sales by Sub-Category
subcategory_sales = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Sub-Category:")
print(subcategory_sales)
plt.figure(figsize=(12, 6))
subcategory_sales.plot(
    kind="bar",
    color="#3498db",
    edgecolor="black"
)
plt.title("Sales by Sub-Category",
          fontsize=15, fontweight="bold")
plt.xlabel("Sub-Category")
plt.ylabel("Total Sales ($)")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("sales_by_subcategory.png", dpi=300)
plt.show()

# Profit by Sub-Category
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)
print("\nProfit by Sub-Category:")
print(subcategory_profit)
plt.figure(figsize=(12, 6))
subcategory_profit.plot(
    kind="bar",
    color="#2ecc71",
    edgecolor="black"
)
plt.title("Profit by Sub-Category",
          fontsize=15, fontweight="bold")
plt.xlabel("Sub-Category")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.axhline(y=0, color="red", linewidth=1)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("profit_by_subcategory.png", dpi=300)
plt.show()

# Discount vs Profit
plt.figure(figsize=(9, 5))
plt.scatter(
    df["Discount"],
    df["Profit"],
    alpha=0.5
)
plt.title("Discount vs Profit",
          fontsize=15, fontweight="bold")
plt.xlabel("Discount")
plt.ylabel("Profit ($)")
plt.axhline(y=0, color="red", linestyle="--")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("discount_vs_profit.png", dpi=300)
plt.show()


# Sales Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
# 1. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()
bars1 = axes[0, 0].bar(category_sales.index, category_sales.values)
axes[0, 0].bar_label(bars1, fmt="%.0f", padding=3)
axes[0, 0].set_title("Sales by Category")
axes[0, 0].set_ylabel("Sales")
# 2. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum()
bars2 = axes[0, 1].bar(region_profit.index, region_profit.values)
axes[0, 1].bar_label(bars2, fmt="%.0f", padding=3)
axes[0, 1].set_title("Profit by Region")
axes[0, 1].set_ylabel("Profit")
# 3. Sales by Segment
segment_sales = df.groupby("Segment")["Sales"].sum()
bars3 = axes[1, 0].bar(segment_sales.index, segment_sales.values)
axes[1, 0].bar_label(bars3, fmt="%.0f", padding=3)
axes[1, 0].set_title("Sales by Customer Segment")
axes[1, 0].set_ylabel("Sales")
# 4. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()
bars4 = axes[1, 1].bar(category_profit.index, category_profit.values)
axes[1, 1].bar_label(bars4, fmt="%.0f", padding=3)
axes[1, 1].set_title("Profit by Category")
axes[1, 1].set_ylabel("Profit")
axes[0, 0].grid(axis="y", linestyle="--", alpha=0.4)
axes[0, 1].grid(axis="y", linestyle="--", alpha=0.4)
axes[1, 0].grid(axis="y", linestyle="--", alpha=0.4)
axes[1, 1].grid(axis="y", linestyle="--", alpha=0.4)
fig.suptitle("Superstore Sales Analysis Dashboard",
             fontsize=18, fontweight="bold")
plt.tight_layout()
plt.savefig("sales_dashboard.png", dpi=300)
plt.show()