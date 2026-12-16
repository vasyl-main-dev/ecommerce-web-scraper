from urllib.parse import urljoin

from bs4 import BeautifulSoup

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def parse_products(html: str, page_url: str) -> list[dict[str, str | int]]:
    soup = BeautifulSoup(html, "html.parser")
    book_containers = soup.find_all("article", class_="product_pod")
    parsed_books = []

    for book in book_containers:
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
            continue

        classes = rating_element.get("class", [])

        if not isinstance(classes, list):
            continue

        title = title_element.get("title")
        price = price_element.get_text(strip=True)
        availability = availability_element.get_text(strip=True)
        product_href = title_element.get("href")
        image_src = image_element.get("src")
        rating = None

        for class_name in classes:
            if class_name in RATING_MAP:
                rating = RATING_MAP[class_name]
                break

        if (
                not isinstance(title, str)
                or not isinstance(product_href, str)
                or not isinstance(image_src, str)
        ):
            continue

        title = title.strip()
        product_href = product_href.strip()
        image_src = image_src.strip()

        if (not title or not price or not availability or not product_href
                or not image_src or rating is None):
            continue

        product_url = urljoin(page_url, product_href.strip())
        image_url = urljoin(page_url, image_src.strip())

        parsed_books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "product_url": product_url,
                "image_url": image_url,
            }
        )
    return parsed_books
