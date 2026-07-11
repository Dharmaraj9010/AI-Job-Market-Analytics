# AI Job Market Analytics Project
# Developer: Dharma Raj
# Module: Missing Values Analysis

import pandas as pd

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Show missing values
print("Missing Values in Each Column\n")
print(df.isnull().sum())

# Show rows with missing Company Name
print("\nRows with Missing Company Name\n")
print(df[df["Company Name"].isnull()])