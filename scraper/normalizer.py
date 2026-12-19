from decimal import Decimal, InvalidOperation


def normalize_price(raw_price: str) -> Decimal | None:
    raw_price = raw_price.strip()

    if not raw_price.startswith("£"):
        return None

    raw_price = raw_price.removeprefix("£")

    try:
        price = Decimal(raw_price)
    except InvalidOperation:
        return None

    if not price.is_finite() or price < 0:
        return None

    return price
