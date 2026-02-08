import streamlit as st
import pandas as pd
import pickle
import requests,gzip

# Fetch poster using movie title
def fetch_poster_by_name(movie_name):
    API_KEY = "f97e7e13c73dea62ea51cd28c6e2ac87"
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
    response = requests.get(url)
    data = response.json()
    results = data['results']
    if results:
        poster_path = results[0]['poster_path']
        return "https://image.tmdb.org/t/p/w500" + poster_path
    return None

# Recommend movies
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        movie_title = movies.iloc[i[0]].title
        recommended_movies.append(movie_title)
        recommended_movies_posters.append(fetch_poster_by_name(movie_title))

    return recommended_movies, recommended_movies_posters

# Load data
import gzip, pickle

# Load compressed files
with gzip.open("movie_dict.pkl.gz", "rb") as f:
    movies_dict = pickle.load(f)

with gzip.open("similarity.pkl.gz", "rb") as f:
    similarity = pickle.load(f)

movies = pd.DataFrame(movies_dict)


# Streamlit App
st.set_page_config(page_title="Movie Recommender", layout="wide")
st.title(' Movie Recommendation System')

selected_movie_name = st.selectbox(
    'Which movie do you want to recommend?',
    movies['title'].values
)

if st.button('Recommend Movie'):
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)

    cols = st.columns(len(recommended_movie_names))

    for col, name, poster in zip(cols, recommended_movie_names, recommended_movie_posters):
        if poster:
            col.image(poster, width=200)  # <-- use width instead of use_column_width
            col.markdown(f"**{name}**")
        else:
            col.write(name)

