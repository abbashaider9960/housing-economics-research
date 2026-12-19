import pandas as pd

df = pd.read_csv("outputs/clean_housing_data.csv")

# 1. Check duplicate observations
duplicates = df.duplicated(
    subset=["local_authority_code", "year"]
).sum()

print("Duplicate Observations:", duplicates)


# 2. Missing value percentage
missing_percentage = (df.isnull().mean() * 100).round(2)

print("\nMissing Value Percentage:")
print(missing_percentage)


# 3. Check invalid values
numeric_columns = [
    "house_price",
    "annual_earnings",
    "affordability_ratio"
]

print("\nZero or Negative Values:")
print((df[numeric_columns] <= 0).sum())


# 4. Validate affordability ratio
df["calculated_ratio"] = (
    df["house_price"] / df["annual_earnings"]
)

df["ratio_difference"] = (
    df["calculated_ratio"] -
    df["affordability_ratio"]
).abs()

print("\nMaximum Ratio Difference:")
print(df["ratio_difference"].max())

print("\nDifferences Greater Than 0.01:")
print((df["ratio_difference"] > 0.01).sum())


# 5. Analyse missing earnings by year
print("\nMissing Earnings by Year:")

missing_by_year = df.groupby("year")[
    "annual_earnings"
].apply(lambda x: x.isnull().sum())

print(missing_by_year)


# 6. Descriptive statistics
print("\nDescriptive Statistics:")
print(df[numeric_columns].describe().round(2))