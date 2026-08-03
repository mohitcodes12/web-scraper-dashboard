"""
app.py
------
This is the file that turns into an actual website in your browser.
Run it with:  streamlit run app.py

It reads whatever is in the database and shows it as filterable
tables and interactive charts.
"""

import streamlit as st
import plotly.express as px

from database import init_db, load_books_as_dataframe
from scraper import scrape_all_pages
from clean import clean_books
from database import save_books

st.set_page_config(page_title="Book Scraper Dashboard", layout="wide")

st.title("📚 Book Scraper Dashboard")
st.caption("Live data scraped from books.toscrape.com")

# Make sure the database exists before we try to read it
init_db()

# --- Sidebar: manual refresh button ---
with st.sidebar:
    st.header("Controls")
    if st.button("🔄 Scrape fresh data now"):
        with st.spinner("Scraping website, please wait..."):
            raw = scrape_all_pages(max_pages=3)
            cleaned = clean_books(raw)
            new_count = save_books(cleaned)
        st.success(f"Done! Added {new_count} new books.")

# --- Load data from database ---
df = load_books_as_dataframe()

if df.empty:
    st.warning("No data yet. Click 'Scrape fresh data now' in the sidebar to get started.")
else:
    # --- Sidebar filters ---
    with st.sidebar:
        st.header("Filters")
        categories = ["All"] + sorted(df["category"].unique().tolist())
        selected_category = st.selectbox("Category", categories)

        min_price, max_price = float(df["price"].min()), float(df["price"].max())
        price_range = st.slider("Price range (£)", min_price, max_price, (min_price, max_price))

    filtered_df = df.copy()
    if selected_category != "All":
        filtered_df = filtered_df[filtered_df["category"] == selected_category]
    filtered_df = filtered_df[
        (filtered_df["price"] >= price_range[0]) & (filtered_df["price"] <= price_range[1])
    ]

    # --- Summary metrics row ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Books", len(filtered_df))
    col2.metric("Average Price", f"£{filtered_df['price'].mean():.2f}")
    col3.metric("Average Rating", f"{filtered_df['rating'].mean():.1f} ⭐")

    # --- Data table ---
    st.subheader("Book Data")
    st.dataframe(filtered_df, use_container_width=True)

    # --- Charts ---
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.subheader("Books by Category")
        category_counts = filtered_df["category"].value_counts().reset_index()
        category_counts.columns = ["category", "count"]
        fig1 = px.bar(category_counts, x="category", y="count")
        st.plotly_chart(fig1, use_container_width=True)

    with chart_col2:
        st.subheader("Price Distribution")
        fig2 = px.histogram(filtered_df, x="price", nbins=20)
        st.plotly_chart(fig2, use_container_width=True)
