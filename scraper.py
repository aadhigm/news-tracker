from playwright.sync_api import sync_playwright
from analyzer import classify_headline
from datetime import datetime
import csv
import os


CSV_FILE = "news.csv"


def get_headlines():
    headlines = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://news.google.com", timeout=60000)
        page.wait_for_load_state("networkidle")

        elements = page.locator("h3").all()

        for el in elements:
            text = el.inner_text().strip()
            if text:
                headlines.append(text)

        browser.close()

    return headlines


def save_to_csv(rows):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow(["timestamp", "headline", "category"])

        for row in rows:
            writer.writerow(row)


if __name__ == "__main__":
    headlines = get_headlines()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    rows = []

    print(f"\n📰 Headlines found: {len(headlines)}\n")

    for headline in headlines[:10]:
        category = classify_headline(headline)
        rows.append([timestamp, headline, category])

        print(f"HEADLINE: {headline}")
        print(f"CATEGORY: {category}\n")

    save_to_csv(rows)

    print(f"✅ Saved {len(rows)} records to {CSV_FILE}")
