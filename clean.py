"""
clean.py
--------
This file is our "tidy-up crew." Raw scraped data is often messy
(duplicates, weird spacing, missing values). This file fixes that
before the data gets saved.
"""

import pandas as pd


def clean_books(books_list):
    """
    Take the raw list of book dictionaries from the scraper and clean it:
    - Remove exact duplicate rows
    - Drop rows with missing title or price (they're useless to us)
    - Make sure price is always a proper number
    """
    if not books_list:
        return []

    df = pd.DataFrame(books_list)

    # Drop rows where title or price is missing
    df = df.dropna(subset=["title", "price"])

    # Remove duplicate books (same title + category)
    df = df.drop_duplicates(subset=["title", "category"])

    # Make sure price is a float, not text
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price"])

    # Convert back to a list of dictionaries (what database.py expects)
    return df.to_dict(orient="records")
