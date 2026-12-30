from decimal import Decimal, InvalidOperation
from typing import Literal
from operator import attrgetter
from urllib.parse import urljoin, urlparse

from scraper.models import Product

CURRENCY_MAP = {
    "£": "GBP",
    "$": "USD",
    "€": "EUR",
    "₴": "UAH",
}

AVAILABILITY_MAP = {
    "in stock": True,
    "out of stock": False,
    "available": True,
    "unavailable": False,
}


def normalize_price(raw_price: str) -> tuple[Decimal, str] | None:
    raw_price = raw_price.strip()

    if not raw_price:
        return None

    currency_symbol = raw_price[0]

    currency = CURRENCY_MAP.get(currency_symbol)

    if currency is None:
        return None

    raw_price = raw_price[1:]

    try:
        price = Decimal(raw_price)
    except InvalidOperation:
        return None

    if not price.is_finite() or price < 0:
        return None

    return price, currency


def normalize_availability(raw_availability: str) -> bool | None:
    raw_availability = " ".join(raw_availability.split()).casefold()
    availability = AVAILABILITY_MAP.get(raw_availability)

    return availability


def normalize_url(raw_url: str, page_url: str) -> str | None:
    raw_url = raw_url.strip()
    page_url = page_url.strip()

    if not raw_url or not page_url:
        return None

    try:
        url = urljoin(page_url, raw_url)
        parsed_url = urlparse(url)
    except ValueError:
        return None

    if not parsed_url.hostname:
        return None

    if parsed_url.scheme not in {"http", "https"}:
        return None

    return url


def sort_products(
        products: list[Product],
        sort_by: Literal["price", "rating", "title", "availability"] = "price",
        reverse: bool = False,
) -> list[Product]:
    allowed_sort_by = {"price", "rating", "title", "availability"}

    if sort_by not in allowed_sort_by:
        raise ValueError(f"Invalid sort_by: {sort_by}")

    if not isinstance(reverse, bool):
        raise TypeError(f"reverse must be bool, got {type(reverse).__name__}")

    if sort_by == "price":
        currencies = {product.currency for product in products}

        if len(currencies) > 1:
            raise ValueError("Cannot sort products by price with mixed currencies")

    if sort_by == "title":
        sort_key = lambda product: product.title.casefold()
    else:
        sort_key = attrgetter(sort_by)

    return sorted(products, key=sort_key, reverse=reverse)
