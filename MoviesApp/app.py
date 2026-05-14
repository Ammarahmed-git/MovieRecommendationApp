import streamlit as st
import pickle

movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movie_list = movies['title'].values

st.title("Movie Recommender System")

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

if st.button('Recommend'):

    index = movies[movies['title'] == selected_movie].index[0]

    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    for i in movie_list:
        st.write(movies.iloc[i[0]].title)