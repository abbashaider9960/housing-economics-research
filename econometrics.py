import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

# Load cleaned data
df = pd.read_csv("outputs/clean_housing_data.csv")

# Main analysis period
df = df[df["year"] >= 2003].copy()

# Remove missing observations required for regression
df = df.dropna(subset=["house_price", "annual_earnings"])

# Log transformation
df["log_house_price"] = np.log(df["house_price"])
df["log_earnings"] = np.log(df["annual_earnings"])


# Model 1: Pooled OLS
model_1 = smf.ols(
    "log_house_price ~ log_earnings",
    data=df
).fit(
    cov_type="cluster",
    cov_kwds={"groups": df["local_authority_code"]}
)


# Model 2: Two-Way Fixed Effects
model_2 = smf.ols(
    "log_house_price ~ log_earnings + C(local_authority_code) + C(year)",
    data=df
).fit(
    cov_type="cluster",
    cov_kwds={"groups": df["local_authority_code"]}
)


# Compare models
for name, model in [
    ("Pooled OLS", model_1),
    ("Two-Way Fixed Effects", model_2)
]:

    print(f"\n{name}")
    print("Observations:", int(model.nobs))
    print("Earnings Coefficient:", model.params["log_earnings"])
    print("Standard Error:", model.bse["log_earnings"])
    print("P-Value:", model.pvalues["log_earnings"])
    print("R-Squared:", model.rsquared)

    print("95% Confidence Interval:")
    print(model.conf_int().loc["log_earnings"])


    # Robustness Test 1: Exclude provisional year 2025

older_data = df[df["year"] < 2025].copy()

model_3 = smf.ols(
    "log_house_price ~ log_earnings + C(local_authority_code) + C(year)",
    data=older_data
).fit(
    cov_type="cluster",
    cov_kwds={"groups": older_data["local_authority_code"]}
)

print("\nRobustness Test 1: Excluding 2025")
print("Observations:", int(model_3.nobs))
print("Coefficient:", model_3.params["log_earnings"])
print("P-Value:", model_3.pvalues["log_earnings"])
print("Confidence Interval:")
print(model_3.conf_int().loc["log_earnings"])


# Robustness Test 2: First Differences

panel = df.sort_values(
    ["local_authority_code", "year"]
).copy()

panel["price_growth"] = panel.groupby(
    "local_authority_code"
)["log_house_price"].diff()

panel["earnings_growth"] = panel.groupby(
    "local_authority_code"
)["log_earnings"].diff()

panel["year_gap"] = panel.groupby(
    "local_authority_code"
)["year"].diff()

# Keep consecutive annual observations
panel = panel[panel["year_gap"] == 1].copy()

panel = panel.dropna(
    subset=["price_growth", "earnings_growth"]
)

model_4 = smf.ols(
    "price_growth ~ earnings_growth + C(year)",
    data=panel
).fit(
    cov_type="cluster",
    cov_kwds={"groups": panel["local_authority_code"]}
)

print("\nRobustness Test 2: First Differences")
print("Observations:", int(model_4.nobs))
print("Coefficient:", model_4.params["earnings_growth"])
print("P-Value:", model_4.pvalues["earnings_growth"])
print("Confidence Interval:")
print(model_4.conf_int().loc["earnings_growth"])


results = pd.DataFrame([
    {
        "model": name,
        "observations": int(model.nobs),
        "coefficient": model.params[variable],
        "p_value": model.pvalues[variable],
        "ci_lower": model.conf_int().loc[variable, 0],
        "ci_upper": model.conf_int().loc[variable, 1]
    }
    for name, model, variable in [
        ("Pooled OLS", model_1, "log_earnings"),
        ("Two-Way Fixed Effects", model_2, "log_earnings"),
        ("Excluding 2025", model_3, "log_earnings"),
        ("First Differences", model_4, "earnings_growth")
    ]
])

results.to_csv("outputs/econometric_results.csv", index=False)