import pandas as pd
import matplotlib.pyplot as plt

# Read population dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Read metadata dataset
meta = pd.read_csv("Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv")

year = "2023"

# Keep only actual countries (Region is not null)
meta = meta[meta["Region"].notna()]

# Merge population data with metadata
df = df.merge(meta[["Country Code", "Region"]], on="Country Code")

# Remove missing population values
df = df.dropna(subset=[year])

# Get Top 10 countries
top10 = df.sort_values(by=year, ascending=False).head(10)

# Plot
plt.figure(figsize=(12,6))
plt.bar(top10["Country Name"], top10[year], color="steelblue")

plt.title(f"Top 10 Most Populated Countries ({year})")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("population_bar_chart.png")
plt.show()