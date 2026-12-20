from urllib.parse import urljoin

from bs4 import BeautifulSoup, Tag

from scraper.models import Product
from scraper.normalizer import normalize_availability, normalize_price, normalize_url

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def parse_rating(rating_element: Tag) -> int | None:
    classes = rating_element.get("class", [])

    if not isinstance(classes, list):
        return None

    for class_name in classes:
        if class_name in RATING_MAP:
            return RATING_MAP[class_name]
    return None


def parse_product(book: Tag, page_url: str) -> Product | None:
    title_element = book.select_one("h3 > a")
    price_element = book.select_one("p.price_color")
    availability_element = book.select_one("p.instock.availability")
    rating_element = book.select_one("p.star-rating")
    image_element = book.select_one("img.thumbnail")

    if (
            title_element is None
            or price_element is None
            or availability_element is None
            or rating_element is None
            or image_element is None
    ):
        return None

    title = title_element.get("title")
    raw_price = price_element.get_text(strip=True)
    raw_availability = availability_element.get_text(strip=True)
    product_href = title_element.get("href")
    image_src = image_element.get("src")
    rating = parse_rating(rating_element)

    if (
            not isinstance(title, str)
            or not isinstance(product_href, str)
            or not isinstance(image_src, str)
    ):
        return None

    title = title.strip()

    if not title or rating is None:
        return None

    product_url = normalize_url(product_href, page_url)
    image_url = normalize_url(image_src, page_url)
    result_price = normalize_price(raw_price)
    availability = normalize_availability(raw_availability)

    if availability is None or result_price is None or image_url is None or product_url is None:
        return None

    price, currency = result_price

    return Product(
        title=title,
        price=price,
        currency=currency,
        availability=availability,
        rating=rating,
        product_url=product_url,
        image_url=image_url,
    )


def parse_next_page(html: str, page_url: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    next_page_element = soup.select_one("li.next > a")

    if next_page_element is None:
        return None

    next_page_href = next_page_element.get("href")

    if not isinstance(next_page_href, str):
        return None

    return normalize_url(
        raw_url=next_page_href,
        page_url=page_url,
    )


def parse_products(html: str, page_url: str) -> list[Product]:
    soup = BeautifulSoup(html, "html.parser")
    book_containers = soup.find_all("article", class_="product_pod")

    parsed_books = [
        product
        for book in book_containers
        if (product := parse_product(book, page_url)) is not None
    ]

    return parsed_books
