import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("data/DataAnalyst.csv")

# Remove missing company names
df = df.dropna(subset=["Company Name"])

# Top 10 locations
top_locations = df["Location"].value_counts().head(10)

# Create bar chart
plt.figure(figsize=(10, 6))
top_locations.plot(kind="bar")

plt.title("Top 10 Hiring Locations")
plt.xlabel("Location")
plt.ylabel("Number of Jobs")

plt.tight_layout()
plt.show()