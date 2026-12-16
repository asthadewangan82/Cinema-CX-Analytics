# 🎬 Cinema House User Experience & AI Sentiment Analytics

[![Live Streamlit App](https://img.shields.io/badge/Live%20Dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://cinema-cx-analytics.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

An end-to-end **Customer Experience (CX) & NLP Analytics** project that evaluates how **seating position** (`Front Row`, `Side Wing`, `Middle Center`, `Back Row`, `Recliner`) and **screen format** (`2D`, `3D`, `IMAX 3D`) affect audience satisfaction, ticket value-for-money, and review sentiment across Indian multiplexes.

---

## 📌 Business Problem
Multiplex chains (PVR, INOX, Cinepolis) charge uniform or near-uniform premium pricing for 3D and IMAX 3D screenings across different seat zones. However, audience comfort and visual quality vary sharply depending on viewing angle and screen distance. 

This project quantifies that satisfaction gap using **1,000+ multi-city reviews** across 5 Indian metro cities (`Bengaluru`, `Mumbai`, `Delhi NCR`, `Hyderabad`, `Pune`) to provide data-backed pricing and UX recommendations.

---

## 🛠️ What I Built & Tech Stack
* **Data Engineering & Synthetic Modeling (`Python`, `Pandas`, `NumPy`):** Generated a realistic 1,000-row multiplex dataset incorporating city, theater chain, format, seat zone, ticket pricing, star ratings, and engineered a custom **`Value_Score`** metric (`Rating per ₹100 spent`).
* **AI Sentiment & Pain-Point Extraction (`NLP / vaderSentiment`):** Applied VADER sentiment polarity scoring to classify unstructured user reviews into `Positive`, `Neutral`, and `Negative` buckets and mapped complaints to root causes (*Viewing Angle & Eye Strain*, *Low Brightness / Glare*, *Seat Comfort*).
* **Interactive Analytics Dashboard (`Streamlit`, `Plotly`):** Built a live web application with multi-dimensional filters (`City`, `Theater Chain`, `Format`), dynamic KPI cards, grouped bar charts, price-vs-rating bubble plots, and automated business insight generation.

---

## 📊 Key Analytical Insights
1. **The 3D Seat Distortion Drop-off:** While `Middle Center`, `Back Row`, and `Recliner` seats maintain **4.5+ average ratings** in 3D and IMAX 3D, satisfaction drops sharply to **~1.8–2.5 stars** in `Front Row` and `Side Wing` seats due to neck strain, reduced 3D depth, and polarized glass glare.
2. **Value-for-Money Mismatch:** Customers paying ₹300+ for Front/Side 3D tickets generate the highest share of negative sentiment, hurting repeat footfall despite high ticket pricing.
3. **Format vs. Seat Sensitivity:** `2D` screenings show far more consistent ratings across all seat zones compared to `3D` and `IMAX 3D`, proving that seating geometry impacts 3D formats disproportionately.

---

## 💡 Business Recommendations
* **Dynamic Seat-Tier Pricing:** Introduce a **25–30% discount** on Front Row and extreme Side Wing seats specifically for 3D/IMAX screenings to align price with viewing experience.
* **Booking App UX Nudges:** Display a *"Recommended Zone for 3D"* badge on Middle/Back rows and a subtle viewing-angle advisory on Front/Side seats during checkout to set realistic expectations and reduce 1-star reviews.

---

## 📂 Project Structure
```text
Cinema-CX-Analytics/
├── app.py                   # Main Streamlit interactive dashboard & automated insights
├── generate_data.py         # Dataset generation, feature engineering & VADER NLP pipeline
├── cinema_cx_cleaned.csv    # Processed dataset (1,000 rows) with AI sentiment scores
├── requirements.txt         # Python dependencies for Streamlit Cloud deployment
└── README.md                # Project documentation & analytical summary

```

##🚀** How to Run Locally**

#** 1. Clone the repository**
git clone [https://github.com/asthadewangan82/Cinema-CX-Analytics.git](https://github.com/asthadewangan82/Cinema-CX-Analytics.git)
cd Cinema-CX-Analytics

# **2. Install dependencies**
pip install -r requirements.txt

# **3. (Optional) Regenerate dataset & run the dashboard**
python generate_data.py
streamlit run app.py

```
##👩‍💻 Author**
**Astha Dewangan**
**link** - https://cinema-cx-analytics.streamlit.app

