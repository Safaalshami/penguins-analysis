
import pandas as pd
import numpy as np

# 1. Load and inspect the dataset

df = pd.read_csv("data/penguins.csv")

print("First five rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isna().sum())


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
