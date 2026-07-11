import pandas as pd

# Read dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Clean company names (remove ratings after newline)
df["Company Name"] = df["Company Name"].str.split("\n").str[0]

# Clean salary column
df["Salary Estimate"] = df["Salary Estimate"].str.replace("(Glassdoor est.)", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("$", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("K", "", regex=False)

# Split salary
df[["Min Salary", "Max Salary"]] = df["Salary Estimate"].str.split("-", expand=True)

# Convert to numbers
df["Min Salary"] = pd.to_numeric(df["Min Salary"], errors="coerce")
df["Max Salary"] = pd.to_numeric(df["Max Salary"], errors="coerce")

# Average salary
df["Average Salary"] = (df["Min Salary"] + df["Max Salary"]) / 2

# Remove missing company names
df = df.dropna(subset=["Company Name"])

# Top 10 highest paying companies
top_companies = (
    df.groupby("Company Name")["Average Salary"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

print(top_companies)