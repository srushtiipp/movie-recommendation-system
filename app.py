import streamlit as st
import pickle
import requests
url = "https://api.themoviedb.org/3/search/movie"
with open("artifacts/movies.pkl", "rb") as file:
    movies = pickle.load(file)
with open("artifacts/similarities.pkl", "rb") as file:
    similarities = pickle.load(file)
def recommend(movie):

    movie_index=movies[movies['title']==movie].index[0]

    distances = similarities[movie_index]

    movie_list=sorted(

        list(enumerate(distances)),

        reverse = True,

        key = lambda x:x[1]

    )[1:6]

    recommended_movies=[]

    for i in movie_list:

        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

def fetch_poster(movie):
    params = {
        "api_key": st.secrets["TMDB_API_KEY"],
        "query": movie
    }

    response = requests.get(url, params=params)
    data = response.json()

    if len(data["results"]) == 0:
        return None

    poster_path = data["results"][0]["poster_path"]

    if poster_path is None:
        return None

    poster_url = "https://image.tmdb.org/t/p/w500" + poster_path

    return poster_url
st.title("Movie Recommendation System")
selected_movies = st.selectbox(
    "Select a movie",
    movies["title"]
)
if st.button("Recommend"):
    recommended_movies=recommend(selected_movies)
    for movie in recommended_movies:
        poster = fetch_poster(movie)
        st.write(movie)
        if poster:
            st.image(poster)