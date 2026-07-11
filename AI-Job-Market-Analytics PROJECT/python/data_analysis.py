import pandas as pd

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Remove rows with missing company names
df = df.dropna(subset=["Company Name"])

print("Top 10 Hiring Locations\n")

print(df["Location"].value_counts().head(10))