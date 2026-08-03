"""
scraper.py
----------
This file is our "collector." It visits a practice website
(books.toscrape.com - built specifically for people to learn scraping on,
so it's completely safe and legal to scrape) and pulls out book info:
title, price, star rating, category, and stock availability.
"""

import requests
from bs4 import BeautifulSoup
import datetime
import time

BASE_URL = "https://books.toscrape.com/"

# The site writes ratings as words, not numbers. This dictionary translates them.
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_soup(url):
    """
    Download a page and turn it into a BeautifulSoup object,
    which lets us search through the HTML like a search bar.
    Includes basic error handling so one bad page doesn't crash everything.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # raises an error if the page didn't load properly
        return BeautifulSoup(response.text, "html.parser")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Could not fetch {url}: {e}")
        return None


def scrape_page(url, category="General"):
    """Scrape all the books listed on a single page."""
    soup = get_soup(url)
    if soup is None:
        return []

    books = []
    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"]

        price_text = article.select_one("p.price_color").text
        price = float(price_text.replace("£", "").strip())

        rating_class = article.select_one("p.star-rating")["class"]
        rating_word = [c for c in rating_class if c != "star-rating"][0]
        rating = RATING_WORDS.get(rating_word, 0)

        availability = article.select_one("p.instock.availability").text.strip()

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "category": category,
            "availability": availability,
            "scraped_at": datetime.datetime.now().isoformat(timespec="seconds"),
        })

    return books


def scrape_all_pages(max_pages=5):
    """
    The homepage has multiple pages (page-1.html, page-2.html, ...).
    This loops through them, being polite by waiting 1 second between requests
    so we don't hammer the server.
    """
    all_books = []
    for page_num in range(1, max_pages + 1):
        url = f"{BASE_URL}catalogue/page-{page_num}.html" if page_num > 1 else BASE_URL
        print(f"Scraping page {page_num}...")
        page_books = scrape_page(url)
        if not page_books:
            print("No more books found, stopping.")
            break
        all_books.extend(page_books)
        time.sleep(1)  # politeness delay

    return all_books


if __name__ == "__main__":
    # This block runs only if you execute this file directly (python scraper.py)
    # It's handy for testing the scraper on its own before wiring it to the database.
    results = scrape_all_pages(max_pages=2)
    print(f"\nScraped {len(results)} books total.")
    if results:
        print("Example:", results[0])
