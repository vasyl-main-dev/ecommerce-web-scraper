from scraper.client import fetch_html
from scraper.parser import parse_products

BASE_URL = "https://books.toscrape.com/"

if __name__ == "__main__":
    html = fetch_html(BASE_URL)
    books = parse_products(html, BASE_URL)

    print(f"Found products: {len(books)}")
    for index, book in enumerate(books, start=1):
        print(
            f"{index}. Title: {book['title']}\n"
            f"\tPrice: {book['price']}\n"
            f"\tAvailability: {book['availability']}\n"
            f"\tRating: {book['rating']}/5\n"
            f"\tProduct URL: {book['product_url']}\n"
            f"\tImage URL: {book['image_url']}"
        )
