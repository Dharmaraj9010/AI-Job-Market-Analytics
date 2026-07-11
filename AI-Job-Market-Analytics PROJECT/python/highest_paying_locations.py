import pandas as pd

# Read dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Clean salary column
df["Salary Estimate"] = df["Salary Estimate"].str.replace("(Glassdoor est.)", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("$", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("K", "", regex=False)

# Split salary
df[["Min Salary", "Max Salary"]] = df["Salary Estimate"].str.split("-", expand=True)

# Convert to numeric
df["Min Salary"] = pd.to_numeric(df["Min Salary"], errors="coerce")
df["Max Salary"] = pd.to_numeric(df["Max Salary"], errors="coerce")

# Average Salary
df["Average Salary"] = (df["Min Salary"] + df["Max Salary"]) / 2

# Top 10 highest paying locations
top_locations = (
    df.groupby("Location")["Average Salary"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

print("Top 10 Highest Paying Locations\n")
print(top_locations)