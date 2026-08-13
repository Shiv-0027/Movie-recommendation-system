import pickle
import streamlit as st

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="CINEnext",
    layout="wide"
)

# ----------------- LOGIN FUNCTION -----------------
def login():
    st.markdown("""
        <h2 style='text-align:center; color:#FF4B4B;'>🎬 CINEnext Login</h2>
        <p style='text-align:center; color:white;'>Enter your credentials to continue</p>
    """, unsafe_allow_html=True)

    username = st.text_input("Username", placeholder="Enter Username")
    password = st.text_input("Password", type="password", placeholder="Enter Password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state['authenticated'] = True
            st.rerun()
        elif username == "AIML_pratishthan" and password == "Aiml@1234":
            st.session_state['authenticated'] = True
            st.rerun()
        elif username == "Chiknya" and password == "Chiknu123":
            st.session_state['authenticated'] = True
            st.rerun()
        else:
            st.error("Incorrect Username or Password ❌")

# ----------------- AUTH CHECK -----------------
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False

if not st.session_state['authenticated']:
    login()
    st.stop()

# ----------------- CSS STYLING -----------------
st.markdown("""
<style>
    .movie-card {
        background: linear-gradient(145deg, #222333, #2e3142);
        padding: 12px;
        border-radius: 14px;
        margin: 8px;
        text-align: center;
        color: #fff;
        box-shadow: 0px 6px 12px rgba(0,0,0,0.35);
        transition: all .25s ease-in-out;
        border: 1px solid #44495a;
    }
    .movie-card:hover {
        transform: translateY(-6px) scale(1.05);
        background: #3a3e54;
    }
    .movie-title {
        font-size: 16px;
        font-weight: bold;
        color: #ffffff;
        margin-top: 5px;
    }
    .section-title {
        font-size: 24px;
        font-weight: bold;
        color: #ffffff;
        margin-top: 20px;
        border-left: 6px solid #ff4b4b;
        padding-left: 10px;
    }
    .logo {
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 20px;
    }
    .mark {
        width: 52px;
        height: 52px;
        background: #ff4b4b;
        border-radius: 12px;
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 22px;
        font-weight: bold;
        color: white;
        box-shadow: 0 4px 10px rgba(255, 75, 75, 0.4);
    }
    .logo h1 {
        font-size: 32px;
        font-weight: 900;
        color: white;
        margin: 0;
        line-height: 1;
    }
</style>
<div class="logo">
    <div class="mark">CN</div>
    <div>
      <h1>CINEnext</h1>
      <div style="color:#c3c3c3;font-size:14px;margin-top:4px">
        Next-gen movie recommendations — built for cinephiles
      </div>
    </div>
</div>   
""", unsafe_allow_html=True)


# ----------------- LOAD DATA -----------------
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))


# ----------------- RECOMMEND FUNCTION -----------------
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])),
                       reverse=True, key=lambda x: x[1])
    recommended_movie_names = [movies.iloc[i[0]].title for i in distances[1:10]]
    return recommended_movie_names


# ----------------- MAIN UI -----------------
st.write("Select a movie and get awesome recommendations 👇")

selected_movie = st.selectbox("🎥 Choose a movie", movies['title'].values)

if st.button("🎯 Show Recommendations"):
    st.markdown("<div class='section-title'>Recommended Movies</div>", unsafe_allow_html=True)
    recommended = recommend(selected_movie)
    cols = st.columns(3)
    for idx, movie in enumerate(recommended):
        with cols[idx % 3]:
            st.markdown(f"""
                <div class="movie-card">
                    <p class="movie-title">{movie}</p>
                </div>
            """, unsafe_allow_html=True)

# Top Rated Movies
if 'vote_average' in movies.columns:
    st.markdown("<div class='section-title'>⭐ Top Rated Movies</div>", unsafe_allow_html=True)
    top_movies = movies.sort_values(by='vote_average', ascending=False).head(9)
    cols = st.columns(3)
    for idx, row in top_movies.iterrows():
        with cols[idx % 3]:
            st.markdown(f"""
                <div class="movie-card">
                    <p class="movie-title">{row['title']} ⭐{row['vote_average']}</p>
                </div>
            """, unsafe_allow_html=True)

# Logout Button
if st.sidebar.button("Logout 🚪"):
    st.session_state['authenticated'] = False
    st.rerun()

