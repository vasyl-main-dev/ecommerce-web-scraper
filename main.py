from scraper.crawler import crawl_products
from scraper.filters import filter_products, sort_products
from scraper.exporters import export_to_csv, export_to_json, export_to_xlsx

BASE_URL = "https://books.toscrape.com/"

if __name__ == "__main__":
    books = crawl_products(BASE_URL, max_pages=3)
    filtered_books = filter_products(books, min_rating=4)
    sorted_books = sort_products(filtered_books, sort_by="price")

    print(f"Total scraped products: {len(books)}")
    print(f"Products after filtering: {len(filtered_books)}")
    for index, book in enumerate(sorted_books, start=1):
        print(
            f"{index}. Title: {book.title}\n"
            f"\tPrice: {book.price:.2f} {book.currency}\n"
            f"\tAvailability: {'In stock' if book.availability else 'Out of stock'}\n"
            f"\tRating: {book.rating}/5\n"
            f"\tProduct URL: {book.product_url}\n"
            f"\tImage URL: {book.image_url}"
        )

    result_path = export_to_xlsx(sorted_books, "output/test.xlsx")
    print(f"Results exported to {result_path}")
