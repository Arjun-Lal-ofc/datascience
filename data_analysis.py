# ```python
import pandas as pd

# Load dataset
df = pd.read_csv("D:\Download\ds project 1\streaming_dataset_2000.csv")

# -----------------------------
# CLEANING THE DATA
# -----------------------------

# 1. Remove duplicate user_id
df = df.drop_duplicates(subset="user_id")

# 2. Correct content_title values
df["content_title"] = df["content_title"].replace({
    "Landman – S2": "Landman Season 2",
    "The Mandalorian & Grogu": "The Mandalorian and Grogu"
})

# 3. Standardize platform names
df["platform"] = df["platform"].replace({
    "Amazon Prime": "Prime Video"
})

# 4. Standardize genre names
df["genre"] = df["genre"].replace({
    "Action/Spy": "Spy Action",
    "Action/Comedy": "Action Comedy",
    "Sci-Fi/Action": "Science Fiction Action",
    "Animation/Musical": "Animated Musical"
})

# -----------------------------
# ANALYSIS
# -----------------------------

# Genre with highest watching time
genre_watch = df.groupby("genre")["total_hours_watched"].sum()

print("\nTotal Hours Watched by Genre:")
print(genre_watch)

print("\nMost Watched Genre:")
print(genre_watch.idxmax())

# -----------------------------
# AGE GROUP ANALYSIS
# -----------------------------

age_analysis = df.groupby("age_group").agg({
    "total_hours_watched": "sum",
    "avg_session_duration_min": "mean"
})

print("\nAge Group Analysis:")
print(age_analysis)

# -----------------------------
# MOST WATCHED GENRE BY AGE GROUP
# -----------------------------

age_genre = df.groupby(["age_group", "genre"])["total_hours_watched"].sum()

print("\nGenre Preference by Age Group:")
print(age_genre)

# -----------------------------
# SAVE CLEANED DATASET
# -----------------------------

df.to_csv("cleaned_streaming_data.csv", index=False)

print("\nCleaned dataset saved successfully!")

