from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class Product:
    title: str
    price: Decimal
    currency: str
    availability: bool
    rating: int
    product_url: str
    image_url: str
