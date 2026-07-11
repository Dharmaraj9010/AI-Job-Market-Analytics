import pandas as pd

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Number of rows before cleaning
print("Rows before cleaning:", len(df))

# Remove rows where Company Name is missing
df = df.dropna(subset=["Company Name"])

# Number of rows after cleaning
print("Rows after cleaning:", len(df))