# STEP 1: Import Libraries

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# STEP 2: Create Output Folder

output_dir = "CodeAlpha_DataVisualization/visuals"
os.makedirs(output_dir, exist_ok=True)

# STEP 3: Create Dataset

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Electronics": [45000, 48000, 52000, 60000, 58000, 62000],
    "Clothing": [30000, 32000, 35000, 40000, 42000, 45000],
    "Groceries": [20000, 22000, 25000, 27000, 30000, 32000]
}

df = pd.DataFrame(data)

# STEP 4: Improve Visual Style

sns.set_theme(
    style="whitegrid",
    context="talk",      # larger fonts
    palette="deep"
)

# STEP 5: Line Plot – Monthly Sales Trend

plt.figure(figsize=(12, 6))

sns.lineplot(x="Month", y="Electronics", data=df, marker="o", linewidth=3)
sns.lineplot(x="Month", y="Clothing", data=df, marker="o", linewidth=3)
sns.lineplot(x="Month", y="Groceries", data=df, marker="o", linewidth=3)

plt.title("Monthly Sales Trend", fontsize=18, weight="bold")
plt.xlabel("Month")
plt.ylabel("Sales Amount")
plt.tight_layout()

plt.savefig(
    f"{output_dir}/monthly_sales_trend.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# STEP 6: Bar Plot – June Sales Comparison

june_sales = df[df["Month"] == "Jun"].drop("Month", axis=1)

plt.figure(figsize=(8, 6))
sns.barplot(data=june_sales)

plt.title("Category-wise Sales in June", fontsize=18, weight="bold")
plt.ylabel("Sales Amount")
plt.tight_layout()

plt.savefig(
    f"{output_dir}/june_sales_bar.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# STEP 7: Pie Chart – Sales Distribution in June

plt.figure(figsize=(7, 7))

plt.pie(
    june_sales.values[0],
    labels=june_sales.columns,
    autopct="%1.1f%%",
    startangle=140,
    textprops={"fontsize": 12}
)

plt.title("Sales Distribution in June", fontsize=18, weight="bold")
plt.tight_layout()

plt.savefig(
    f"{output_dir}/june_sales_pie.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

