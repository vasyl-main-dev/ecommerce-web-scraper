from bs4 import BeautifulSoup


def parse_products(html: str) -> list[dict[str, str]]:
    soup = BeautifulSoup(html, "html.parser")
    book_containers = soup.find_all("article", class_="product_pod")
    parsed_books = []

    for book in book_containers:
        title_element = book.select_one("h3 > a")
        price_element = book.select_one("p.price_color")
        availability_element = book.select_one("p.instock.availability")

        if (
                title_element is None
                or price_element is None
                or availability_element is None
        ):
            continue

        title = title_element.get("title")
        price = price_element.get_text(strip=True)
        availability = availability_element.get_text(strip=True)

        if not isinstance(title, str):
            continue

        title = title.strip()

        if not title or not price or not availability:
            continue

        parsed_books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
            }
        )
    return parsed_books
