import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------
# LOAD DATASET
# ---------------------------------

# Replace with your CSV file path
# Example: pd.read_csv('streaming_data.csv')

data = {
    'user_id': ['USR-00001','USR-00002','USR-00003','USR-00004','USR-00005','USR-00006'],
    'content_title': [
        'Jack Ryan: Ghost War',
        'Landman Season 2',
        'Landman Season 2',
        'Back in Action',
        'The Mandalorian and Grogu',
        'Moana 2'
    ],
    'platform': [
        'Prime Video',
        'Prime Video',
        'Prime Video',
        'Netflix',
        'Disney+',
        'Disney+'
    ],
    'genre': [
        'Spy Action',
        'Drama',
        'Drama',
        'Action Comedy',
        'Science Fiction Action',
        'Animated Musical'
    ],
    'age_group': ['35-44','35-44','45-54','55+','13-17','55+'],
    'total_hours_watched': [5.8,7.8,3.3,0.4,1.7,0.3],
    'avg_session_duration_min': [24,184,263,149,21,65]
}

# Create DataFrame

df = pd.DataFrame(data)

# ---------------------------------
# REMOVE DUPLICATES
# ---------------------------------

df = df.drop_duplicates(subset='user_id')

print('Cleaned Dataset:')
print(df)

# ---------------------------------
# GENRE ANALYSIS
# ---------------------------------

genre_watch = df.groupby('genre')['total_hours_watched'].sum()

print('\nTotal Hours Watched by Genre:')
print(genre_watch)

print('\nMost Watched Genre:')
print(genre_watch.idxmax())

# ---------------------------------
# BAR CHART - GENRE WATCH TIME
# ---------------------------------

plt.figure(figsize=(8,5))
plt.bar(genre_watch.index, genre_watch.values)
plt.title('Total Watch Time by Genre')
plt.xlabel('Genre')
plt.ylabel('Hours Watched')
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

# ---------------------------------
# AGE GROUP ANALYSIS
# ---------------------------------

age_analysis = df.groupby('age_group')['total_hours_watched'].sum()

print('\nWatch Time by Age Group:')
print(age_analysis)

# ---------------------------------
# PIE CHART - AGE GROUP WATCHING
# ---------------------------------

plt.figure(figsize=(7,7))
plt.pie(age_analysis.values,
        labels=age_analysis.index,
        autopct='%1.1f%%')
plt.title('Age Group Watch Time Distribution')
plt.show()

# ---------------------------------
# SESSION DURATION ANALYSIS
# ---------------------------------

session_analysis = df.groupby('age_group')['avg_session_duration_min'].mean()

print('\nAverage Session Duration by Age Group:')
print(session_analysis)

# ---------------------------------
# LINE CHART - SESSION DURATION
# ---------------------------------

plt.figure(figsize=(8,5))
plt.plot(session_analysis.index,
         session_analysis.values,
         marker='o')

plt.title('Average Session Duration by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Average Session Duration (Minutes)')
plt.grid(True)
plt.tight_layout()
plt.show()

# ---------------------------------
# MOST WATCHED PLATFORM
# ---------------------------------

platform_watch = df.groupby('platform')['total_hours_watched'].sum()

print('\nWatch Time by Platform:')
print(platform_watch)

# ---------------------------------
# PLATFORM VISUALIZATION
# ---------------------------------

plt.figure(figsize=(7,5))
plt.bar(platform_watch.index, platform_watch.values)
plt.title('Platform vs Total Watch Time')
plt.xlabel('Platform')
plt.ylabel('Hours Watched')
plt.tight_layout()
plt.show()

# ---------------------------------
# SAVE CLEANED DATASET
# ---------------------------------

df.to_csv('cleaned_streaming_data.csv', index=False)

print('\nCleaned dataset saved successfully!')
