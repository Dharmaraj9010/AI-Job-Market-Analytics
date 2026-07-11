# AI Job Market Analytics Project
# Developer: Dharma Raj

import pandas as pd

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Clean company names
df["Company Name"] = df["Company Name"].fillna("Unknown")
df["Company Name"] = df["Company Name"].str.split("\n").str[0]

# Clean salary column
df["Salary Estimate"] = df["Salary Estimate"].str.replace("(Glassdoor est.)", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("$", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("K", "", regex=False)

# Split salary
df[["Min Salary", "Max Salary"]] = df["Salary Estimate"].str.split("-", expand=True)

# Convert to numeric
df["Min Salary"] = pd.to_numeric(df["Min Salary"], errors="coerce")
df["Max Salary"] = pd.to_numeric(df["Max Salary"], errors="coerce")

# Calculate average salary
df["Average Salary"] = (df["Min Salary"] + df["Max Salary"]) / 2

print("=" * 50)
print("AI JOB MARKET ANALYTICS PROJECT")
print("=" * 50)

print("\nDataset Summary")
print("-" * 50)
print("Total Jobs:", len(df))
print("Unique Companies:", df["Company Name"].nunique())
print("Unique Locations:", df["Location"].nunique())

print("\nTop 5 Hiring Companies")
print("-" * 50)
print(df["Company Name"].value_counts().head())

print("\nTop 5 Hiring Locations")
print("-" * 50)
print(df["Location"].value_counts().head())

print("\nSalary Statistics")
print("-" * 50)
print("Highest Average Salary:", df["Average Salary"].max(), "K")
print("Lowest Average Salary:", df["Average Salary"].min(), "K")
print("Overall Average Salary:", round(df["Average Salary"].mean(), 2), "K")

print("\nProject Analysis Completed Successfully!")