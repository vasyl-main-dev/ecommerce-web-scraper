from decimal import Decimal

from scraper.models import Product
from scraper.normalizer import CURRENCY_MAP


def filter_products(
        products: list[Product],
        min_price: Decimal | None = None,
        max_price: Decimal | None = None,
        min_rating: int | None = None,
        max_rating: int | None = None,
        currency: str | None = None,
        availability: bool | None = None,
) -> list[Product]:
    if min_price is not None and (
            not min_price.is_finite() or min_price < 0
    ):
        raise ValueError("min_price must be finite and >= 0")

    if max_price is not None and (
            not max_price.is_finite() or max_price < 0
    ):
        raise ValueError("max_price must be finite and >= 0")

    if (min_price is not None and max_price is not None) and min_price > max_price:
        raise ValueError("min_price must be <= max_price")

    if min_rating is not None and not 1 <= min_rating <= 5:
        raise ValueError("min_rating must be between 1 and 5")

    if max_rating is not None and not 1 <= max_rating <= 5:
        raise ValueError("max_rating must be between 1 and 5")

    if (min_rating is not None and max_rating is not None) and min_rating > max_rating:
        raise ValueError("min_rating must be <= max_rating")

    if currency is not None:
        currency = currency.strip().upper()

        if currency not in CURRENCY_MAP.values():
            raise ValueError(
                f"currency must be one of {', '.join(CURRENCY_MAP.values())}"
            )

    if (min_price is not None or max_price is not None) and currency is None:
        raise ValueError("Currency must be specified when using price filters")

    if availability is not None and not isinstance(availability, bool):
        raise ValueError("availability must be a boolean")

    filtered_products = []

    for product in products:
        if currency is not None and product.currency != currency:
            continue
        if min_price is not None and product.price < min_price:
            continue
        if max_price is not None and product.price > max_price:
            continue
        if min_rating is not None and product.rating < min_rating:
            continue
        if max_rating is not None and product.rating > max_rating:
            continue
        if availability is not None and product.availability != availability:
            continue
        filtered_products.append(product)

    return filtered_products
