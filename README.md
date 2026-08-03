# 📚 Book Scraper & Data Visualization Dashboard

A Python-based web scraping tool that automatically collects book data from [books.toscrape.com](https://books.toscrape.com) (a sandbox site built for practicing web scraping), stores it in a local database, and displays it through an interactive dashboard.

## Features

- **Web Scraping** — Uses `requests` + `BeautifulSoup` to collect book titles, prices, star ratings, categories, and stock availability
- **Data Cleaning** — Uses `Pandas` to remove duplicates and handle missing/malformed data before storage
- **Local Storage** — Saves records in a `SQLite` database, automatically skipping duplicates on re-scrape
- **Scheduled Automation** — Runs the scraper on a recurring interval using the `schedule` library, with logging for every run
- **Interactive Dashboard** — Built with `Streamlit` and `Plotly`, featuring:
  - Filterable data table (by category and price range)
  - Live summary metrics (total books, average price, average rating)
  - Bar chart of books by category
  - Price distribution histogram
  - One-click manual refresh button

## Tech Stack

`Python` · `BeautifulSoup4` · `Requests` · `Pandas` · `SQLite3` · `Streamlit` · `Plotly Express` · `Schedule`

## Project Structure

```
web-scraper-dashboard/
├── scraper.py       # Scrapes book data from the website
├── clean.py         # Cleans and deduplicates raw scraped data
├── database.py       # Handles SQLite storage and retrieval
├── scheduler.py      # Runs the scraper automatically on a timer
├── app.py             # Streamlit dashboard (the actual web app)
├── requirements.txt   # Python dependencies
└── .gitignore
```

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/mohitcodes12/web-scraper-dashboard.git
cd web-scraper-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the dashboard
```bash
streamlit run app.py
```
This opens the dashboard in your browser at `http://localhost:8501`. Click **"Scrape fresh data now"** in the sidebar to populate the database on first run.

### (Optional) Run the automated scheduler
To keep the database updated automatically every 30 minutes:
```bash
python scheduler.py
```

## How It Works

1. `scraper.py` fetches book listing pages and parses out structured data using BeautifulSoup selectors
2. `clean.py` removes duplicate/incomplete rows using Pandas before anything is stored
3. `database.py` saves clean records into a local `books.db` SQLite file, skipping books already stored
4. `app.py` reads from that database and renders it as a filterable, chart-driven web dashboard
5. `scheduler.py` ties it all together to run automatically without manual intervention

## Notes

- The database file (`books.db`) and log file (`scraper_log.txt`) are excluded from version control via `.gitignore` since they're generated locally when you run the app.
- This project scrapes [books.toscrape.com](https://books.toscrape.com), a site explicitly created for practicing web scraping — no real commercial site is targeted.
