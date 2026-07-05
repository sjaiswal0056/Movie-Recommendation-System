
# import streamlit as st
# import pickle
# import requests
# from urllib.parse import quote

# movies = pickle.load(open("movie_list.pkl", "rb"))
# similarity = pickle.load(open("similarity.pkl", "rb"))

# OMDB_API_KEY = "e2db2648"


# def fetch_poster(movie_title):
#     try:
#         movie_title = quote(movie_title)
#         url = f"http://www.omdbapi.com/?t={movie_title}&apikey={OMDB_API_KEY}"

#         response = requests.get(url, timeout=10)
#         data = response.json()

#         if data.get("Response") == "True" and data.get("Poster") != "N/A":
#             return data["Poster"]

#     except Exception:
#         pass

#     return "https://placehold.co/500x750?text=Poster+Not+Available"


# def recommend(movie):
#     movie_index = movies[movies["title"] == movie].index[0]

#     movies_list = sorted(
#         list(enumerate(similarity[movie_index])),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]

#     recommended_movies = []
#     recommended_movie_posters = []

#     for i in movies_list:
#         movie_title = movies.iloc[i[0]].title
#         recommended_movies.append(movie_title)
#         recommended_movie_posters.append(fetch_poster(movie_title))

#     return recommended_movies, recommended_movie_posters


# st.title("Movie Recommendation System")

# movie_list = movies["title"].values
# selected_movie_name = st.selectbox("Select Movie", movie_list)

# if st.button("Show Recommendation"):
#     recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)

#     cols = st.columns(5)

#     for i in range(5):
#         with cols[i]:
#             st.text(recommended_movie_names[i])
#             st.image(recommended_movie_posters[i])




import streamlit as st
import pickle
import requests
from urllib.parse import quote

st.set_page_config(page_title="Movie Recommendation System", page_icon="🎬", layout="wide")

movies = pickle.load(open("movie_list.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

OMDB_API_KEY = "e2db2648"

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
    color: white;
}
.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: 800;
    color: #f8fafc;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 40px;
}
.movie-card {
    background: rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 8px 25px rgba(0,0,0,0.35);
    transition: transform 0.3s ease;
}
.movie-card:hover {
    transform: translateY(-8px);
}
.movie-title {
    font-size: 17px;
    font-weight: 600;
    color: #ffffff;
    min-height: 50px;
}
img {
    border-radius: 14px;
}
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #ef4444, #f97316);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-size: 18px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


def fetch_poster(movie_title):
    try:
        title = quote(movie_title)
        url = f"http://www.omdbapi.com/?t={title}&apikey={OMDB_API_KEY}"
        data = requests.get(url, timeout=10).json()

        if data.get("Response") == "True" and data.get("Poster") != "N/A":
            return data["Poster"]
    except:
        pass

    return "https://placehold.co/500x750?text=No+Poster"


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]

    movies_list = sorted(
        list(enumerate(similarity[movie_index])),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = []

    for i in movies_list:
        movie_title = movies.iloc[i[0]].title
        names.append(movie_title)
        posters.append(fetch_poster(movie_title))

    return names, posters


st.markdown("<div class='main-title'>🎬 Movie Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Discover movies similar to your favorite one</div>", unsafe_allow_html=True)

col_left, col_mid, col_right = st.columns([1, 2, 1])

with col_mid:
    selected_movie_name = st.selectbox("Choose a movie", movies["title"].values)
    show = st.button("Recommend Movies")

if show:
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)

    st.markdown("## 🍿 Recommended Movies")

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)
            st.image(recommended_movie_posters[i], use_container_width=True)
            st.markdown(
                f"<div class='movie-title'>{recommended_movie_names[i]}</div>",
                unsafe_allow_html=True
            )
            st.markdown("</div>", unsafe_allow_html=True)