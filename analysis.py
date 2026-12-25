
import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("data/penguins.csv")

# Display the first five rows
print("First five rows:")
print(df.head())

# Display the number of rows and columns
print("\nDataset shape:")
print(df.shape)

# Display column data types
print("\nData types:")
print(df.dtypes)

# Check missing values
print("\nMissing values:")
print(df.isna().sum())

# Data Cleaning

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

# Reset the index after removing rows
df = df.reset_index(drop=True)

print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\nShape after cleaning:")
print(df.shape)


# Select rows and columns using loc
print("\nSelection using loc:")
print(df.loc[0:4, ["species", "body_mass_g"]])

# Select rows and columns using iloc
print("\nSelection using iloc:")
print(df.iloc[0:5, 0:3])

# Filter penguins using two conditions
filtered = df[(df["body_mass_g"] > 4000) &
              (df["flipper_length_mm"] > 200)]

print("\nHeavy penguins with long flippers:")
print(filtered.head())
print("Number of matching penguins:", len(filtered))

# Create a new column for body mass in kilograms
df["body_mass_kg"] = df["body_mass_g"] / 1000

print("\nBody mass in kilograms:")
print(df[["species", "body_mass_g", "body_mass_kg"]].head())

# Sort penguins by body mass
print("\nTop 5 heaviest penguins:")
print(df.sort_values(by="body_mass_g", ascending=False).head(5))

# Calculate mean and count for each species
print("\nBody mass statistics by species:")
print(df.groupby("species")["body_mass_g"].agg(["mean", "count"]))


# Select rows and columns using loc
print("\nSelection using loc:")
print(df.loc[0:4, ["species", "body_mass_g"]])

# Select rows and columns using iloc
print("\nSelection using iloc:")
print(df.iloc[0:5, 0:3])

# Filter using two conditions
filtered = df[(df["body_mass_g"] > 4000) &
              (df["flipper_length_mm"] > 200)]

print("\nHeavy penguins with long flippers:")
print(filtered.head())
print("Number of matching penguins:", len(filtered))

# Convert body mass from grams to kilograms
df["body_mass_kg"] = df["body_mass_g"] / 1000

print("\nBody mass in kilograms:")
print(df[["species", "body_mass_g", "body_mass_kg"]].head())

# Sort by body mass
print("\nTop 5 heaviest penguins:")
print(df.sort_values(by="body_mass_g", ascending=False).head(5))

# Group by species and calculate mean and count
print("\nBody mass statistics by species:")
print(df.groupby("species")["body_mass_g"].agg(["mean", "count"]))

