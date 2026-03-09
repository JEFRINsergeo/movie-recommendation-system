import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("dataset/movies.csv")

# Replace | with space
movies['genres'] = movies['genres'].str.replace("|", " ")

# Convert text to vectors
cv = CountVectorizer()
genre_matrix = cv.fit_transform(movies['genres'])

# Calculate similarity
similarity = cosine_similarity(genre_matrix)

def recommend(movie_title):

    movie_title = movie_title.lower()

    # Find movie index
    indices = pd.Series(movies.index, index=movies['title'].str.lower())

    if movie_title not in indices:
        return ["Movie not found"]

    idx = indices[movie_title]

    scores = list(enumerate(similarity[idx]))

    # Sort by similarity
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # Top 5 recommendations
    scores = scores[1:6]

    movie_indices = [i[0] for i in scores]

    return movies['title'].iloc[movie_indices].tolist()