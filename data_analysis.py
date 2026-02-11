import pandas as pd
import matplotlib.pyplot as plt
import folium
from collections import Counter

# Load Dataset
df = pd.read_csv("dataset.csv")

# ---------------- LEVEL 1 ----------------

# Task 1 - Top Cuisines
cuisines = df['Cuisines'].dropna().str.split(', ').explode()
print("\nTop 3 Cuisines:\n", cuisines.value_counts().head(3))

# Task 2 - City Analysis
print("\nCity with most restaurants:", df['City'].value_counts().idxmax())
print("City with highest avg rating:", df.groupby('City')['Aggregate rating'].mean().idxmax())

# Task 3 - Price Range Distribution
df['Price range'].value_counts().plot(kind='bar')
plt.title("Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Count")
plt.show()

# Task 4 - Online Delivery
print("\nOnline Delivery %:\n", df['Has Online delivery'].value_counts(normalize=True) * 100)

# ---------------- LEVEL 2 ----------------

# Cuisine Combinations
print("\nTop Cuisine Combinations:\n", Counter(df['Cuisines'].dropna()).most_common(5))

# Geographic Map
m = folium.Map(location=[df['Latitude'].mean(), df['Longitude'].mean()], zoom_start=5)
for _, r in df.dropna(subset=['Latitude','Longitude']).iterrows():
    folium.CircleMarker([r['Latitude'], r['Longitude']], radius=2).add_to(m)

m.save("restaurant_map.html")
print("\nMap saved as restaurant_map.html")

# ---------------- LEVEL 3 ----------------

# Votes vs Rating Correlation
print("\nVotes vs Rating Correlation:\n", df[['Votes','Aggregate rating']].corr())
