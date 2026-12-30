from decimal import Decimal, InvalidOperation
from urllib.parse import urljoin, urlparse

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
