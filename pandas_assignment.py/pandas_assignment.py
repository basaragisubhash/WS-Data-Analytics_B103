
import pandas as pd

df = pd.read_csv("billionaires_practice_dataset.csv")

# 1. Extract only the first name of each political leader
df["leader_first_name"] = (
    df["political_leader"]
    .str.extract(r"^\s*([A-Za-z]+)", expand=False)
)

# 2. Extract the four-digit year from political_leader
df["power_start_year"] = pd.to_numeric(
    df["political_leader"].str.extract(r"(\d{4})", expand=False),
    errors="coerce"
)

# 3. Calculate years_in_power using 2026
df["years_in_power"] = 2026 - df["power_start_year"]

# 4. Create leader_experience
def experience(years):
    if pd.isna(years):
        return "Unknown"
    elif years < 5:
        return "Beginner"
    elif years <= 10:
        return "Intermediate"
    else:
        return "Experienced"

df["leader_experience"] = df["years_in_power"].apply(experience)

# 5. Display all billionaire records where country_long is India
india_billionaires = df[df["country_long"] == "India"]
print("\n5. Indian Billionaires:")
print(india_billionaires)

# 6. Count billionaire records in each continent
continent_count = df["continent"].value_counts()
print("\n6. Billionaires in Each Continent:")
print(continent_count)

# 7. Find the top 5 countries by billionaire record count
top_5_countries = df["country_long"].value_counts().head(5)
print("\n7. Top 5 Countries:")
print(top_5_countries)

# 8. Create is_top_10_military
# Missing military ranks are treated as 0
df["is_top_10_military"] = (
    df["military_rank"].between(1, 10)
).fillna(False).astype(int)

# 9. Find leaders whose current tenure started after 2020
leaders_after_2020 = df[df["power_start_year"] > 2020]
print("\n9. Leaders Started After 2020:")
print(leaders_after_2020)

# 10. Find the continent with the lowest average military rank
average_military_rank = df.groupby("continent")["military_rank"].mean()

lowest_rank_continent = average_military_rank.idxmin()
print("\n10. Continent with Lowest Average Military Rank:")
print(lowest_rank_continent)
print(average_military_rank)

# 11. Create city_country
df["city_country"] = (
    df["city"].fillna("").astype(str) + ", " +
    df["country_long"].fillna("").astype(str)
).str.strip(", ")

# 12. Count unique political leader names
unique_leaders = df["political_leader"].nunique()
print("\n12. Unique Political Leaders:")
print(unique_leaders)

# 13. Display records where currency is USD (ignore case)
usd_records = df[
    df["currency"].astype("string").str.strip().str.upper() == "USD"
]
print("\n13. USD Records:")
print(usd_records)

# 14. Create leader_tenure_group
def tenure_group(years):
    if pd.isna(years):
        return "Unknown"
    elif years < 5:
        return "Short"
    elif years <= 10:
        return "Medium"
    else:
        return "Long"

df["leader_tenure_group"] = df["years_in_power"].apply(tenure_group)

# 15. Export final engineered dataset to CSV
df.to_csv("final_engineered_dataset.csv", index=False)

print("\n15. Final dataset exported successfully!")
