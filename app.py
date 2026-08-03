import streamlit as st
import pickle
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
st.title("Movie Recommendation System")
selected_movies = st.selectbox(
    "Select a movie",
    movies["title"]
)
if st.button("Recommend"):
    recc_movie = recommend(selected_movies)
    for movie in recc_movie:
        st.write(movie)