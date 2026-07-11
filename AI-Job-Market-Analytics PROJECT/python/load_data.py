import pandas as pd

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Show rows where Company Name is missing
missing_company = df[df["Company Name"].isnull()]

print(missing_company)