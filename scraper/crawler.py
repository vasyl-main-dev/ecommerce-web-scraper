from urllib.parse import urlparse

from scraper.client import fetch_html
from scraper.models import Product
from scraper.parser import parse_next_page, parse_products


def crawl_products(start_url: str, max_pages: int = 3) -> list[Product]:
    all_products: list[Product] = []
    visited_urls: set[str] = set()

    current_url = start_url
    scraped_pages_count = 0
    allowed_hostname = urlparse(start_url).hostname

    while scraped_pages_count < max_pages:
        parsed_url = urlparse(current_url)

        # Validate the current URL
        if current_url in visited_urls:
            break

        if parsed_url.hostname != allowed_hostname:
            break

        if parsed_url.scheme not in {"http", "https"}:
            break

        # Mark the URL as visited
        visited_urls.add(current_url)

        # Fetch and parse the page
        html = fetch_html(current_url)
        scraped_products = parse_products(html, current_url)
        all_products.extend(scraped_products)

        scraped_pages_count += 1

        # Find the next page
        next_page_url = parse_next_page(html, current_url)

        if next_page_url is None:
            break

        current_url = next_page_url

    return all_products
