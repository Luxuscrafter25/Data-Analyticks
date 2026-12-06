from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
REPORTS = ROOT / "reports"
CHARTS = ROOT / "visualizations"
REPORTS.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])

# Basic data checks
print("Rows:", len(df))
print("Missing values:\n", df.isna().sum())
print("\nOverview:\n", df[["quantity", "unit_price", "revenue"]].describe().round(2))

# Revenue by product and region
product_sales = (df.groupby("product", as_index=False)["revenue"]
                 .sum().sort_values("revenue", ascending=False))
region_sales = (df.groupby("region", as_index=False)["revenue"]
                .sum().sort_values("revenue", ascending=False))
monthly_sales = (df.set_index("order_date").resample("ME")["revenue"]
                 .sum().rename("revenue").reset_index())

product_sales.to_csv(REPORTS / "revenue_by_product.csv", index=False)
region_sales.to_csv(REPORTS / "revenue_by_region.csv", index=False)
monthly_sales.to_csv(REPORTS / "monthly_revenue.csv", index=False)

print("\nRevenue by product:\n", product_sales.to_string(index=False))
print("\nRevenue by region:\n", region_sales.to_string(index=False))

# Charts
for name, data, x, y, title in [
    ("revenue_by_product.png", product_sales, "product", "revenue", "Revenue by product"),
    ("revenue_by_region.png", region_sales, "region", "revenue", "Revenue by region"),
]:
    ax = data.plot(kind="bar", x=x, y=y, legend=False, title=title)
    ax.set_xlabel("")
    ax.set_ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(CHARTS / name, dpi=150)
    plt.close()

ax = monthly_sales.plot(x="order_date", y="revenue", legend=False,
                        title="Monthly revenue", marker="o")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
plt.tight_layout()
plt.savefig(CHARTS / "monthly_revenue.png", dpi=150)
plt.close()

print(f"\nFinished. Reports: {REPORTS} | Charts: {CHARTS}")
