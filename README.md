# 🎬 CineMatch — Intelligent Movie Recommendation System

<div align="center">

### Discover Movies You'll Love with Content-Based Recommendations

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)
![TMDB](https://img.shields.io/badge/TMDB-API-01D277?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)
![Pickle](https://img.shields.io/badge/Pickle-Model-FFD43B?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

</div>

---

## 📌 Overview

**CineMatch** is a content-based movie recommendation engine designed to help users discover films similar to their favorites. The system leverages similarity matrices and metadata from **The Movie Database (TMDB)** to provide rich and personalized movie suggestions.

Unlike traditional recommendation systems that rely on user ratings, CineMatch analyzes movie characteristics and computes similarity scores to recommend titles with comparable themes, genres, and storytelling styles.

The application delivers an immersive experience by combining machine learning recommendations with live movie information fetched directly from the TMDB API.

---

## ✨ Key Highlights

* 🎬 Content-Based Recommendation Engine
* 🧠 Similarity Matrix Powered Suggestions
* 🌐 TMDB API Integration
* 🖼️ High Resolution Movie Posters
* ⭐ Ratings, Votes and Runtime Details
* 🎭 Genre-Based Discovery
* 💰 Budget & Box Office Insights
* ⚡ Streamlit Interactive Interface
* 🚀 Fast Loading with Smart Caching
* 📦 Pickle-Based Model Serialization

---

## 🎥 Features

### Movie Discovery

✔ Search and select any available movie

✔ Generate Top 5 Similar Recommendations

✔ Match Percentage Estimation

### Rich Movie Metadata

✔ Posters

✔ Release Year

✔ IMDb-style Ratings

✔ Runtime

✔ Genres

✔ Taglines

✔ Synopsis

✔ Vote Counts

✔ Production Budget

✔ Worldwide Revenue

### Intelligent Recommendation Engine

The recommendation model computes similarity scores between movies and ranks the closest matches based on learned relationships from the dataset.

---

## 🤖 Recommendation Workflow

```mermaid
flowchart TD

A[Movie Selected] --> B[Find Movie Index]

B --> C[Similarity Matrix Lookup]

C --> D[Rank Similar Movies]

D --> E[Retrieve Top 5 Matches]

E --> F[Fetch TMDB Metadata]

F --> G[Poster Retrieval]

G --> H[Display Recommendations]

H --> I[Interactive Streamlit Dashboard]
```

---

## 🖥️ User Experience

### Selected Movie Section

🎥 Movie Poster

⭐ Rating Score

🎭 Genres

🕒 Runtime

📝 Synopsis

💬 Tagline

💰 Budget & Revenue

### Recommendation Section

🎬 Five Similar Movies

🖼️ Poster Preview

📅 Release Year

⭐ User Ratings

⚡ Similarity Match Score

🎭 Genres

---

## 📊 Technologies Used

| Technology        | Purpose               |
| ----------------- | --------------------- |
| Python            | Core Development      |
| Streamlit         | Interactive UI        |
| Pandas            | Data Handling         |
| Pickle            | Model Storage         |
| TMDB API          | Movie Metadata        |
| Similarity Matrix | Recommendation Engine |

---

<div align="center">

### 🍿 Finding Your Next Favorite Movie with Machine Learning

⭐ If you enjoyed this project, consider giving it a star.

</div>
