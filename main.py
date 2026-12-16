from scraper.client import fetch_html
from scraper.parser import parse_products

BASE_URL = "https://books.toscrape.com/"

if __name__ == "__main__":
    html = fetch_html(BASE_URL)
    books = parse_products(html)

    print(f"Found products: {len(books)}")
    for index, book in enumerate(books, start=1):
        print(
            f"{index}. {book['title']} | "
            f"{book['price']} | "
            f"{book['availability']} | "
            f"{book['rating']}/5"
        )
