import pickle, requests
import streamlit as st

st.set_page_config(page_title="CineMatch", page_icon="🎬", layout="wide")

API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

@st.cache_data(show_spinner=False)
def fetch(movie_id):
    try:
        d = requests.get(f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}", timeout=8).json()
        return {
            "poster":   ("https://image.tmdb.org/t/p/w500" + d["poster_path"]) if d.get("poster_path") else None,
            "title":    d.get("title", ""),
            "year":     d.get("release_date", "")[:4],
            "rating":   d.get("vote_average", 0),
            "votes":    d.get("vote_count", 0),
            "runtime":  d.get("runtime", 0),
            "overview": d.get("overview", ""),
            "genres":   ", ".join(g["name"] for g in d.get("genres", [])[:4]),
            "tagline":  d.get("tagline", ""),
            "revenue":  d.get("revenue", 0),
            "budget":   d.get("budget", 0),
        }
    except:
        return None

def runtime(r): return f"{r//60}h {r%60}m" if r else "—"
def money(n):   return f"${n/1e6:.1f}M" if n >= 1e6 else "—"

def recommend(movie):
    idx = movies[movies["title"] == movie].index[0]
    dists = sorted(enumerate(similarity[idx]), key=lambda x: x[1], reverse=True)
    out = []
    for i, score in dists[1:6]:
        d = fetch(int(movies.iloc[i].movie_id))
        if d:
            d["match"] = round(score * 100)
            out.append(d)
    return out

@st.cache_resource
def load():
    return pickle.load(open("movies.pkl", "rb")), pickle.load(open("similarity.pkl", "rb"))

movies, similarity = load()

# ── UI ────────────────────────────────────────────────────────────────────────
st.title("🎬 CineMatch — Movie Recommender")

selected = st.selectbox("Choose a movie", movies["title"].values)

if st.button("Find Similar Movies"):
    sel_id = int(movies[movies["title"] == selected].iloc[0].movie_id)

    with st.spinner("Fetching movie details…"):
        sel  = fetch(sel_id)
        recs = recommend(selected)

    # Selected movie
    st.divider()
    st.subheader("🎥 You Selected")
    c1, c2 = st.columns([1, 3])
    with c1:
        if sel["poster"]: st.image(sel["poster"])
    with c2:
        st.markdown(f"### {sel['title']} ({sel['year']})")
        if sel["tagline"]: st.caption(f'*"{sel["tagline"]}"*')
        st.write(sel["overview"])
        st.markdown(f"⭐ **{sel['rating']:.1f}/10** — {sel['votes']:,} votes")
        st.markdown(f"🕐 {runtime(sel['runtime'])}  |  🎭 {sel['genres']}")
        if sel["revenue"]: st.markdown(f"💰 Box Office: **{money(sel['revenue'])}**")
        if sel["budget"]:  st.markdown(f"🎬 Budget: **{money(sel['budget'])}**")

    # Recommendations
    st.divider()
    st.subheader("✨ You Might Also Love")
    cols = st.columns(5)
    for col, r in zip(cols, recs):
        with col:
            if r["poster"]: st.image(r["poster"])
            st.markdown(f"**{r['title']}**")
            st.caption(f"{r['year']}  ·  ⭐ {r['rating']:.1f}  ·  ⚡{r['match']}%")
            st.caption(r["genres"])