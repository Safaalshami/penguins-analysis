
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
