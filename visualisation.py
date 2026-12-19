import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

# Load data from SQL database
with sqlite3.connect("outputs/housing_research.db") as conn:
    df = pd.read_sql_query("SELECT * FROM housing", conn)

# Main analysis period
df = df[df["year"] >= 2003].copy()

sns.set_theme(style="whitegrid")


# Graph 1: Historical affordability trends

selected_areas = [
    "Cardiff",
    "Kensington and Chelsea",
    "Hyndburn"
]

selected_data = df[
    df["local_authority_name"].isin(selected_areas)
]

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=selected_data,
    x="year",
    y="affordability_ratio",
    hue="local_authority_name",
    linewidth=2
)

plt.title("Housing Affordability Trends (2003–2025)")
plt.xlabel("Year")
plt.ylabel("House Price to Earnings Ratio")
plt.legend(title="Local Authority")
plt.tight_layout()

plt.savefig(
    "outputs/affordability_trends.png",
    dpi=300
)

plt.show()


# Graph 2: Regional affordability comparison

latest = df[df["year"] == 2025]

region_summary = (
    latest.groupby("region_name")["affordability_ratio"]
    .median()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 6))

region_summary.plot(kind="bar", color="steelblue")

plt.title("Median Local Authority Affordability Ratio by Region (2025)")
plt.xlabel("Region")
plt.ylabel("Median Affordability Ratio")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    "outputs/regional_affordability.png",
    dpi=300
)

plt.show()


# Graph 3: Affordability inequality over time

yearly_stats = df.groupby("year")["affordability_ratio"]

median_ratio = yearly_stats.median()
q1 = yearly_stats.quantile(0.25)
q3 = yearly_stats.quantile(0.75)

plt.figure(figsize=(12, 6))

plt.plot(
    median_ratio.index,
    median_ratio.values,
    label="Median Local Authority Ratio",
    color="darkblue"
)

plt.fill_between(
    median_ratio.index,
    q1.values,
    q3.values,
    alpha=0.25,
    color="blue",
    label="Interquartile Range"
)

plt.title("Housing Affordability and Regional Dispersion")
plt.xlabel("Year")
plt.ylabel("Affordability Ratio")
plt.legend()
plt.tight_layout()

plt.savefig(
    "outputs/affordability_inequality.png",
    dpi=300
)

plt.show()