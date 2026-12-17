from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Product:
    title: str
    price: str
    availability: str
    rating: int
    product_url: str
    image_url: str
