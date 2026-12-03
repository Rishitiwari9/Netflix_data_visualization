import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Neatflix.csv")

#cleaning the data

df = df.dropna(subset=['show_id','type','title','director','cast','country','date_added','release_year','rating','duration','listed_in','description'])
type_counts = df['type'].value_counts()
plt.figure(figsize=(6, 4))
plt.bar(type_counts.index, type_counts.values, color=['blue', 'orange'])
plt.title('Count of Movies and TV Shows')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.show()
#rating distribution
rating_counts = df['rating'].value_counts()
plt.figure(figsize=(8, 6))
plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('proportion of Ratings')
plt.tight_layout()
plt.show()
#movie duration distribution
movie_df = df[df['type'] == 'Movie']
movie_df['duration'] = movie_df['duration'].str.replace(' min', '').astype(int)

plt.figure(figsize=(10, 6))
plt.hist(movie_df['duration'], bins=20, color='green', edgecolor='black')
plt.title('Distribution of Movie Durations')
plt.xlabel('Duration (minutes)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('movie_duration_distribution.png')
plt.show()
# release year distribution
release_counts = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10, 6))
plt.scatter(release_counts.index, release_counts.values, color='purple')
plt.title('Release Year Distribution')
plt.xlabel('Release Year')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('release_year_distribution.png')
plt.show()
# country distribution
country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(10, 6))
plt.barh(country_counts.index, country_counts.values, color='teal')
plt.title('Top 10 Countries by Number of Shows')
plt.xlabel('Count')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('top_countries.png')
plt.show()

content_by_year = df.groupby('release_year')['type'].value_counts().unstack().fillna(0)

fig, ax = plt.subplots(1 ,2 ,figsize=(12, 6))

#first plot for Movies
ax[0].plot(content_by_year.index, content_by_year['Movie'], label='Movies', color='blue')
ax[0].set_title('Number of Movies Released Each Year')
ax[0].set_xlabel('Release Year')
ax[0].set_ylabel('Count')

#second plot for TV Shows
ax[1].plot(content_by_year.index, content_by_year['TV Show'], label='TV Shows', color='orange')
ax[1].set_title('Number of TV Shows Released Each Year')
ax[1].set_xlabel('Release Year')
ax[1].set_ylabel('Count')

fig.suptitle('Content Release Trends Over the Years')
plt.tight_layout()
plt.savefig('content_release_trends.png')
plt.show()