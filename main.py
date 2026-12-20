from scraper.crawler import crawl_products

BASE_URL = "https://books.toscrape.com/"

if __name__ == "__main__":
    books = crawl_products(BASE_URL, max_pages=3)

    print(f"Found products: {len(books)}")
    for index, book in enumerate(books, start=1):
        print(
            f"{index}. Title: {book.title}\n"
            f"\tPrice: {book.price:.2f} {book.currency}\n"
            f"\tAvailability: {'In stock' if book.availability else 'Out of stock'}\n"
            f"\tRating: {book.rating}/5\n"
            f"\tProduct URL: {book.product_url}\n"
            f"\tImage URL: {book.image_url}"
        )
