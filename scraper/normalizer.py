from decimal import Decimal, InvalidOperation

CURRENCY_MAP = {
    "£": "GBP",
    "$": "USD",
    "€": "EUR",
    "₴": "UAH",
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
