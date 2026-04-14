import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl','rb'))

st.title('Movie Rec System')

selected_movie_name = st.selectbox(
'What movie do you want recommendations for?',
movies['title'].values)

if "show_details" not in st.session_state:
    st.session_state.show_details = False

col1, col2 = st.columns(2)

with col1:
    if st.button('Recommend'):
        recommendations = recommend(selected_movie_name)
        for i in recommendations:
            st.write(i)

with col2:
    if st.button('Details'):
        st.session_state.show_details = True
        st.session_state.selected_movie = selected_movie_name

if st.session_state.show_details:

        st.subheader(st.session_state.selected_movie)

        rating = st.slider("Rate this movie", 1, 10)

        if st.button("Submit Rating"):
            st.success("Thank you for your rating!")