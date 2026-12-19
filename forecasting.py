import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error, r2_score


# Load data
df = pd.read_csv("outputs/clean_housing_data.csv")

df = df[df["year"] >= 2003].copy()

df = df.sort_values(["local_authority_code", "year"])

grouped = df.groupby("local_authority_code")


# Current and previous year information
df["previous_ratio"] = grouped["affordability_ratio"].shift(1)

df["previous_year"] = grouped["year"].shift(1)

df["ratio_change"] = (
    df["affordability_ratio"] - df["previous_ratio"]
)


# Next year's target
df["target"] = grouped["affordability_ratio"].shift(-1)

df["target_year"] = grouped["year"].shift(-1)


# Keep consecutive years
df = df[
    (df["year"] - df["previous_year"] == 1) &
    (df["target_year"] - df["year"] == 1)
].copy()


# Feature selection
features = [
    "house_price",
    "annual_earnings",
    "affordability_ratio",
    "ratio_change"
]

df = df.dropna(subset=features + ["target"])


# Chronological split
train = df[df["target_year"] <= 2019]

validation = df[df["target_year"].between(2020, 2022)]

test = df[df["target_year"].between(2023, 2025)]


print("Training Records:", len(train))
print("Validation Records:", len(validation))
print("Testing Records:", len(test))


# Models
models = {
    "Linear Regression": LinearRegression(),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )
}


# Evaluation function
def evaluate(name, actual, predicted):

    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    r2 = r2_score(actual, predicted)

    return {
        "model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    }


# Validation performance
validation_results = [
    evaluate(
        "Persistence Baseline",
        validation["target"],
        validation["affordability_ratio"]
    )
]

for name, model in models.items():

    model.fit(train[features], train["target"])

    predictions = model.predict(validation[features])

    validation_results.append(
        evaluate(name, validation["target"], predictions)
    )

print("\nValidation Results:")
print(pd.DataFrame(validation_results).round(4))


# Refit using training and validation data
development = pd.concat([train, validation])

test_results = [
    evaluate(
        "Persistence Baseline",
        test["target"],
        test["affordability_ratio"]
    )
]

for name, model in models.items():

    model.fit(
        development[features],
        development["target"]
    )

    predictions = model.predict(test[features])

    test_results.append(
        evaluate(name, test["target"], predictions)
    )


# Final held-out results
results = pd.DataFrame(test_results)

print("\nFinal Test Results:")
print(results.round(4))

results.to_csv(
    "outputs/forecasting_results.csv",
    index=False
)

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# MAE comparison
sns.barplot(
    data=results,
    x="model",
    y="MAE",
    ax=axes[0],
    color="steelblue"
)

axes[0].set_title("Mean Absolute Error (Lower Is Better)")
axes[0].tick_params(axis="x", rotation=20)

# RMSE comparison
sns.barplot(
    data=results,
    x="model",
    y="RMSE",
    ax=axes[1],
    color="seagreen"
)

axes[1].set_title("Root Mean Squared Error (Lower Is Better)")
axes[1].tick_params(axis="x", rotation=20)

# Display values above bars
for ax in axes:
    for container in ax.containers:
        ax.bar_label(container, fmt="%.3f")

plt.tight_layout()

plt.savefig(
    "outputs/model_comparison.png",
    dpi=300
)

plt.show()