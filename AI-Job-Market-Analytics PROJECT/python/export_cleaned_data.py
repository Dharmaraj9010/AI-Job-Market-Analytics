import pandas as pd

# Read dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Remove missing company names
df = df.dropna(subset=["Company Name"])

# Clean company names
df["Company Name"] = df["Company Name"].str.split("\n").str[0]

# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("Cleaned dataset exported successfully!")