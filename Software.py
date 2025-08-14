import pandas as pd
import datetime
import matplotlib.pyplot as plt

# Read data and create an explicit copy
data = pd.read_csv('Netflix_Dataset.csv')
df = data.dropna().copy()  # Create explicit copy

show_id = df['Show_Id']
category = df['Category']
title = df['Title']
director = df['Director']
cast = df['Cast']
countries = df['Country']
release_date = df['Release_Date']
rating = df['Rating']
duration = df['Duration']
type = df['Type']
description = df['Description']
movies_df = df[df['Category'] == 'Movie']
tvshows_df = df[df['Category'] == 'TV Show']

def durationclenser():
    duration = df['Duration']
    duration = duration.str.replace(' Season', '')
    duration = duration.str.replace('s', '')  # Handle plural 'Seasons'
    duration = duration.str.replace(' min', '')
    return duration.astype(int)  # Convert to integers
def getyear():
    clean_dates = df['Release_Date'].str.strip()
    dates = pd.to_datetime(clean_dates, format='%B %d, %Y')
    return dates.dt.year
def get_genres():
    genres_list = []
    for genre in genres:
        for g in genre:
            g = g.strip()
            if g not in genres_list:
                genres_list.append(g)
    return genres_list


# Use loc for assignments
df.loc[:, 'Year'] = getyear()
newDuration = durationclenser()



        
if "Year" in df.columns and pd.api.types.is_integer_dtype(df["Year"]):
    df["Year"] = df["Year"].astype("Int64")
else:
    # Prefer an explicit Release_Year column if it exists
    if "Release_Year" in df.columns:
        df["Year"] = pd.to_numeric(df["Release_Year"], errors="coerce").astype("Int64")


# Keep rows with a valid Year
df = df[df["Year"].notna()].copy()

# ---------- GENRE SPLIT/CLEAN (NO 'type' VARIABLE!) ----------

def split_clean_types(val):
    """Return a clean list of genres from a cell (handles NaN, lists, strings)."""
    if isinstance(val, list):
        items = val
    elif pd.isna(val):
        items = []
    else:
        items = str(val).split(",")
    # strip, drop empties; normalize double spaces
    items = [s.strip() for s in items if isinstance(s, str)]
    items = [s for s in items if s]  # drop empty strings
    return items

# Apply split/clean and explode
df["Type"] = df["Type"].apply(split_clean_types)
exploded = df.explode("Type").copy()

# Optional: drop rows with missing/unknown genres
exploded = exploded[exploded["Type"].notna() & (exploded["Type"].str.len() > 0)]

# ---------- COUNT GENRES PER YEAR ----------
genre_counts = (
    exploded.groupby(["Year", "Type"], as_index=False)
            .size()
            .rename(columns={"size": "Count"})
            .sort_values(["Year", "Count"], ascending=[True, False])
            .reset_index(drop=True)
)

print("\n=== Sample (top 15 rows) ===")
print(genre_counts.head(15))

# Example: inspect a single year (change 2008 to any year you like)
yr = int(genre_counts["Year"].dropna().min())  # earliest year present
print(f"\n=== Top genres in {yr} ===")
print(genre_counts[genre_counts["Year"] == yr].nlargest(10, "Count"))

# ---------- OPTIONAL: STACKED BAR CHART (TOP K GENRES FOR READABILITY) ----------
# Choose top K genres overall to avoid a messy legend
K = 12
topK_genres = (
    genre_counts.groupby("Type")["Count"].sum().nlargest(K).index.tolist()
)


plot_df = (
    genre_counts[genre_counts["Type"].isin(topK_genres)]
    .pivot(index="Year", columns="Type", values="Count")
    .fillna(0)
    .sort_index()
)

# Plot
ax = plot_df.plot(kind="bar", stacked=True, figsize=(14, 8), width=0.85)
ax.set_title("Netflix Genre Counts per Year (Top Genres)")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Titles")
ax.legend(title="Genre", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()