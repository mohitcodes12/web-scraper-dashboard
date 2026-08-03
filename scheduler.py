"""
scheduler.py
------------
This file is our "alarm clock." Instead of you manually running the
scraper every time, this runs it automatically every X minutes and
logs what happened, so the database keeps itself fresh.
"""

import schedule
import time
import datetime

from scraper import scrape_all_pages
from clean import clean_books
from database import init_db, save_books

LOG_FILE = "scraper_log.txt"


def log(message):
    """Write a timestamped line to both the screen and a log file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")


def run_scrape_job():
    """One full cycle: scrape -> clean -> save -> log results."""
    log("Starting scrape job...")
    try:
        raw_books = scrape_all_pages(max_pages=3)
        cleaned_books = clean_books(raw_books)
        new_count = save_books(cleaned_books)
        log(f"Job finished. Scraped {len(raw_books)}, saved {new_count} new records.")
    except Exception as e:
        log(f"Job FAILED: {e}")


if __name__ == "__main__":
    init_db()
    log("Scheduler started. Will scrape every 30 minutes. Press Ctrl+C to stop.")

    # Run once immediately, then repeat every 30 minutes
    run_scrape_job()
    schedule.every(30).minutes.do(run_scrape_job)

    while True:
        schedule.run_pending()
        time.sleep(1)
