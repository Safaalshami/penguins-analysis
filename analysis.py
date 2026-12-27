
import pandas as pd
import numpy as np
from pathlib import Path

# Create the results directory if it does not exist
Path("results").mkdir(exist_ok=True)


# 1. Load and inspect the dataset

df = pd.read_csv("data/penguins.csv")

original_rows = len(df)

print("First five rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isna().sum())

# Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# Inspect categorical values
print("\nCategorical values:")
for column in ["species", "island", "sex"]:
    print(column, df[column].unique())

# Check invalid numerical measurements
numeric_columns = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]

print("\nNon-positive measurements:")
print((df[numeric_columns] <= 0).sum())


# 2. Data Cleaning

# Remove rows with missing bill length to keep accurate measurements.
df = df.dropna(subset=["bill_length_mm"])

# Remove rows with missing bill depth to avoid estimated measurements.
df = df.dropna(subset=["bill_depth_mm"])

# Remove rows with missing flipper length to keep reliable measurements.
df = df.dropna(subset=["flipper_length_mm"])

# Remove rows with missing body mass to ensure accurate weight analysis.
df = df.dropna(subset=["body_mass_g"])

# Replace missing sex values with Unknown to avoid guessing the sex.
df["sex"] = df["sex"].fillna("Unknown")

# Reset the index after removing rows.
df = df.reset_index(drop=True)

print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\nShape after cleaning:")
print(df.shape)

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

# Document before and after cleaning counts
print("\nCleaning Summary:")
print("Rows before cleaning:", original_rows)
print("Rows after cleaning:", len(df))
print("Rows removed:", original_rows - len(df))

# Export the cleaned dataset
df.to_csv("data/penguins_cleaned.csv", index=False)

print("\nCleaned dataset saved to data/penguins_cleaned.csv")


# 3. Select rows and columns using loc

print("\nSelection using loc:")
print(df.loc[0:4, ["species", "body_mass_g"]])


# 4. Select rows and columns using iloc

print("\nSelection using iloc:")
print(df.iloc[0:5, 0:3])


# 5. Filter penguins using two conditions

filtered = df[(df["body_mass_g"] > 4000) &
              (df["flipper_length_mm"] > 200)]

print("\nHeavy penguins with long flippers:")
print(filtered.head())
print("Number of matching penguins:", len(filtered))


# 6. Create a new column for body mass in kilograms

df["body_mass_kg"] = df["body_mass_g"] / 1000

print("\nBody mass in kilograms:")
print(df[["species", "body_mass_g", "body_mass_kg"]].head())


# 7. Sort penguins by body mass

print("\nTop 5 heaviest penguins:")
print(df.sort_values(by="body_mass_g", ascending=False).head(5))


# 8. Calculate mean and count for each species

print("\nBody mass statistics by species:")
print(df.groupby("species")["body_mass_g"].agg(["mean", "count"]))


# 9. NumPy Analysis

# Convert body mass column to a NumPy array
x = df["body_mass_g"].to_numpy()

print("\nNumPy Analysis:")

# Calculate numerical statistics
print("Mean body mass:", np.mean(x))
print("Standard deviation:", np.std(x))
print("Maximum body mass:", np.max(x))
print("Index of maximum body mass:", np.argmax(x))

# Label penguins according to their body mass
labels = np.where(x > 4000, "Heavy", "Not Heavy")

print("\nFirst 10 weight labels:")
print(labels[:10])

# Normalize body mass using broadcasting
normalized = (x - x.mean()) / x.std()

print("\nFirst 10 normalized values:")
print(normalized[:10])

# Pandas std() uses ddof=1 (sample standard deviation).
# NumPy std() uses ddof=0 (population standard deviation).
# Therefore, Pandas gives a slightly higher standard deviation.

print("\nStandard deviation comparison:")
print("Pandas std:", df["body_mass_g"].std())
print("NumPy std:", np.std(x))


# 10. Grouped Summary Table

summary = df.groupby("species")["body_mass_g"].agg(["mean", "max"])

print("\nGrouped Summary Table:")
print(summary)

# Save the summary table to a CSV file
summary.to_csv("results/summary.csv")

print("\nSummary saved to results/summary.csv")


# 11. Calculate Z-score using NumPy

x = df["body_mass_g"].to_numpy()

df["body_mass_zscore"] = (x - x.mean()) / x.std()

print("\nFirst five body mass Z-scores:")
print(df["body_mass_zscore"].head())


# 12. Interpretation of results

highest_mean_species = summary["mean"].idxmax()

print("\nAnalysis Interpretation:")

print(
    f"{len(filtered)} penguins have a body mass greater "
    "than 4000 g and a flipper length greater than 200 mm."
)

print(
    f"{highest_mean_species} penguins have the highest "
    f"average body mass ({summary.loc[highest_mean_species, 'mean']:.2f} g)."
)

print(f"The overall average body mass is {np.mean(x):.2f} g.")

print("\nAnalysis completed successfully.")
