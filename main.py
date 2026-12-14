from scraper.client import fetch_html


BASE_URL = "https://books.toscrape.com/"

if __name__ == "__main__":
    html = fetch_html(BASE_URL)
    print(html[:500])
