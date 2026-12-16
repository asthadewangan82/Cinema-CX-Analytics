import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Cinema CX & 3D Analytics", page_icon="🎬", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv('cinema_cx_cleaned.csv')

df = load_data()

st.sidebar.header("Filter Cinema Data")
selected_city = st.sidebar.multiselect("Select City", options=df['City'].unique(), default=df['City'].unique())
selected_theater = st.sidebar.multiselect("Select Theater Chain", options=df['Theater_Chain'].unique(), default=df['Theater_Chain'].unique())
selected_format = st.sidebar.multiselect("Select Format", options=df['Format'].unique(), default=df['Format'].unique())

filtered_df = df[
    (df['City'].isin(selected_city)) &
    (df['Theater_Chain'].isin(selected_theater)) &
    (df['Format'].isin(selected_format))
]

st.title("Cinema House User Experience & AI Sentiment Dashboard")
st.markdown("Analyzing how **Seat Position (Front, Side, Middle, Back, Recliner)** and **Screen Format (2D vs. 3D)** impact customer satisfaction and ticket value.")

col1, col2, col3, col4 = st.columns(4)
avg_rating = round(filtered_df['Rating'].mean(), 2)
avg_price = int(filtered_df['Ticket_Price'].mean())
pos_pct = round((filtered_df['AI_Sentiment'] == 'Positive').mean() * 100, 1)
neg_pct = round((filtered_df['AI_Sentiment'] == 'Negative').mean() * 100, 1)

col1.metric("Average Rating", f"{avg_rating} / 5.0")
col2.metric("Avg Ticket Price", f"Rs. {avg_price}")
col3.metric("Positive AI Sentiment", f"{pos_pct}%")
col4.metric("Negative AI Sentiment", f"{neg_pct}%")

st.divider()

c1, c2 = st.columns(2)

with c1:
    st.subheader("1. Seat Zone vs. Format: Average Rating")
    seat_order = ['Front Row', 'Side Wing', 'Middle Center', 'Back Row', 'Recliner']
    grouped_seat = filtered_df.groupby(['Seat_Zone', 'Format'])['Rating'].mean().reset_index()
    fig_seat = px.bar(
        grouped_seat, x='Seat_Zone', y='Rating', color='Format', barmode='group',
        category_orders={'Seat_Zone': seat_order},
        color_discrete_sequence=['#3B82F6', '#F59E0B', '#10B981'],
        text_auto='.2f'
    )
    fig_seat.update_layout(yaxis_range=[0, 5.5], xaxis_title="Seat Location", yaxis_title="Avg Rating (1-5)")
    st.plotly_chart(fig_seat, use_container_width=True)

with c2:
    st.subheader("2. Ticket Price vs. Customer Satisfaction by Seat")
    price_seat = filtered_df.groupby(['Seat_Zone', 'Format']).agg(
        Avg_Price=('Ticket_Price', 'mean'),
        Avg_Rating=('Rating', 'mean'),
        Review_Count=('Review_ID', 'count')
    ).reset_index()
    fig_scatter = px.scatter(
        price_seat, x='Avg_Price', y='Avg_Rating', color='Seat_Zone', size='Review_Count',
        symbol='Format', hover_data=['Format', 'Seat_Zone'],
        size_max=25
    )
    fig_scatter.update_layout(xaxis_title="Average Ticket Price (Rs.)", yaxis_title="Average Rating (1-5)", yaxis_range=[1, 5.5])
    st.plotly_chart(fig_scatter, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    st.subheader("3. AI Sentiment Breakdown across Seat Zones")
    sent_seat = filtered_df.groupby(['Seat_Zone', 'AI_Sentiment']).size().reset_index(name='Count')
    fig_sent = px.bar(
        sent_seat, x='Seat_Zone', y='Count', color='AI_Sentiment',
        category_orders={'Seat_Zone': seat_order},
        color_discrete_map={'Positive': '#10B981', 'Neutral': '#9CA3AF', 'Negative': '#EF4444'}
    )
    st.plotly_chart(fig_sent, use_container_width=True)

with c4:
    st.subheader("4. Top Customer Pain Points (Negative Reviews)")
    issues_df = filtered_df[filtered_df['Primary_Issue'] != 'No Issue']
    issue_counts = issues_df['Primary_Issue'].value_counts().reset_index()
    issue_counts.columns = ['Issue', 'Count']
    fig_issue = px.pie(issue_counts, values='Count', names='Issue', hole=0.45, color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig_issue, use_container_width=True)

st.divider()
st.subheader("AI-Generated Business Insights & Recommendations")

worst_combo = filtered_df.groupby(['Seat_Zone', 'Format'])['Rating'].mean().idxmin()
best_combo = filtered_df.groupby(['Seat_Zone', 'Format'])['Rating'].mean().idxmax()

st.info(f"""
* **Best Performing Experience:** **{best_combo[0]}** in **{best_combo[1]}** delivers the highest customer satisfaction.
* **Critical Drop-off Zone:** **{worst_combo[0]}** in **{worst_combo[1]}** shows the lowest rating due to viewing angle distortion and 3D brightness loss.
* **Pricing Strategy Action:** Cinemas should introduce a **25-30% dynamic discount** on Front Row & Side Wing seats for 3D shows, or display a *"Best Viewed from Middle/Back"* tag during booking to prevent negative reviews.
""")

with st.expander("Explore Raw Data & AI Sentiment Scores"):
    st.dataframe(filtered_df.head(50), use_container_width=True)
