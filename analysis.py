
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

