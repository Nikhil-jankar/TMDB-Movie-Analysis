import requests
import pandas as pd
import time
import matplotlib.pyplot as plt

api_key = "a7795229066b3ef9eb27248440da7def"

all_movies = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for page in range(1, 11):

    retries = 3

    while retries > 0:

        try:

            url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={api_key}&page={page}"

            response = requests.get(
                url,
                headers=headers,
                timeout=20
            )

            if response.status_code == 200:

                data = response.json()

                all_movies.extend(
                    data['results']
                )

                print(f"Page {page} Success")

                break

        except Exception as e:

            retries -= 1

            print(
                f"Page {page} failed. Retries left: {retries}"
            )

            time.sleep(2)

print("Total Movies:", len(all_movies))

df = pd.DataFrame(all_movies)

print(df.shape)

print(df.columns.tolist())

df = df[
[
'title',
'vote_average',
'vote_count',
'popularity',
'release_date',
'original_language'
]
]

print(df.isnull().sum())

df['release_date'] = pd.to_datetime(
    df['release_date']
)

df['year'] = df['release_date'].dt.year

top10 = df.sort_values(
    by='vote_average',
    ascending=False
).head(10)

print(top10[['title','vote_average']])



top10 = df.sort_values(
    by='vote_average',
    ascending=False
).head(10)

plt.figure(figsize=(12,6))

plt.bar(
    top10['title'],
    top10['vote_average']
)

plt.xticks(rotation=45)

plt.title(
    'Top 10 Rated Movies'
)

plt.xlabel('Movie')

plt.ylabel('Rating')

plt.tight_layout()

plt.show()

df.to_csv(
    'output/final_movies.csv',
    index=False
)