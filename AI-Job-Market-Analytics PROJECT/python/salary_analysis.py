import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Clean Salary Estimate column
df["Salary Estimate"] = df["Salary Estimate"].str.replace("(Glassdoor est.)", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("$", "", regex=False)
df["Salary Estimate"] = df["Salary Estimate"].str.replace("K", "", regex=False)

# Split into Min and Max Salary
df[["Min Salary", "Max Salary"]] = df["Salary Estimate"].str.split("-", expand=True)

# Convert to numbers
df["Min Salary"] = pd.to_numeric(df["Min Salary"], errors="coerce")
df["Max Salary"] = pd.to_numeric(df["Max Salary"], errors="coerce")

# Calculate Average Salary
df["Average Salary"] = (df["Min Salary"] + df["Max Salary"]) / 2

# Remove missing values
salary = df["Average Salary"].dropna()

# Create histogram
plt.figure(figsize=(10,6))
plt.hist(salary, bins=15)

plt.title("Distribution of Average Salaries")
plt.xlabel("Average Salary (K USD)")
plt.ylabel("Number of Jobs")

plt.tight_layout()
plt.show()