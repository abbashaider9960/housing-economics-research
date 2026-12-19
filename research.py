import pandas as pd
import re

file_path = "data/housing_affordability.xlsx"

# Common geographical columns
geo_columns = [
    "region_code",
    "region_name",
    "local_authority_code",
    "local_authority_name"
]


# Function for cleaning each sheet
def clean_sheet(sheet_name, value_name):

    df = pd.read_excel(
        file_path,
        sheet_name=sheet_name,
        header=1
    )

    # Rename geographical columns
    df = df.rename(columns=dict(zip(df.columns[:4], geo_columns)))

    # Identify year columns
    year_columns = {}

    for column in df.columns[4:]:
        match = re.match(
            r"^(?:Year ending Sep\s+)?(\d{4})\b",
            str(column).strip()
        )

        if match:
            year = int(match.group(1))

            if 1997 <= year <= 2025:
                year_columns[column] = year

    # Keep relevant columns only
    df = df[geo_columns + list(year_columns)]

    # Standardise year column names
    df = df.rename(columns=year_columns)

    # Remove non-data rows
    valid_codes = df["local_authority_code"].astype(str).str.fullmatch(
        r"[EW]\d{8}", na=False
    )

    df = df[valid_codes].copy()

    # Convert wide data into long data
    df = df.melt(
        id_vars=geo_columns,
        var_name="year",
        value_name=value_name
    )

    # Convert values into numeric format
    df["year"] = df["year"].astype(int)

    df[value_name] = pd.to_numeric(
        df[value_name],
        errors="coerce"
    )

    return df


# Clean all three datasets
prices = clean_sheet("5a", "house_price")

earnings = clean_sheet("5b", "annual_earnings")

affordability = clean_sheet("5c", "affordability_ratio")


# Combine datasets
merge_keys = geo_columns + ["year"]

df = prices.merge(
    earnings,
    on=merge_keys,
    how="outer",
    validate="one_to_one"
)

df = df.merge(
    affordability,
    on=merge_keys,
    how="outer",
    validate="one_to_one"
)


# Inspect combined dataset
print("Final Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head().to_string(index=False))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nYears Available:")
print(sorted(df["year"].unique()))

print("\nTotal Local Authorities:")
print(df["local_authority_code"].nunique())


# Save cleaned dataset
df.to_csv(
    "outputs/clean_housing_data.csv",
    index=False
)

print("\nClean dataset saved successfully!")